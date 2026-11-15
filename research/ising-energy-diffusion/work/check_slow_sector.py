"""Exact finite Pauli check of the three-cluster identities in slow-sector.md.

Reuses current_moment.py; no finite matrix, truncation, or floating rank test.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

from current_moment import SCALE, commutator, inner


def reflect(word: int) -> int:
    result = 0
    while word:
        result = (result << 2) | (word & 3)
        word >>= 2
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    # 2000 q has coefficients 2000 ZZ + 2800 X + 1809 Z.
    q = {15: 2000, 1: 2800, 3: 1809}
    coefficient = {(4, 12): 1, (5, 12): 2, (4, 13): -1}
    operator: defaultdict[int, int] = defaultdict(int)
    for (r, s), amplitude in coefficient.items():
        for first, a in q.items():
            for middle, b in q.items():
                for last, c in q.items():
                    word = first | (middle << (2 * r)) | (last << (2 * (r + s)))
                    operator[word] += amplitude * a * b * c

    chi_scaled = inner(q, q)
    coefficient_norm = sum(value * value for value in coefficient.values())
    gradient_norm = 0
    for dr, ds in ((-1, 0), (1, -1), (0, 1)):
        support = set(coefficient) | {(r - dr, s - ds) for r, s in coefficient}
        gradient_norm += sum(
            (coefficient.get((r + dr, s + ds), 0)
             - coefficient.get((r, s), 0)) ** 2
            for r, s in support
        )

    norm = inner(operator, operator)
    derivative = commutator(operator)
    derivative_norm = Fraction(inner(derivative, derivative), SCALE**2)
    # i[H, 2000 q_x] = (-5600 ZY)_(x-1) - (-5600 ZY)_x.
    expected_derivative_norm = 5600**2 * chi_scaled**2 * gradient_norm

    odd: defaultdict[int, int] = defaultdict(int, operator)
    for word, value in operator.items():
        odd[reflect(word)] -= value
    odd_norm = inner(odd, odd)
    odd_derivative = commutator(odd)
    odd_derivative_norm = Fraction(inner(odd_derivative, odd_derivative), SCALE**2)
    # B† annihilates these words and B multiplies leading-X norm by four.
    v1_norm_ratio = Fraction(
        4 * sum(value**2 for word, value in odd.items() if word & 3 == 1),
        odd_norm,
    )

    checks = {
        "triple_norm_identity": norm == chi_scaled**3 * coefficient_norm,
        "three_direction_gradient_identity": derivative_norm == expected_derivative_norm,
        "reflection_odd_norm_identity": odd_norm == 2 * norm,
        "reflection_odd_force_identity": odd_derivative_norm == 2 * derivative_norm,
        "v1_constant_norm_identity": v1_norm_ratio == Fraction(4 * 2800**2, chi_scaled),
    }
    assert all(checks.values()), checks
    result = {
        "coefficient": [{"r": r, "s": s, "value": value}
                        for (r, s), value in coefficient.items()],
        "hamiltonian_scale": SCALE,
        "q_norm_squared_scaled": chi_scaled,
        "coefficient_norm_squared": coefficient_norm,
        "coefficient_gradient_norm_squared": gradient_norm,
        "triple_operator_pauli_terms": len(operator),
        "triple_operator_norm_squared": str(norm),
        "physical_derivative_norm_squared": str(derivative_norm),
        "normalized_derivative_norm_squared": str(derivative_norm / norm),
        "normalized_v1_norm_squared": str(v1_norm_ratio),
        "check": checks,
        "scope": "Finite exact check of formulas (2), (4), (8), and (13); general proof is in slow-sector.md.",
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
