"""Exact cycle-trace checks and optimization of the complete H*sin(mP) family."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd
import json
from pathlib import Path

from current_moment import G, H, PHASE


CHI = 1 + G * G + H * H
LAMBDA = 1 + abs(G) + abs(H)
H_TERMS = (((3, 3), Fraction(1)), ((1,), G), ((3,), H))
J_TERMS = (((2, 3), Fraction(1)), ((3, 2), Fraction(-1)))


def twisted_trace(size, shift, factors):
    """Trace(P T**shift)/2**N, T moves site x to x+1; exact real/imag pair."""
    letters = {}
    phase = 0
    for word, position in factors:
        for offset, pauli in enumerate(word):
            site = (position + offset) % size
            old = letters.get(site, 0)
            phase += PHASE[old][pauli]
            new = old ^ pauli
            if new:
                letters[site] = new
            else:
                letters.pop(site, None)
    divisor = gcd(size, shift)
    length = size // divisor
    inverse = pow(shift // divisor, -1, length) if length > 1 else 0
    cycles = {}
    for site, pauli in letters.items():
        residue = site % divisor
        # The trace contracts Pauli matrices in the reverse permutation order.
        order = (-((site - residue) // divisor) * inverse) % length
        cycles.setdefault(residue, []).append((order, pauli))
    for entries in cycles.values():
        product = 0
        for _, pauli in sorted(entries):
            phase += PHASE[product][pauli]
            product ^= pauli
        if product:
            return Fraction(), Fraction()
    mass = Fraction(1, 1 << (size - divisor))
    phase %= 4
    return (mass if phase == 0 else -mass if phase == 2 else Fraction(),
            mass if phase == 1 else -mass if phase == 3 else Fraction())


def moments(size):
    source, gram = [], []
    for shift in range(size):
        ar = ai = br = bi = Fraction()
        for word, value in J_TERMS:
            for other, coupling in H_TERMS:
                for position in range(size):
                    real, imaginary = twisted_trace(size, shift, ((word, 0), (other, position)))
                    ar += size * value * coupling * real
                    ai += size * value * coupling * imaginary
        for word, value in H_TERMS:
            for other, coupling in H_TERMS:
                for position in range(size):
                    real, imaginary = twisted_trace(size, shift, ((word, 0), (other, position)))
                    br += size * value * coupling * real
                    bi += size * value * coupling * imaginary
        assert ar == 0 and bi == 0
        expected = (-G * size * (size - 2 * pow(shift, -1, size))
                    * Fraction(4, 1 << size)) if gcd(size, shift) == 1 else Fraction()
        assert ai == expected, (size, shift, ai, expected)
        divisor = gcd(size, shift)
        expected_gram = (size * size * Fraction(1, 1 << (size - divisor))
                         * (CHI / divisor + (Fraction(1, 2) if divisor == 2 else 0)))
        assert br == expected_gram, (size, shift, br, expected_gram)
        source.append(ai)
        gram.append(br)
    assert gram[0] == size * CHI
    return source, gram


def solve(matrix, target):
    rows = [list(row) + [value] for row, value in zip(matrix, target)]
    count = len(target)
    for column in range(count):
        pivot = next(row for row in range(column, count) if rows[row][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [value / scale for value in rows[column]]
        for row in range(count):
            if row != column and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [value - scale * other for value, other in zip(rows[row], rows[column])]
    return [row[-1] for row in rows]


def arithmetic_sum(size):
    units = [r for r in range(1, size) if gcd(r, size) == 1]
    exact = sum((size - 2 * r) ** 2 for r in units)
    remaining, prime, product = size, 2, 1
    while prime * prime <= remaining:
        if remaining % prime == 0:
            product *= 1 - prime
            while remaining % prime == 0:
                remaining //= prime
        prime += 1
    if remaining > 1:
        product *= 1 - remaining
    formula = Fraction(size * size * len(units) + 2 * size * product, 3)
    assert exact == formula
    return exact


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, nargs="+", default=[5, 8, 11, 16])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {"g": str(G), "h": str(H), "chi": str(CHI), "row": []}
    for size in args.size:
        if size < 3:
            parser.error("every size must be at least three")
        source, trace = moments(size)
        labels = list(range(1, (size + 1) // 2))
        matrix = [[(trace[(m - n) % size] - trace[(m + n) % size]) / 2
                   for n in labels] for m in labels]
        target = [source[m] for m in labels]
        coefficient = solve(matrix, target)
        optimized = sum((a * b for a, b in zip(target, coefficient)), Fraction()) / size
        single = target[0] ** 2 / (size * matrix[0][0])
        s_n = arithmetic_sum(size)
        numerator = 16 * G * G * s_n * Fraction(1, 1 << (2 * size))
        epsilon = sum(trace[1:], Fraction()) / size
        row = {
            "size": size, "sine_dimension": len(labels), "S_N": s_n,
            "optimized_susceptibility_floor_exact": str(optimized),
            "optimized_susceptibility_floor": float(optimized),
            "normalized_fraction_exact": str(optimized / 2),
            "single_sine_floor_exact": str(single),
            "improvement_factor": float(optimized / single),
            "asymptotic_floor": float(numerator / CHI),
            "denominator_error_bound_exact": str(epsilon),
            "cycle_overlap_formula_check": True,
            "cycle_gram_formula_check": True,
        }
        if epsilon < CHI:
            lower, upper = numerator / (CHI + epsilon), numerator / (CHI - epsilon)
            assert lower <= optimized <= upper
            row["analytic_enclosure_exact"] = [str(lower), str(upper)]
        if all(size % divisor for divisor in range(2, int(size**0.5) + 1)):
            prime_formula = numerator / (CHI * (1 - size * Fraction(2, 1 << size)))
            assert optimized == prime_formula
            row["prime_closed_formula_check"] = True
        result["row"].append(row)
        print(json.dumps({key: row[key] for key in ("size", "optimized_susceptibility_floor", "improvement_factor", "asymptotic_floor")}), flush=True)
    result["scope"] = "Exact finite checks of the full H*sin(mP) family; uniform asymptotic and fixed-degree polynomial proof are in translation-charge-family.md."
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
