# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Test tensor-train approximation of the finite saved current corrector.

The compressed tensor is projected to the correct symmetry and rounded to
dyadic coefficients; the resulting current-atom bound is evaluated exactly.
This does not construct a fixed-bond infinite-support corrector.
"""

import argparse
from fractions import Fraction as F
import json
from math import nextafter
from pathlib import Path
import time

import numpy as np

from curvature_resolvent import RationalVector, dot
from local_current_corrector import even_y, reverse


def tensor_train(vector, span, maximum):
    tail = vector.reshape((4,) * span, order="F").copy(order="C")
    previous = 1
    core = []
    ranks = []
    for site in range(span - 1):
        matrix = tail.reshape(previous * 4, -1)
        left, singular, right = np.linalg.svd(matrix, full_matrices=False)
        rank = min(maximum, len(singular))
        core.append(left[:, :rank].reshape(previous, 4, rank))
        tail = singular[:rank, None] * right[:rank]
        previous = rank
        ranks.append(rank)
    core.append(tail.reshape(previous, 4, 1))
    result = core[0][0]
    for value in core[1:]:
        result = np.tensordot(result, value, axes=([-1], [0]))
    return result[..., 0].reshape(-1, order="F"), ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank", nargs="+", type=int, default=[16, 32, 64, 128])
    parser.add_argument("--primitive", type=Path, default=Path(__file__).with_name("current-primitive-span10.npz"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("current-corrector-compression.json"))
    args = parser.parse_args()
    with np.load(args.primitive, allow_pickle=False) as data:
        original = RationalVector({int(w): int(v) for w, v in zip(data["word"], data["numerator"])},
                                  int(data["denominator"]))
    span = max((word.bit_length() + 1) // 2 for word in original.numerator)
    vector = np.zeros(4 ** span)
    for word, value in original.numerator.items():
        vector[word] = value / original.denominator
    representatives = [w for w in range(1, 4 ** span)
                       if w & 3 and even_y(w) and w < reverse(w)]
    pairs = [(w, reverse(w)) for w in representatives]
    dyadic = 2 ** 44
    result = []
    current = RationalVector({14: 1, 11: -1})
    started = time.monotonic()
    for maximum in args.rank:
        approximate, ranks = tensor_train(vector, span, maximum)
        projected = np.zeros_like(vector)
        numerator = {}
        for word, reflection in pairs:
            integer = int(round((approximate[word] - approximate[reflection]) * dyadic / 2))
            if integer:
                numerator[word], numerator[reflection] = integer, -integer
                projected[word], projected[reflection] = integer / dyadic, -integer / dyadic
        primitive = RationalVector(numerator, dyadic).clean()
        image = primitive.a()
        overlap, image_norm = dot(current, image), dot(image, image)
        scale = overlap / image_norm
        bound = 1 - overlap * overlap / (2 * image_norm)
        assert 0 <= bound <= 1
        row = {"maximum_tensor_rank": maximum, "tensor_rank": ranks,
               "relative_coefficient_error": float(np.linalg.norm(projected - vector) / np.linalg.norm(vector)),
               "primitive_terms": len(primitive.numerator), "optimal_rescaling_exact": str(scale),
               "optimal_rescaling": float(scale), "normalized_atom_upper_exact": str(bound),
               "normalized_atom_upper": nextafter(float(bound), float("inf")),
               "elapsed_seconds": round(time.monotonic() - started, 3)}
        result.append(row)
        print(json.dumps({k: row[k] for k in ("maximum_tensor_rank", "relative_coefficient_error", "optimal_rescaling", "normalized_atom_upper", "elapsed_seconds")}), flush=True)
        args.output.write_text(json.dumps({
            "span": span, "result": result,
            "scope": "Finite tensor-train diagnostic followed by symmetry projection and exact rational residual bound; no all-support MPO claim.",
        }, indent=2) + "\n")


if __name__ == "__main__":
    main()
