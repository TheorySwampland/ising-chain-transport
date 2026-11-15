"""Exact finite-contact identities for the symmetric energy density.

Run with uv run --no-project python -B
research/ising-energy-diffusion/work/check_relative_contact.py.
All local products and commutators retain rational coefficients. Identity
components are removed before passing to the fluctuation Hilbert space.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

from current_moment import G, H, PHASE, SCALE, canonical, commutator


def word(text: str) -> int:
    return sum("IXYZ".index(letter) << (2 * site) for site, letter in enumerate(text))


def label(value: int) -> str:
    return "".join("IXYZ"[(value >> (2 * site)) & 3]
                   for site in range((value.bit_length() + 1) // 2))


def add(*operators: dict[int, Fraction]) -> dict[int, Fraction]:
    result: defaultdict[int, Fraction] = defaultdict(Fraction)
    for operator in operators:
        for key, coefficient in operator.items():
            result[key] += coefficient
    return {key: coefficient for key, coefficient in result.items() if coefficient}


def scale(operator: dict[int, Fraction], coefficient: Fraction) -> dict[int, Fraction]:
    return {key: coefficient * value for key, value in operator.items()
            if coefficient * value}


def jordan(left: dict[int, Fraction], right: dict[int, Fraction]) -> dict[int, Fraction]:
    """Return the local Jordan product before translation canonicalization."""
    result: defaultdict[int, Fraction] = defaultdict(Fraction)
    for a, ca in left.items():
        for b, cb in right.items():
            phase = sum(PHASE[(a >> (2 * site)) & 3][(b >> (2 * site)) & 3]
                        for site in range((max(a, b).bit_length() + 1) // 2)) % 4
            if phase % 2 == 0:
                result[a ^ b] += (1 if phase == 0 else -1) * ca * cb
    return {key: coefficient for key, coefficient in result.items() if coefficient}


def quotient(operator: dict[int, Fraction]) -> dict[int, Fraction]:
    result: defaultdict[int, Fraction] = defaultdict(Fraction)
    for key, coefficient in operator.items():
        if key:
            result[canonical(key)] += coefficient
    return {key: coefficient for key, coefficient in result.items() if coefficient}


def energy(site: int) -> dict[int, Fraction]:
    return {word("ZZ") << (2 * site): Fraction(1),
            word("X") << (2 * site): G / 2,
            word("X") << (2 * (site + 1)): G / 2,
            word("Z") << (2 * site): H / 2,
            word("Z") << (2 * (site + 1)): H / 2}


def current(site: int) -> dict[int, Fraction]:
    return {word("YZ") << (2 * site): G,
            word("ZY") << (2 * (site - 1)): -G}


def derivative(operator: dict[int, Fraction]) -> dict[int, Fraction]:
    return scale(commutator(operator), Fraction(1, SCALE))


def from_labels(terms: dict[str, Fraction]) -> dict[int, Fraction]:
    return {word(key): value for key, value in terms.items() if value}


def record(operator: dict[int, Fraction]) -> dict[str, str]:
    return {label(key): str(value)
            for key, value in sorted(operator.items(), key=lambda item: (len(label(item[0])), label(item[0])))}


def norm_squared(operator: dict[int, Fraction]) -> Fraction:
    return sum((value * value for value in operator.values()), Fraction())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("relative-contact-check.json"))
    args = parser.parse_args()
    # A common one-site shift keeps every local site index nonnegative.
    pair = [quotient(jordan(energy(1), energy(1 + r))) for r in range(5)]
    contact = [quotient(add(jordan(current(1), energy(1 + r)),
                            scale(jordan(energy(1), current(2 + r)), Fraction(-1))))
               for r in range(5)]
    expected_p0 = from_labels({"Z": 2 * H, "XX": G * G / 2,
                              "XZ": G * H / 2, "ZX": G * H / 2, "ZZ": H * H / 2})
    expected_p1 = from_labels({"Z": H, "XX": G * G / 2,
                              "XZ": G * H / 2, "ZX": G * H / 2, "ZZ": H * H / 2,
                              "XZZ": G / 2, "ZZX": G / 2, "ZZZ": H,
                              "XIX": G * G / 4, "XIZ": G * H / 4,
                              "ZIX": G * H / 4, "ZIZ": 1 + H * H / 4})
    expected_d0 = from_labels({"Y": G * H, "ZYZ": -G * H,
                              "XYZ": -G * G / 2, "ZYX": -G * G / 2})
    expected_d1 = add(expected_d0, from_labels({
        "XZY": G * G / 2, "YZX": G * G / 2,
        "YZZ": G * H / 2, "ZZY": G * H / 2,
        "YIZ": G, "ZIY": G,
        "XIYZ": -G * G / 2, "ZYIX": -G * G / 2,
        "ZYZZ": -G, "ZZYZ": -G,
        "ZYIZ": -G * H / 2, "ZIYZ": -G * H / 2}))
    checks = {"P0_coefficients": pair[0] == expected_p0,
              "P1_coefficients": pair[1] == expected_p1,
              "D0_coefficients": contact[0] == expected_d0,
              "D1_coefficients": contact[1] == expected_d1}
    primitive = scale(pair[0], Fraction(1, 2))
    norms = []
    primitive_archive = {}
    for r in range(5):
        if r:
            primitive = add(primitive, pair[r])
        checks[f"delta_B{r}_equals_D{r}"] = derivative(primitive) == contact[r]
        norms.append({"r": r, "norm_squared_exact": str(norm_squared(primitive)),
                      "norm_squared": float(norm_squared(primitive))})
        primitive_archive[f"B{r}"] = record(primitive)
    bv = from_labels({"Z": 1 / (G * G), "XZ": 1 / (2 * G),
                      "ZX": 1 / (2 * G), "ZZ": H / (2 * G * G)})
    checks["delta_Bv_equals_v_minus_2ZYZ_over_g"] = derivative(bv) == from_labels({
        "XY": Fraction(1), "YX": Fraction(1), "ZYZ": -2 / G})
    checks["all_contact_v_coefficients_zero"] = all(
        operator.get(word("XY"), 0) == operator.get(word("YX"), 0) == 0
        for operator in contact)
    assert all(checks.values()), checks
    output = {"g": str(G), "h": str(H), "check": checks,
              "P0": record(pair[0]), "P1": record(pair[1]),
              "D0": record(contact[0]), "D1": record(contact[1]),
              "primitive_norm": norms, "primitive": primitive_archive, "Bv": record(bv),
              "Bv_norm_squared_exact": str(norm_squared(bv)),
              "scope": "Finite exact contact algebra only; no dynamical or spectral assumption."}
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"all_checks_pass": all(checks.values()),
                      "primitive_norm": norms, "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
