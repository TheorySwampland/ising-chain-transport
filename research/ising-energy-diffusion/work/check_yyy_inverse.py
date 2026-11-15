"""Exact span-four inverse of YYY, with full exterior commutator rows.

Run with uv run --no-project python -B
research/ising-energy-diffusion/work/check_yyy_inverse.py.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path

from check_relative_contact import (
    G,
    H,
    add,
    derivative,
    from_labels,
    norm_squared,
    record,
    scale,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("yyy-inverse-check.json"),
    )
    args = parser.parse_args()
    one = Fraction(1)
    c = G * G + H * H - 1
    d = G * G + 2 * H * H - 2
    r = 2 * H * H - G * G - 2
    a_v = from_labels({
        "Z": one / (3 * G * G),
        "XZ": one / (6 * G), "ZX": one / (6 * G),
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
    base = from_labels({
        "ZXXZ": one, "YXY": -G, "XXZ": H, "ZXX": H,
        "YYZ": 2 * H, "ZYY": 2 * H, "ZZZ": 2 * H,
    })
    inverse = from_labels({
        "ZXXZ": one / (10 * G * H), "YXY": -one / (10 * H),
        "XXZ": one / (10 * G), "ZXX": one / (10 * G),
        "YYZ": one / (5 * G), "ZYY": one / (5 * G), "ZZZ": one / (5 * G),
        "Z": r / (15 * G**3), "XX": H / (10 * G),
        "XZ": r / (30 * G * G), "ZX": r / (30 * G * G),
        "YY": c / (30 * G * H),
        "ZZ": (G**4 - 5 * G * G + 2 * H**4 - 6 * H * H + 4) / (30 * G**3 * H),
        "ZXZ": -2 * c / (15 * G * G * H),
    })
    compact = scale(add(
        base, from_labels({"YY": -c, "ZZ": -c, "XX": H * H}),
        scale(a_z, 4 * G * H), scale(a_v, 2 * H * d),
    ), one / (10 * G * H))
    base_derivative = add(
        from_labels({"YYY": 10 * G * H, "ZYZ": -4 * G * H,
                     "XY": -2 * H * d, "YX": -2 * H * d}),
        scale(derivative(from_labels({"YY": one, "ZZ": one})), c),
        scale(derivative(from_labels({"XX": one})), -H * H),
    )
    s = from_labels({"XXZ": one, "ZXX": one, "YYZ": one, "ZYY": one})
    ds = from_labels({
        "XXY": 2 * G, "YXX": 2 * G, "YYY": 4 * G,
        "ZYZ": -4 * G, "YZZ": -2 * G, "ZZY": -2 * G,
    })
    vertex_primitive = scale(add(inverse, scale(a_z, -one)), 2 * G)
    checks = {
        "expanded_equals_compact_inverse": inverse == compact,
        "delta_inverse_equals_YYY": derivative(inverse) == from_labels({"YYY": one}),
        "base_cancellation_identity": derivative(base) == base_derivative,
        "span_three_obstruction_identity": derivative(s) == ds,
        "vertex_primitive_derivative": derivative(vertex_primitive) == from_labels({
            "YYY": 2 * G, "ZYZ": -2 * G,
        }),
    }
    assert all(checks.values()), checks
    norm = norm_squared(inverse)
    previous_bound = Fraction(3, 8) / (G * G) + norm_squared(a_v) / 2 + norm_squared(a_z)
    enlarged_bound = previous_bound + norm
    output = {
        "g": str(G), "h": str(H), "check": checks,
        "inverse": record(inverse), "inverse_norm_squared_exact": str(norm),
        "inverse_norm_squared": float(norm),
        "vertex_primitive": record(vertex_primitive),
        "vertex_primitive_norm_squared_exact": str(norm_squared(vertex_primitive)),
        "five_source_right_inverse_norm_squared_upper_exact": str(enlarged_bound),
        "five_source_right_inverse_norm_squared_upper": float(enlarged_bound),
        "scope": "Exact finite Pauli identities. Minimal span is proved analytically in the note; no larger-support invertibility claim.",
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "all_checks_pass": all(checks.values()),
        "inverse_norm_squared": float(norm),
        "five_source_right_inverse_norm_squared_upper": float(enlarged_bound),
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
