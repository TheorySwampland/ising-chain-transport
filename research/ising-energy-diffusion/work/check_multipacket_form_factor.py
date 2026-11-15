"""Exact first-current-derivative form factor against three symmetrized energies."""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
import json
from pathlib import Path

from current_moment import G, H, PHASE


def add_polynomial(left, right, scale=Fraction(1)):
    result = defaultdict(Fraction, left)
    for key, value in right.items():
        result[key] += scale * value
    return {key: value for key, value in result.items() if value}


def multiply_polynomial(left, right):
    result = defaultdict(Fraction)
    for (r, s), value in left.items():
        for (u, v), other in right.items():
            result[r + u, s + v] += value * other
    return {key: value for key, value in result.items() if value}


def multiply_phase(left: int, right: int) -> int:
    phase = 0
    while left or right:
        phase += PHASE[left & 3][right & 3]
        left >>= 2
        right >>= 2
    return phase % 4


def symmetrized_trace_six(force: int, words: tuple[int, int, int]) -> int:
    if words[0] ^ words[1] ^ words[2] != force:
        return 0
    real = imaginary = 0
    for ordered in permutations(words):
        word = phase = 0
        for factor in ordered:
            phase += multiply_phase(word, factor)
            word ^= factor
        phase %= 4
        real += (1 if phase == 0 else -1 if phase == 2 else 0)
        imaginary += (1 if phase == 1 else -1 if phase == 3 else 0)
    assert imaginary == 0
    return real


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    # 4000 e_x = 4000 ZZ + 2800(X_x+X_(x+1)) + 1809(Z_x+Z_(x+1)).
    scale = 4000
    energy = {}
    for x in range(-3, 4):
        shift = 2 * (x + 3)
        energy[x] = {15 << shift: scale, 1 << shift: 2800,
                     4 << shift: 2800, 3 << shift: 1809, 12 << shift: 1809}
    force = {13 << 6: 1, 7 << 6: -1}  # X_0 Z_1 - Z_0 X_1.
    polynomial = defaultdict(int)
    for x, y, z in product(range(-3, 4), repeat=3):
        for first, a in energy[x].items():
            for second, b in energy[y].items():
                for third, c in energy[z].items():
                    words = (first, second, third)
                    value = sum(sign * symmetrized_trace_six(word, words)
                                for word, sign in force.items())
                    if value:
                        # z1^x z2^y z3^z, with z1 z2 z3 = 1.
                        polynomial[x - z, y - z] += a * b * c * value
    physical = {key: 2 * G * H * Fraction(value, 6 * scale**3)
                for key, value in polynomial.items() if value}
    sigma1 = {(1, 0): Fraction(1), (0, 1): Fraction(1), (-1, -1): Fraction(1)}
    sigma2 = {(-1, 0): Fraction(1), (0, -1): Fraction(1), (1, 1): Fraction(1)}
    odd_factor = add_polynomial(sigma1, sigma2, -1)
    even_factor = {(0, 0): Fraction(17, 6)}
    even_factor = add_polynomial(even_factor, add_polynomial(sigma1, sigma2), 2)
    even_factor = add_polynomial(even_factor, multiply_polynomial(sigma1, sigma2), Fraction(1, 2))
    predicted = {key: -G * G * H * H * value
                 for key, value in multiply_polynomial(odd_factor, even_factor).items()}
    checks = {
        "exact_laurent_factorization": physical == predicted,
        "inversion_odd": physical == {(-r, -s): -value for (r, s), value in physical.items()},
        "first_two_momenta_symmetric": physical == {(s, r): value for (r, s), value in physical.items()},
        "momenta_cyclic_symmetric": physical == {(-s, r - s): value for (r, s), value in physical.items()},
    }
    assert all(checks.values()), checks
    result = {
        "meaning": "Per-site tracial form factor of i[H,J] against symmetrized E(p1) E(p2) E(p3), p1+p2+p3=0; z_a=exp(-i p_a).",
        "coefficient": [{"z1_power": r, "z2_power": s, "exact": str(value)}
                        for (r, s), value in sorted(physical.items())],
        "nonzero_monomial": len(physical),
        "factorization": "-g^2 h^2 (sigma1-sigma2) [sigma1 sigma2/2 + 2(sigma1+sigma2) + 17/6]",
        "leading_i_p1_p2_p3_coefficient_exact": str(-Fraction(58, 3) * G * G * H * H),
        "check": checks,
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
