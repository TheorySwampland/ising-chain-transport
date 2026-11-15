# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Bound current zero-frequency mass using full-residual local correctors.

The least-squares solve chooses a local primitive. Its coefficients are then
rounded to dyadic rationals. The full infinite-volume commutator residual
is evaluated exactly, including support beyond the primitive cutoff.
"""

import argparse
from fractions import Fraction as F
import json
from math import nextafter
from pathlib import Path
import time

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsmr

from curvature_resolvent import CHI, RationalVector, combine, dot, index, transitions, word_at
from current_moment import G


def reverse(word):
    result = 0
    while word:
        result = (result << 2) | (word & 3)
        word >>= 2
    return result


def even_y(word):
    parity = 0
    while word:
        parity ^= int(word & 3 == 2)
        word >>= 2
    return parity == 0


def corrector(span, bits, maxiter, primitive_path=None):
    started = time.monotonic()
    n = 3 * 4 ** (span - 1)
    # Antisymmetric reflection combinations with even Y parity. The current
    # has odd reflection and odd Y parity; i[H,.] preserves the former and
    # reverses the latter. These restrictions lose no relevant corrector.
    representative = [word_at(i) for i in range(n)
                      if even_y(word_at(i)) and word_at(i) < reverse(word_at(i))]
    rows, columns, coefficients = [], [], []
    scale = 2000 * np.sqrt(2)
    for col, word in enumerate(representative):
        for source, sign in ((word, 1), (reverse(word), -1)):
            for target, value, _ in transitions(source):
                rows.append(index(target))
                columns.append(col)
                coefficients.append(sign * value / scale)
    matrix = coo_matrix((coefficients, (rows, columns)), shape=(4 * n, len(representative))).tocsr()
    matrix.eliminate_zeros()
    current = np.zeros(4 * n)
    current[index(14)], current[index(11)] = 1, -1
    solve = lsmr(matrix, current, atol=1e-12, btol=1e-12, maxiter=maxiter)
    dyadic = 2 ** bits
    numerator = {}
    for word, value in zip(representative, solve[0]):
        integer = int(round(float(value) * dyadic / np.sqrt(2)))
        if integer:
            numerator[word], numerator[reverse(word)] = integer, -integer
    primitive = RationalVector(numerator, dyadic).clean()
    if primitive_path is not None:
        primitive_path.parent.mkdir(parents=True, exist_ok=True)
        words = sorted(primitive.numerator)
        np.savez_compressed(primitive_path, word=np.array(words, dtype=np.uint64),
                            numerator=np.array([primitive.numerator[w] for w in words], dtype=np.int64),
                            denominator=np.array(primitive.denominator, dtype=np.uint64))
    residual = combine((F(1), RationalVector({14: 1, 11: -1})), (F(-1), primitive.a()))
    squared = dot(residual, residual)
    mass_bound = min(F(1), squared / 2)
    energy_bound = 2 * G * G * mass_bound / CHI
    return {
        "span": span, "full_domain_dimension": n, "selected_domain_dimension": len(representative),
        "codomain_dimension": 4 * n, "matrix_nonzero": matrix.nnz,
        "solver_stop": int(solve[1]), "solver_iterations": int(solve[2]),
        "solver_residual_norm": float(solve[3]), "solver_normal_residual_norm": float(solve[4]),
        "dyadic_bits": bits, "primitive_terms": len(primitive.numerator),
        "primitive_norm_squared_exact": str(dot(primitive, primitive)),
        "residual_norm_squared_exact": str(squared), "residual_terms": len(residual.numerator),
        "maximum_residual_support": max((w.bit_length() + 1) // 2 for w in residual.numerator),
        "normalized_atom_upper_exact": str(mass_bound),
        "normalized_atom_upper": nextafter(float(mass_bound), float("inf")),
        "persistent_current_over_chi_upper_exact": str(energy_bound),
        "persistent_current_over_chi_upper": nextafter(float(energy_bound), float("inf")),
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "primitive_file": primitive_path.name if primitive_path is not None else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--span", nargs="+", type=int, default=[3, 4, 5, 6, 7])
    parser.add_argument("--bits", type=int, default=44)
    parser.add_argument("--maxiter", type=int, default=6000)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--save-primitive", action="store_true")
    parser.add_argument("--verify-primitive", type=Path)
    args = parser.parse_args()
    if args.verify_primitive is not None:
        with np.load(args.verify_primitive, allow_pickle=False) as data:
            primitive = RationalVector({int(w): int(v) for w, v in zip(data["word"], data["numerator"])},
                                       int(data["denominator"])).clean()
        assert all(even_y(w) and primitive.numerator.get(reverse(w), 0) == -v
                   for w, v in primitive.numerator.items())
        residual = combine((F(1), RationalVector({14: 1, 11: -1})), (F(-1), primitive.a()))
        squared = dot(residual, residual)
        print(json.dumps({"primitive_terms": len(primitive.numerator),
                          "residual_norm_squared_exact": str(squared),
                          "normalized_atom_upper_exact": str(squared / 2)}, indent=2))
        return
    if min(args.span) < 2:
        parser.error("--span must be at least two")
    if args.save_primitive and args.output is None:
        parser.error("--save-primitive requires --output")
    result = []
    for span in args.span:
        primitive_path = args.output.with_name(f"current-primitive-span{span}.npz") if args.save_primitive else None
        row = corrector(span, args.bits, args.maxiter, primitive_path)
        result.append(row)
        print(json.dumps(row), flush=True)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps({
                "current_normalization": "j=YZ-ZY; physical total current is g*j",
                "result": result,
                "scope": "Exact upper bound on zero-frequency current atom; no atom exclusion or diffusion theorem.",
            }, indent=2) + "\n")


if __name__ == "__main__":
    main()
