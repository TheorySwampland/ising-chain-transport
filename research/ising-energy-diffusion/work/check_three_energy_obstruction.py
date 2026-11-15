# /// script
# dependencies = ["sympy>=1.14"]
# ///
"""Exact symbolic contact check for the oriented triple-energy obstruction."""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path

import sympy as sp

import check_relative_contact as pauli
from current_moment import G, H, PHASE, canonical


g = sp.symbols("g", real=True, nonzero=True)
h = sp.symbols("h", real=True)
pauli.G, pauli.H = g, h


def clean(operator):
    return {word: value for word, coefficient in operator.items()
            if (value := sp.factor(coefficient)) != 0}


def sym3(a, b, c):
    return clean(pauli.scale(pauli.add(
        pauli.jordan(a, pauli.jordan(b, c)),
        pauli.jordan(b, pauli.jordan(c, a)),
        pauli.jordan(c, pauli.jordan(a, b)),
    ), Fraction(1, 3)))


@lru_cache(None)
def triple(r, s):
    return clean(pauli.quotient(sym3(
        pauli.energy(2), pauli.energy(2 + r), pauli.energy(2 + r + s))))


def oriented(r, s):
    return clean(pauli.add(triple(r, s), pauli.scale(triple(s, r), -1)))


def derivative(operator):
    result = defaultdict(lambda: sp.Integer(0))
    for word, coefficient in operator.items():
        length = (word.bit_length() + 1) // 2
        for site in range(length):
            local = (word >> (2 * site)) & 3
            for letter, coupling in ((1, g), (3, h)):
                phase = PHASE[letter][local]
                if phase & 1:
                    target = canonical(word ^ (letter << (2 * site)))
                    result[target] += (-2 if phase == 1 else 2) * coupling * coefficient
        for site in range(-1, length):
            shifted = word << 2 if site == -1 else word
            position = max(site, 0)
            phase = (PHASE[3][(shifted >> (2 * position)) & 3]
                     + PHASE[3][(shifted >> (2 * (position + 1))) & 3]) % 4
            if phase & 1:
                target = canonical(shifted ^ (15 << (2 * position)))
                result[target] += (-2 if phase == 1 else 2) * coefficient
    return clean(result)


def inner(left, right):
    return sp.factor(sum(coefficient * right.get(word, 0)
                         for word, coefficient in left.items()))


def flux_u(r, s):
    return clean(pauli.quotient(pauli.add(
        sym3(pauli.current(2), pauli.energy(2 + r), pauli.energy(2 + r + s)),
        pauli.scale(sym3(pauli.energy(2), pauli.current(3 + r),
                         pauli.energy(2 + r + s)), -1))))


def flux_v(r, s):
    return clean(pauli.quotient(pauli.add(
        sym3(pauli.energy(2), pauli.current(2 + r), pauli.energy(2 + r + s)),
        pauli.scale(sym3(pauli.energy(2), pauli.energy(2 + r),
                         pauli.current(3 + r + s)), -1))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("three-energy-obstruction-check.json"))
    args = parser.parse_args()
    j = pauli.from_labels({"YZ": 1, "ZY": -1})
    v = pauli.from_labels({"XY": 1, "YX": -1})
    a = pauli.from_labels({"XZ": 1, "ZX": -1})
    r3 = pauli.from_labels({"XXZ": 1, "ZXX": -1, "YYZ": 1, "ZYY": -1})
    witness = clean(pauli.add(j, pauli.scale(v, h / g)))
    checks = {
        "delta_j": derivative(j) == pauli.scale(a, 2 * h),
        "delta_a": derivative(a) == clean(pauli.add(pauli.scale(v, 2 * g), pauli.scale(j, -2 * h))),
        "delta_v": derivative(v) == clean(pauli.add(pauli.scale(a, -2 * g), pauli.scale(r3, 2))),
        "delta_witness": derivative(witness) == pauli.scale(r3, 2 * h / g),
        "smallest_corner": oriented(0, 1) == pauli.scale(a, -2 * g * h / 3),
    }
    expected_current = {(0, 1): 4 * g * h**2 / 3,
                        (0, 2): g * h**2,
                        (1, 2): g * h**2 / 2}
    contact_rows = []
    for r, s in ((0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3)):
        p = oriented(r, s)
        dp = derivative(p)
        key = f"{r},{s}"
        checks[f"R3_orthogonal_{key}"] = inner(r3, p) == 0
        checks[f"witness_orthogonal_derivative_{key}"] = inner(witness, dp) == 0
        checks[f"current_contact_{key}"] = sp.factor(inner(j, dp) / 2 - expected_current.get((r, s), 0)) == 0
        checks[f"R3_word_absence_{key}"] = all(p.get(word, 0) == 0 for word in r3)
        contact_rows.append({"r": r, "s": s, "primitive": pauli.record(p),
                             "current_coefficient": str(inner(j, dp) / 2),
                             "other_current_coefficient": str(inner(v, dp) / 2),
                             "witness_derivative_overlap": str(inner(r3, p))})

    for r, s in ((0, 0), (0, 1), (1, 0), (1, 2), (2, 1), (2, 2)):
        divergence = clean(pauli.add(flux_u(r, s), pauli.scale(flux_u(r - 1, s), -1),
                                     flux_v(r, s), pauli.scale(flux_v(r, s - 1), -1)))
        checks[f"relative_continuity_{r},{s}"] = derivative(triple(r, s)) == divergence

    q = g**2 + h**2
    optimum = pauli.scale(a, -h / (2 * q))
    residual = clean(pauli.add(j, pauli.scale(derivative(optimum), -1)))
    checks["attaining_primitive_in_triple_span"] = clean(pauli.scale(oriented(0, 1), 3 / (4 * g * q))) == clean(optimum)
    checks["optimal_residual_is_witness"] = residual == clean(pauli.scale(witness, g**2 / q))
    checks["sharp_floor"] = sp.factor(inner(residual, residual) / 2 - g**2 / q) == 0
    assert all(checks.values()), {name: passed for name, passed in checks.items() if not passed}
    substitutions = {g: sp.Rational(G.numerator, G.denominator), h: sp.Rational(H.numerator, H.denominator)}
    floor = sp.factor((g**2 / q).subs(substitutions))
    result = {
        "check": checks,
        "witness": pauli.record(witness),
        "witness_derivative": pauli.record(derivative(witness)),
        "witness_norm_squared": str(inner(witness, witness)),
        "contact": contact_rows,
        "attaining_primitive": pauli.record(clean(optimum)),
        "attaining_primitive_norm_squared": str(inner(optimum, optimum)),
        "attaining_residual": pauli.record(residual),
        "normalized_residual_floor": str(g**2 / q),
        "target_floor_exact": str(floor),
        "target_floor": float(floor),
        "scope": "Symbolic finite-contact algebra. The all-separation and Hilbert-closure extension is proved in three-energy-current-obstruction.md. This floor restricts the triple-energy primitive ansatz and is not a lower bound on the actual Drude weight.",
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"checks_passed": len(checks), "target_floor_exact": str(floor),
                      "target_floor": float(floor), "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
