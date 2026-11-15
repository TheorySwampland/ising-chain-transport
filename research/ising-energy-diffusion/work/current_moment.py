"""Exact thermodynamic current moments for the fixed tilted-field Ising chain.

Run with uv run research/ising-energy-diffusion/work/current_moment.py --order 8.
Uses only the Python standard library. Translation sums of Pauli strings are
stored once, with the leftmost nonidentity at site zero. All commutators use
the integer Hamiltonian 2000 H; moments are converted back to physical units.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import time


SCALE = 2000
G = Fraction(7, 5)
H = Fraction(1809, 2000)
# P_a P_b = i**PHASE[a][b] P_(a xor b); I=0, X=1, Y=2, Z=3.
PHASE = ((0, 0, 0, 0), (0, 0, 1, 3), (0, 3, 0, 1), (0, 1, 3, 0))


def canonical(word: int) -> int:
    while word and not word & 3:
        word >>= 2
    return word


def commutator(operator: dict[int, int], *, longitudinal: int = 1809) -> dict[int, int]:
    """Return i[2000 H, operator], modulo translations, with exact integers."""
    result: defaultdict[int, int] = defaultdict(int)
    for word, coefficient in operator.items():
        length = (word.bit_length() + 1) // 2
        for site in range(length):
            local = (word >> (2 * site)) & 3
            for pauli, coupling in ((1, 2800), (3, longitudinal)):
                phase = PHASE[pauli][local]
                if phase & 1 and coupling:
                    target = canonical(word ^ (pauli << (2 * site)))
                    result[target] += (-2 if phase == 1 else 2) * coupling * coefficient
        for site in range(-1, length):
            shifted = word << 2 if site == -1 else word
            position = max(site, 0)
            left = (shifted >> (2 * position)) & 3
            right = (shifted >> (2 * (position + 1))) & 3
            phase = (PHASE[3][left] + PHASE[3][right]) % 4
            if phase & 1:
                target = canonical(shifted ^ (15 << (2 * position)))
                result[target] += (-2 if phase == 1 else 2) * SCALE * coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def inner(left: dict[int, int], right: dict[int, int]) -> int:
    return sum(value * right.get(word, 0) for word, value in left.items())


def lanczos_square(moment: list[Fraction]) -> list[Fraction]:
    """Monic orthogonal polynomials for the even current spectral measure."""
    def norm(polynomial: list[Fraction]) -> Fraction:
        return sum((a * b * moment[(i + j) // 2]
                    for i, a in enumerate(polynomial)
                    for j, b in enumerate(polynomial) if (i + j) % 2 == 0), Fraction())

    previous: list[Fraction] = []
    current = [Fraction(1)]
    old_norm = norm(current)
    beta: list[Fraction] = []
    for order in range(1, len(moment)):
        following = [Fraction()] + current
        if previous:
            for i, coefficient in enumerate(previous):
                following[i] -= beta[-1] * coefficient
        new_norm = norm(following)
        if new_norm <= 0:
            raise ValueError(f"Nonpositive Krylov norm at order {order}: {new_norm}")
        beta.append(new_norm / old_norm)
        previous, current, old_norm = current, following, new_norm
    return beta


def convergent(z: Fraction, mass: Fraction, beta: list[Fraction]) -> Fraction:
    denominator = z
    for coefficient in reversed(beta):
        denominator = z + coefficient / denominator
    return mass / denominator


def check_algebra() -> None:
    # H itself is conserved. At h=0 the total energy current is conserved.
    assert commutator({15: SCALE, 1: 2800, 3: 1809}) == {}
    current = {14: 1, 11: -1}  # YZ - ZY, with site zero in the low bits.
    assert commutator(current, longitudinal=0) == {}
    derivative = commutator(current)
    assert derivative == {13: 3618, 7: -3618}  # 2 h (XZ-ZX), scaled.
    assert inner(current, derivative) == 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order", type=int, default=8)
    parser.add_argument("--max-terms", type=int, default=500000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.order < 1:
        parser.error("--order must be positive")
    check_algebra()
    operator = {14: 1, 11: -1}
    moments: list[Fraction] = []
    record: list[dict] = []
    started = time.monotonic()
    for order in range(args.order + 1):
        moment = G * G * Fraction(inner(operator, operator), SCALE ** (2 * order))
        moments.append(moment)
        row = {"power": 2 * order, "moment_exact": str(moment), "moment": float(moment),
               "pauli_terms": len(operator), "max_support": max((w.bit_length() + 1) // 2 for w in operator),
               "elapsed_seconds": round(time.monotonic() - started, 3)}
        record.append(row)
        print(json.dumps(row), flush=True)
        if order < args.order:
            operator = commutator(operator)
            if len(operator) > args.max_terms:
                print(f"Term limit {args.max_terms} reached; saving available moments.", flush=True)
                break
    beta = lanczos_square(moments)
    chi = 1 + G * G + H * H
    bounds = []
    for z in map(Fraction, ("0.01", "0.03", "0.1", "0.3", "1", "3", "10")):
        approximants = [convergent(z, moments[0], beta[:n]) / chi for n in range(len(beta) + 1)]
        lower = max(approximants[1::2])
        upper = min(approximants[0::2])
        assert lower <= upper
        bounds.append({"z": str(z), "lower_exact": str(lower), "upper_exact": str(upper),
                       "lower": float(lower), "upper": float(upper)})
    output = {"g": str(G), "h": str(H), "chi": str(chi), "moment": record,
              "lanczos_beta_exact": [str(b) for b in beta],
              "lanczos_b": [float(b) ** 0.5 for b in beta],
              "abel_current_integral_over_chi_bound": bounds,
              "meaning": "Exact thermodynamic moments and positive-z continued-fraction bounds; not a diffusion proof."}
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"lanczos_b": output["lanczos_b"], "bound": [{k: row[k] for k in ("z", "lower", "upper")} for row in bounds]}), flush=True)


if __name__ == "__main__":
    main()
