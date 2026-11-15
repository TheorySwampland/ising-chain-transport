"""Check the exact span-three inverse of two balanced local sources.

Run with uv run --no-project python -B
research/ising-energy-diffusion/work/check_local_source_inverse.py.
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
        "--output",
        type=Path,
        default=Path(__file__).with_name("local-source-inverse-check.json"),
    )
    args = parser.parse_args()
    one = Fraction(1)
    source_v = from_labels({"XY": one, "YX": one})
    source_z = from_labels({"ZYZ": one})
    a_v = from_labels({
        "Z": one / (3 * G * G),
        "XZ": one / (6 * G),
        "ZX": one / (6 * G),
        "YY": one / (3 * H),
        "ZZ": (2 * G * G + H * H - 2) / (6 * G * G * H),
        "ZXZ": -one / (3 * G * H),
    })
    a_z = from_labels({
        "Z": -one / (3 * G),
        "XZ": -one / 6,
        "ZX": -one / 6,
        "YY": G / (6 * H),
        "ZZ": (G * G - H * H - 1) / (6 * G * H),
        "ZXZ": -one / (6 * H),
    })
    b_v = from_labels({
        "Z": one / (G * G),
        "XZ": one / (2 * G),
        "ZX": one / (2 * G),
        "ZZ": H / (2 * G * G),
    })
    a_y = from_labels({"Z": one / (2 * G)})
    a_yz = from_labels({"ZZ": one / (2 * G)})
    checks = {
        "delta_a_v_equals_XY_plus_YX": derivative(a_v) == source_v,
        "delta_a_z_equals_ZYZ": derivative(a_z) == source_z,
        "contact_reduction_matches": a_z == scale(add(a_v, scale(b_v, -one)), G / 2),
        "delta_a_y_equals_Y": derivative(a_y) == from_labels({"Y": one}),
        "delta_a_yz_equals_YZ_plus_ZY": derivative(a_yz) == from_labels({"YZ": one, "ZY": one}),
    }
    assert all(checks.values()), checks
    nv = norm_squared(a_v)
    nz = norm_squared(a_z)
    right_inverse_bound = Fraction(3, 8) / (G * G) + nv / 2 + nz
    output = {
        "g": str(G),
        "h": str(H),
        "check": checks,
        "a_v": record(a_v),
        "a_z": record(a_z),
        "a_v_norm_squared_exact": str(nv),
        "a_v_norm_squared": float(nv),
        "a_z_norm_squared_exact": str(nz),
        "a_z_norm_squared": float(nz),
        "four_source_right_inverse_norm_squared_upper_exact": str(right_inverse_bound),
        "four_source_right_inverse_norm_squared_upper": float(right_inverse_bound),
        "scope": "Exact finite Pauli algebra, with all exterior commutator terms retained. No spectral or transport assumption.",
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "all_checks_pass": all(checks.values()),
        "a_v_norm_squared": float(nv),
        "a_z_norm_squared": float(nz),
        "right_inverse_norm_squared_upper": float(right_inverse_bound),
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
