"""Exact analytic five-copy frame for the two excluded output sources.

This constructs two explicit local trials; it performs no rank or support search.
Run with uv run --no-project python -B
research/ising-energy-diffusion/work/check_output_atom_frame.py.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path

from check_relative_contact import (
    G, H, add, derivative, from_labels, norm_squared, record, scale,
)


def inner(left, right):
    return sum((value * right.get(key, 0) for key, value in left.items()), Fraction())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("output-atom-frame-check.json"))
    args = parser.parse_args()
    directory = Path(__file__).parent
    recurrence = json.loads((directory / "short-source-recurrence-check.json").read_text())
    local = json.loads((directory / "local-source-inverse-check.json").read_text())
    triple = json.loads((directory / "yyy-inverse-check.json").read_text())
    convert = lambda data: from_labels({key: Fraction(value) for key, value in data.items()})
    one = Fraction(1)
    q = [from_labels({"XIY": one, "YIX": one}),
         from_labels({"XZY": one, "YZX": one})]
    copies = [
        from_labels({"ZYIZ": one, "ZIYZ": one}),
        from_labels({"ZYZZ": one, "ZZYZ": one}),
        from_labels({"ZYIX": one, "XIYZ": one}),
        from_labels({"ZXIY": one, "YIXZ": one}),
        from_labels({"ZXZY": one, "YZXZ": one}),
    ]
    a_z = convert(local["a_z"])
    a_yyy = convert(triple["inverse"])
    primitive = [
        scale(convert(recurrence["B1"]), -G),
        scale(convert(recurrence["B2"]), -G),
        from_labels({"XIX": -one / 2}),
        from_labels({"YIY": one / 2, "ZIZ": one / 2}),
        add(from_labels({"YZY": one / 2, "ZZZ": one / 2}),
            scale(a_yyy, -G), scale(a_z, -G)),
    ]
    # Each column means delta b_j = copy_j - q A[:,j].
    a = [[G, Fraction(), -H, -H, -one],
         [Fraction(), G, -one, -one, -H]]
    m = [[Fraction(i == j) + sum(a[i][k] * a[j][k] for k in range(5))
          for j in range(2)] for i in range(2)]
    determinant = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    inverse = [[m[1][1] / determinant, -m[0][1] / determinant],
               [-m[1][0] / determinant, m[0][0] / determinant]]
    checks = {}
    for k in range(5):
        expected = add(copies[k], scale(q[0], -a[0][k]), scale(q[1], -a[1][k]))
        checks[f"copy_identity_{k + 1}"] = derivative(primitive[k]) == expected
    vectors = q + copies
    checks["raw_source_gram_two_identity"] = all(
        inner(vectors[i], vectors[j]) == 2 * (i == j)
        for i in range(7) for j in range(7))
    trial = []
    residual = []
    for column in range(2):
        value = {}
        for k in range(5):
            coefficient = -sum(a[row][k] * inverse[row][column] for row in range(2))
            value = add(value, scale(primitive[k], coefficient))
        trial.append(value)
        residual.append(add(q[column], scale(derivative(value), -one)))
    residual_gram = [[inner(residual[i], residual[j]) / 2 for j in range(2)]
                     for i in range(2)]
    checks["normalized_residual_gram_equals_M_inverse"] = residual_gram == inverse
    assert all(checks.values()), checks
    output = {
        "g": str(G), "h": str(H), "check": checks,
        "M_exact": [[str(value) for value in row] for row in m],
        "atom_matrix_upper_exact": [[str(value) for value in row] for row in inverse],
        "atom_matrix_upper": [[float(value) for value in row] for row in inverse],
        "raw_copy_primitive": [record(value) for value in primitive],
        "raw_q_trial": [record(value) for value in trial],
        "raw_q_residual": [record(value) for value in residual],
        "normalized_trial_gram_exact": [[str(inner(trial[i], trial[j]) / 2)
                                          for j in range(2)] for i in range(2)],
        "scope": "Exact positive upper bound on V-dagger P0 V, with V columns q_i/sqrt(2). It does not prove the output atom vanishes.",
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"all_checks_pass": all(checks.values()),
                      "atom_matrix_upper": output["atom_matrix_upper"],
                      "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
