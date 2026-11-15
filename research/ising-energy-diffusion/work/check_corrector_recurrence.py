"""Exact local identities for the all-support corrector ansatz obstruction."""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

from obstruction.local_charge import combine, label


G = Fraction(7, 5)
H = Fraction(1809, 2000)


def add(*parts):
    result = defaultdict(Fraction)
    for coefficient, operator in parts:
        for word, value in operator.items():
            result[word] += coefficient * value
    return {word: value for word, value in result.items() if value}


def derivative(operator, coupling):
    return {word: -2 * value for word, value in combine(operator, coupling).items()}


def norm(operator):
    return sum((value * value for value in operator.values()), Fraction())


def inner(left, right):
    return sum((value * right.get(word, 0) for word, value in left.items()), Fraction())


def encode(text):
    return tuple("IXYZ".index(letter) for letter in text)


def signed(*pairs):
    return {encode(text): value for text, value in pairs}


def display(operator):
    return {label(word): str(value) for word, value in sorted(operator.items())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    j = signed(("YZ", 1), ("ZY", -1))
    a = signed(("XZ", 1), ("ZX", -1))
    c = signed(("XY", 1), ("YX", -1))
    r = signed(("XXZ", 1), ("YYZ", 1), ("ZXX", -1), ("ZYY", -1))
    w = signed(("ZXYZ", 1), ("ZYXZ", -1))
    t = signed(("XXY", 1), ("YXX", -1), ("YZZ", -1), ("ZZY", 1))
    u4 = signed(("YXYZ", 1), ("ZYXY", -1), ("ZXYY", 1),
                ("YYXZ", -1), ("ZZXZ", 1), ("ZXZZ", -1))
    diagonal = (Fraction(1), Fraction(), H)
    full = (Fraction(1), G, H)
    checks = {
        "delta_A": derivative(a, full) == add((-2 * H, j), (2 * G, c)),
        "diagonal_delta_C": derivative(c, diagonal) == add((2, r)),
        "diagonal_delta_R": derivative(r, diagonal) == add((4, w), (-4, c)),
        "diagonal_delta_W": derivative(w, diagonal) == add((-2, r)),
        "diagonal_resonance": derivative(add((1, c), (1, w)), diagonal) == {},
        "transverse_delta_R": derivative(r, (0, 1, 0)) == add((2, t)),
        "full_resonance_leak": derivative(add((1, c), (1, w)), full)
                              == add((2 * G, u4), (-2 * G, a)),
        "no_zero_energy_single_flip": all(H + neighbor_sum != 0 for neighbor_sum in (-2, 0, 2)),
    }
    primitive = add((-1 / (2 * H), a), (-G / (8 * H), r))
    residual = add((1, j), (-1, derivative(primitive, full)))
    checks["first_resonant_residual"] = residual == add(
        (G / (2 * H), c), (G / (2 * H), w), (G * G / (4 * H), t))
    image = []
    for distance in range(1, 7):
        ar = {(1,) + (0,) * (distance - 1) + (3,): 1,
              (3,) + (0,) * (distance - 1) + (1,): -1}
        dr = derivative(ar, full)
        expected_norm = 8 * (G * G + H * H) + (16 if distance >= 2 else 0)
        checks[f"two_spin_norm_r{distance}"] = norm(dr) == expected_norm
        checks[f"two_spin_target_r{distance}"] = inner(dr, j) == (-4 * H if distance == 1 else 0)
        checks[f"two_spin_orthogonality_r{distance}"] = all(inner(dr, previous) == 0 for previous in image)
        image.append(dr)
    alpha = (H * H - 2) / (H * (H * H - 4))
    beta = -1 / (H * H - 4)
    gamma = 2 / (H * (H * H - 4))
    checks["inverse_neighbor_field"] = all(
        alpha + beta * (left + right) + gamma * left * right == 1 / (H + left + right)
        for left in (-1, 1) for right in (-1, 1)
    )
    for length in range(3, 7):
        diagonal_odd = {(3,) * length + (0, 3): 1,
                        (3, 0) + (3,) * length: -1}
        checks[f"diagonal_odd_primitive_norm_r{length}"] = norm(diagonal_odd) == 2
        checks[f"diagonal_odd_transverse_norm_r{length}"] = (
            norm(derivative(diagonal_odd, (0, 1, 0))) == 8 * (length + 1)
        )
    assert all(checks.values()), checks
    result = {
        "g": str(G), "h": str(H),
        "diagonal_resonant_vector": display(add((1, c), (1, w))),
        "first_primitive": display(primitive),
        "first_residual": display(residual),
        "first_residual_norm_squared": str(norm(residual)),
        "all_distance_two_spin_best_normalized_residual": str(G * G / (G * G + H * H)),
        "diagonal_inverse_first_residual_floor_squared": str(G * G / (H * H)),
        "single_flip_energy_difference_up_to_sign": [str(2 * (H + neighbor_sum))
                                                     for neighbor_sum in (-2, 0, 2)],
        "inverse_neighbor_field_coefficient": {"identity": str(alpha),
                                                "each_neighbor_Z": str(beta),
                                                "neighbor_ZZ": str(gamma)},
        "check": checks,
        "scope": "Finite exact identities; the all-separation, diagonal-resonance, and unbounded-inverse-recursion proofs are in corrector-ansatz.md.",
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
