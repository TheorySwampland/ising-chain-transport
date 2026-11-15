"""Exact current-orbit coupling to the centered even pair source.

Run with uv run --no-project python -B <this-file>.
Uses rational Pauli algebra at infinite volume, with no support truncation.
"""

from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

from current_moment import G, H, PHASE, SCALE, canonical, commutator, inner


def add(*terms):
    result = defaultdict(Fraction)
    for factor, operator in terms:
        for word, coefficient in operator.items():
            result[word] += factor * coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def separated_product(left, right, separation):
    return {a | (b << (2 * separation)): ca * cb
            for a, ca in left.items() for b, cb in right.items()}


def delta(operator):
    return {word: coefficient / SCALE for word, coefficient in commutator(operator).items()}


def center_vertex(operator):
    """Apply W=i(B†−B+C−C†)/2 from its endpoint actions."""
    result = defaultdict(Fraction)
    for word, coefficient in operator.items():
        length = (word.bit_length() + 1) // 2
        first = word & 3
        if first in (1, 2):
            changed = word ^ first ^ (2 if first == 1 else 1)
            result[3 | (changed << 2)] += coefficient * (1 if first == 1 else -1)
        if length >= 2 and first == 3 and (word >> 2) & 3 in (1, 2):
            second = (word >> 2) & 3
            shortened = word >> 2
            target = shortened ^ second ^ (1 if second == 2 else 2)
            result[target] += coefficient * (1 if second == 2 else -1)
        shift = 2 * (length - 1)
        last = (word >> shift) & 3
        if last in (1, 2):
            changed = word ^ (last << shift) ^ ((2 if last == 1 else 1) << shift)
            result[changed | (3 << (shift + 2))] += coefficient * (-1 if last == 1 else 1)
        if length >= 2 and last == 3:
            previous = (word >> (shift - 2)) & 3
            if previous in (1, 2):
                shortened = word ^ (3 << shift)
                target = shortened ^ (previous << (shift - 2)) ^ ((1 if previous == 2 else 2) << (shift - 2))
                result[target] += coefficient * (-1 if previous == 2 else 1)
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def sym_current_energy(current, density, radius):
    """Density of {J,H}/2, sufficient to overlap words of the given radius."""
    result = defaultdict(Fraction)
    for separation in range(-radius - 2, radius + 3):
        origin = min(0, separation)
        for a, ca in current.items():
            for b, cb in density.items():
                left = a << (-2 * origin)
                right = b << (2 * (separation - origin))
                target = canonical(left ^ right)
                phase = 0
                while left or right:
                    phase += PHASE[left & 3][right & 3]
                    left >>= 2
                    right >>= 2
                phase %= 4
                if phase % 2 == 0:
                    result[target] += ca * cb * (1 if phase == 0 else -1)
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def main():
    q = {15: Fraction(1), 1: G, 3: H}
    bond = {15: Fraction(1)}
    b = {11: -2 * G}
    j = {14: G, 11: -G}
    r = 4
    pair = separated_product(q, q, r)
    w_pair = center_vertex(pair)
    w_formula = add((1, separated_product({11: G}, q, r + 1)),
                    (-1, separated_product(q, {14: G}, r)))
    assert w_pair == w_formula
    current_energy = add((1, separated_product(b, q, r + 1)),
                         (1, separated_product(q, b, r)))
    primitive = separated_product(q, bond, r)
    gradient = add((1, separated_product(b, bond, r + 1)),
                   (-1, separated_product(b, bond, r)))
    assert w_pair == add((Fraction(-1, 2), current_energy),
                         (Fraction(-1, 2), delta(primitive)),
                         (Fraction(1, 2), gradient))
    chi = 1 + G * G + H * H
    assert inner(w_pair, w_pair) == 2 * G * G * chi
    operator = j
    record = []
    for order in range(17):
        row = {
            "order": order,
            "pauli_terms": len(operator),
            "W_pair_current_overlap": str(inner(w_pair, operator)),
            "current_energy_sum_overlap": str(inner(current_energy, operator)),
        }
        if order <= 4:
            radius = max((word.bit_length() + 1) // 2 for word in operator)
            row["thermal_current_overlap"] = str(inner(operator, sym_current_energy(j, q, radius)))
        record.append(row)
        if order < 16:
            operator = delta(operator)
    assert all(Fraction(row["W_pair_current_overlap"]) == 0 for row in record[:14])
    assert Fraction(record[14]["W_pair_current_overlap"]) != 0
    assert Fraction(record[14]["current_energy_sum_overlap"]) != 0
    assert Fraction(record[4]["thermal_current_overlap"]) == -32 * G**4 * H**2
    result = {
        "status": "PASS",
        "g": str(G), "h": str(H), "chi": str(chi), "separation": r,
        "normalization": "Pair q0 q4 and current-energy sum are unnormalized; divide their overlaps by chi for the packet maps in even-pair-source.md.",
        "checked": ["direct endpoint W action", "current-energy/derivative/gradient decomposition",
                    "W-pair norm", "actual current-orbit first nonzero coupling at order 14",
                    "thermal fourth derivative -32 g^4 h^2"],
        "record": record,
        "meaning": "Exact nonvanishing and algebra checks, not a decay estimate or resummation bound.",
    }
    output = Path(__file__).with_name("even-pair-source.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "first_nonzero": record[14],
                      "thermal_fourth_derivative": record[4]["thermal_current_overlap"]}, indent=2))


if __name__ == "__main__":
    main()
