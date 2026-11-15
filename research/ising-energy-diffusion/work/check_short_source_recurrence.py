"""Exact local reductions and the first three X Z^n X recurrences.

Run with uv run --no-project python -B
research/ising-energy-diffusion/work/check_short_source_recurrence.py.
The all-n recurrence and its restricted-ansatz implication are proved in the
companion note; this checker retains the finite Pauli algebra only.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path

from check_relative_contact import (
    G, H, add, derivative, from_labels, label, norm_squared, record, scale,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("short-source-recurrence-check.json"),
    )
    args = parser.parse_args()
    one = Fraction(1)
    a_v = from_labels({
        "Z": one / (3 * G * G), "XZ": one / (6 * G), "ZX": one / (6 * G),
        "YY": one / (3 * H),
        "ZZ": (2 * G * G + H * H - 2) / (6 * G * G * H),
        "ZXZ": -one / (3 * G * H),
    })
    a_z = from_labels({
        "Z": -one / (3 * G), "XZ": -one / 6, "ZX": -one / 6,
        "YY": G / (6 * H),
        "ZZ": (G * G - H * H - 1) / (6 * G * H),
        "ZXZ": -one / (6 * H),
    })
    b_1 = add(from_labels({
        "XIZ": one / (2 * G), "ZIX": one / (2 * G),
        "ZIZ": H / (2 * G * G), "ZZZ": one / (2 * G * G),
    }), scale(a_z, -one / G))
    b_2 = add(from_labels({
        "XZZ": one / (2 * G), "ZZX": one / (2 * G), "XX": one / 2,
        "ZZZ": H / (2 * G * G), "ZIZ": one / (2 * G * G),
    }), scale(a_v, H), scale(a_z, -H / G))
    expected_1 = from_labels({
        "XIY": one, "YIX": one, "ZYIZ": -one / G, "ZIYZ": -one / G,
    })
    expected_2 = from_labels({
        "XZY": one, "YZX": one, "ZYZZ": -one / G, "ZZYZ": -one / G,
    })
    checks = {
        "B1_reduction": derivative(b_1) == expected_1,
        "B2_reduction": derivative(b_2) == expected_2,
    }
    strings = []
    for n in (1, 2, 3):
        primitive = from_labels({"X" + "Z" * n + "X": one})
        terms = [
            ("Y" + "Z" * n + "X", -2 * H),
            ("X" + "Z" * n + "Y", -2 * H),
            ("YI" + "Z" * (n - 1) + "X", Fraction(-2)),
            ("X" + "Z" * (n - 1) + "IY", Fraction(-2)),
            ("ZY" + "Z" * n + "X", Fraction(-2)),
            ("X" + "Z" * n + "YZ", Fraction(-2)),
        ]
        terms += [("X" + "Z" * (j - 1) + "Y" + "Z" * (n - j) + "X", 2 * G)
                  for j in range(1, n + 1)]
        expected_labels = {}
        for text, coefficient in terms:
            expected_labels[text] = expected_labels.get(text, Fraction()) + coefficient
        actual = derivative(primitive)
        checks[f"string_recurrence_n{n}"] = actual == from_labels(expected_labels)
        bulk = {key: value for key, value in actual.items()
                if label(key).startswith("X") and label(key).endswith("X")}
        checks[f"bulk_leakage_n{n}"] = norm_squared(bulk) == 4 * G * G * n
        strings.append({
            "n": n, "derivative": record(actual),
            "bulk_squared_norm_exact": str(norm_squared(bulk)),
        })
    assert all(checks.values()), checks
    denominator = G * G + 2 + 2 * H * H
    floor_1 = 2 * (G * G + 2 * H * H) / denominator
    floor_2 = 2 * (G * G + 2) / denominator
    output = {
        "g": str(G), "h": str(H), "check": checks,
        "B1": record(b_1), "B1_derivative": record(expected_1),
        "B1_norm_squared_exact": str(norm_squared(b_1)),
        "B2": record(b_2), "B2_derivative": record(expected_2),
        "B2_norm_squared_exact": str(norm_squared(b_2)),
        "string": strings,
        "restricted_q1_residual_squared_floor_exact": str(floor_1),
        "restricted_q1_residual_squared_floor": float(floor_1),
        "restricted_q2_residual_squared_floor_exact": str(floor_2),
        "restricted_q2_residual_squared_floor": float(floor_2),
        "scope": "The residual floors apply only to scalar sums of X Z^n X, plus primitives whose sources lie in F10. They are not full Hilbert-space spectral or inverse obstructions.",
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "all_checks_pass": all(checks.values()),
        "q1_residual_squared_floor": float(floor_1),
        "q2_residual_squared_floor": float(floor_2),
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
