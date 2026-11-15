"""Exact Pauli checks for the thermal energy-insertion obstruction.

Run with uv run --no-project python -B <this-file>.
Checks the actual separated current-energy channel and finite periodic rings.
Only the Python standard library is used.
"""

from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

from current_moment import G, H, PHASE, inner
from check_even_pair_source import add, separated_product, sym_current_energy


def pauli_product(left, right):
    target = left ^ right
    phase = 0
    while left or right:
        phase += PHASE[left & 3][right & 3]
        left >>= 2
        right >>= 2
    return target, phase % 4


def jordan(left, right):
    result = defaultdict(int)
    for a, ca in left.items():
        for b, cb in right.items():
            target, phase = pauli_product(a, b)
            if phase % 2 == 0:
                result[target] += ca * cb * (1 if phase == 0 else -1)
    return {word: value for word, value in result.items() if value}


def word(site_map):
    return sum(pauli << (2 * site) for site, pauli in site_map.items())


def main():
    chi = 1 + G * G + H * H
    q = {15: Fraction(1), 1: G, 3: H}
    j = {14: G, 11: -G}
    b = {11: -2 * G}
    channel = {}
    channel_record = []
    for separation in range(4, 9):
        c = add((1 / chi, separated_product(b, q, separation + 1)),
                (1 / chi, separated_product(q, b, separation)))
        channel[separation] = c
        norm = inner(c, c)
        phi = inner(c, sym_current_energy(j, q, separation + 3))
        assert norm == 8 * G * G / chi
        assert phi == 4 * G * G
        channel_record.append({"separation": separation, "norm_squared": str(norm),
                               "thermal_insertion": str(phi)})
    assert all(inner(channel[r], channel[s]) == 0
               for r in channel for s in channel if r != s)

    ring_record = []
    for size in range(6, 15):
        current = defaultdict(int)
        bond = defaultdict(int)
        transverse = defaultdict(int)
        longitudinal = defaultdict(int)
        for site in range(size):
            neighbor = (site + 1) % size
            current[word({site: 2, neighbor: 3})] += 1
            current[word({site: 3, neighbor: 2})] -= 1
            bond[word({site: 3, neighbor: 3})] += 1
            transverse[word({site: 1})] += 1
            longitudinal[word({site: 3})] += 1
        sectors = [jordan(current, part) for part in (bond, transverse, longitudinal)]
        norms = [inner(part, part) for part in sectors]
        expected = [2 * size * (size - 2), 2 * size * (size - 2), 2 * size * (size - 3)]
        assert norms == expected
        assert all(inner(sectors[r], sectors[s]) == 0
                   for r in range(3) for s in range(3) if r != s)
        norm = G * G * norms[0] + G**4 * norms[1] + G * G * H * H * norms[2]
        formula = 2 * G * G * chi * size**2 - (4 * G * G * (1 + G * G) + 6 * G * G * H * H) * size
        assert norm == formula
        ring_record.append({"size": size, "sector_norm_squared": norms,
                            "physical_insertion_norm_squared": str(norm)})
    result = {
        "status": "PASS", "g": str(G), "h": str(H), "chi": str(chi),
        "channel": channel_record, "ring": ring_record,
        "meaning": "Exact algebra checks for thermal-insertion-obstruction.md; no long-time or low-frequency transport claim.",
    }
    output = Path(__file__).with_name("thermal-insertion-check.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "channel_norm_squared": channel_record[0]["norm_squared"],
                      "channel_thermal_insertion": channel_record[0]["thermal_insertion"],
                      "ring_sizes": [row["size"] for row in ring_record]}, indent=2))


if __name__ == "__main__":
    main()
