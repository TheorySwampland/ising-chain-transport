#!/usr/bin/env python3
"""Exact finite-ring checks for the fixed-coupling local-current obstruction.

Run with uv run. No numerical linear algebra or external package is needed.
The trace is evaluated directly in the computational basis with integer Pauli
phases, independently of the single-cycle trace proof in the companion note.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


SCALE = 2000
G = Fraction(7, 5)
H = Fraction(1809, 2000)
CHI = 1 + G * G + H * H
Term = tuple[int, int, int, int]  # coefficient, flip mask, sign mask, i exponent


def term(coefficient: int, word: dict[int, str]) -> Term:
    flip = sum(1 << site for site, letter in word.items() if letter in "XY")
    sign = sum(1 << site for site, letter in word.items() if letter in "YZ")
    phase = sum(letter == "Y" for letter in word.values())
    return coefficient, flip, sign, phase


def hamiltonian(size: int) -> list[Term]:
    answer = []
    for site in range(size):
        answer.extend([
            term(SCALE, {site: "Z", (site + 1) % size: "Z"}),
            term(2800, {site: "X"}),
            term(1809, {site: "Z"}),
        ])
    return answer


def current(size: int) -> list[Term]:
    return [
        term(coefficient, {site: left, (site + 1) % size: right})
        for site in range(size)
        for coefficient, left, right in [(1, "Y", "Z"), (-1, "Z", "Y")]
    ]


def translated(state: int, size: int, power: int) -> int:
    """T sends the spin at site x to site x+1."""
    power %= size
    if power == 0:
        return state
    return ((state << power) & ((1 << size) - 1)) | (state >> (size - power))


def trace_product(left: list[Term], right: list[Term], size: int, power: int) -> tuple[int, int]:
    """Unnormalized Tr(left right T**power), using integer arithmetic."""
    real = imag = 0
    for state in range(1 << size):
        shifted = translated(state, size, power)
        for coefficient_b, flip_b, sign_b, phase_b in right:
            middle = shifted ^ flip_b
            exponent_b = phase_b + 2 * (shifted & sign_b).bit_count()
            for coefficient_a, flip_a, sign_a, phase_a in left:
                if middle ^ flip_a != state:
                    continue
                exponent = (exponent_b + phase_a + 2 * (middle & sign_a).bit_count()) % 4
                value = coefficient_a * coefficient_b
                if exponent == 0:
                    real += value
                elif exponent == 1:
                    imag += value
                elif exponent == 2:
                    real -= value
                else:
                    imag -= value
    return real, imag


def periodization_check(span: int) -> dict:
    """Check Pauli-orbit orthogonality for all anchored words through span."""
    size = 2 * span + 1
    orbit_representatives = set()
    count = 0
    for length in range(1, span + 1):
        for letters in product("IXYZ", repeat=length):
            if letters[0] == "I" or letters[-1] == "I":
                continue
            word = "".join(letters) + "I" * (size - length)
            orbit = {word[shift:] + word[:shift] for shift in range(size)}
            assert len(orbit) == size
            representative = min(orbit)
            assert representative not in orbit_representatives
            orbit_representatives.add(representative)
            count += 1
    return {"span": span, "ring_size": size, "orthogonal_orbits": count}


def check_ring(size: int) -> dict:
    hamiltonian_terms = hamiltonian(size)
    current_terms = current(size)
    overlap_raw = trace_product(current_terms, hamiltonian_terms, size, 1)
    overlap = tuple(Fraction(part, SCALE * (1 << size)) for part in overlap_raw)
    predicted = -G * size * (size - 2) * Fraction(2) ** (2 - size)
    assert overlap == (0, predicted), (size, overlap, predicted)
    h2_t2_raw = trace_product(hamiltonian_terms, hamiltonian_terms, size, 2)
    h2_t2 = tuple(Fraction(part, SCALE**2 * (1 << size)) for part in h2_t2_raw)
    q_norm_squared = (size * CHI - h2_t2[0]) / 2
    assert 0 < q_norm_squared <= size * CHI
    normalized_witness = predicted**2 / (size * q_norm_squared)
    coarse_witness = G**2 * (size - 2) ** 2 * Fraction(2) ** (4 - 2 * size) / CHI
    assert normalized_witness >= coarse_witness > 0
    return {
        "ring_size": size,
        "tau_j_h_t_real": str(overlap[0]),
        "tau_j_h_t_imag": str(overlap[1]),
        "tau_h_squared_t_squared_real": str(h2_t2[0]),
        "tau_h_squared_t_squared_imag": str(h2_t2[1]),
        "tau_q_squared": str(q_norm_squared),
        "current_residual_floor_squared": str(normalized_witness),
        "coarse_floor_squared": str(coarse_witness),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--maximum-size", type=int, default=10)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("translation-current-obstruction.json"))
    args = parser.parse_args()
    result = {
        "convention": "T moves site x to x+1; all recorded quantities are exact fractions",
        "g": str(G), "h": str(H), "chi": str(CHI),
        "ring": [check_ring(size) for size in range(3, args.maximum_size + 1)],
        "periodization": [periodization_check(span) for span in range(1, 6)],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"ring_count": len(result["ring"]), "maximum_size": args.maximum_size,
                      "periodization_span": 5, "output": str(args.output)}))


if __name__ == "__main__":
    main()
