# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Inspect the retained corrector's support distribution and Schmidt spectrum.

The tensor is the anchored density padded by identities to its maximal span.
This diagnostic does not infer an infinite-support construction.
"""

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

import numpy as np

from current_moment import SCALE, commutator


def label(word):
    result = ""
    while word:
        result += "IXYZ"[word & 3]
        word >>= 2
    return result


def profile(operator):
    span, weight, cluster = defaultdict(int), defaultdict(int), defaultdict(int)
    total = 0
    for word, coefficient in operator.items():
        value = coefficient * coefficient
        total += value
        span[(word.bit_length() + 1) // 2] += value
        probe, occupied, groups, previous = word, 0, 0, False
        while probe:
            current = bool(probe & 3)
            occupied += current
            groups += current and not previous
            previous = current
            probe >>= 2
        weight[occupied] += value
        cluster[groups] += value
    return {"span": {str(k): float(Fraction(v, total)) for k, v in sorted(span.items())},
            "weight": {str(k): float(Fraction(v, total)) for k, v in sorted(weight.items())},
            "cluster": {str(k): float(Fraction(v, total)) for k, v in sorted(cluster.items())}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primitive", type=Path, default=Path(__file__).with_name("current-primitive-span10.npz"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("current-corrector-structure.json"))
    args = parser.parse_args()
    with np.load(args.primitive, allow_pickle=False) as data:
        operator = {int(w): int(v) for w, v in zip(data["word"], data["numerator"])}
        denominator = int(data["denominator"])
    span = max((w.bit_length() + 1) // 2 for w in operator)
    vector = np.zeros(4 ** span)
    for word, coefficient in operator.items():
        vector[word] = coefficient / denominator
    norm_squared = float(np.dot(vector, vector))
    spectrum = []
    for cut in range(1, span):
        singular = np.linalg.svd(vector.reshape((4 ** cut, 4 ** (span - cut)), order="F"), compute_uv=False)
        squares = singular * singular
        np.testing.assert_allclose(squares.sum(), norm_squared, rtol=1e-12)
        cumulative = np.cumsum(squares) / norm_squared
        spectrum.append({"cut": cut,
                         "rank_for_fraction": {str(f): int(np.searchsorted(cumulative, f) + 1)
                                               for f in (0.9, 0.99, 0.999, 0.9999)},
                         "singular_value": singular.tolist()})
    # Full integer residual numerator, before division by 2000*denominator.
    derivative = commutator(operator)
    residual = {word: -value for word, value in derivative.items()}
    residual[14] = residual.get(14, 0) + SCALE * denominator
    residual[11] = residual.get(11, 0) - SCALE * denominator
    residual = {word: value for word, value in residual.items() if value}
    strongest = sorted(operator, key=lambda w: abs(operator[w]), reverse=True)[:20]
    result = {"span": span, "norm_squared": norm_squared,
              "primitive_profile": profile(operator), "residual_profile": profile(residual),
              "largest_coefficient": [{"word": label(w), "coefficient": operator[w] / denominator}
                                      for w in strongest],
              "schmidt": spectrum,
              "scope": "Numerical tensor-rank diagnostic of one finite exact primitive; not evidence of all-scale convergence."}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"primitive_profile": result["primitive_profile"], "residual_profile": result["residual_profile"],
                      "schmidt_rank": [{"cut": row["cut"], "rank_for_fraction": row["rank_for_fraction"]}
                                       for row in spectrum]}, indent=2))


if __name__ == "__main__":
    main()
