"""One exact local-motif check for the coupled X/Y-interior string obstruction.

This is not a support search. A fixed length-six output is tested against every
allowed string at the only three possible input lengths, five through seven.
All coefficients use the actual rational Ising couplings. The analytic note
supplies the arbitrary-length and Hilbert-domain argument.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from current_moment import G, H, SCALE, commutator


LETTER = {"I": 0, "X": 1, "Y": 2, "Z": 3}


def encode(word):
    return sum(LETTER[letter] << (2 * site) for site, letter in enumerate(word))


def allowed(length):
    for left, right in product("XYZ", repeat=2):
        for bulk in product("XY", repeat=length - 2):
            yield left + "".join(bulk) + right


def calculate():
    length = 6
    sources = list(allowed(length))
    marker = {}
    for word in sources:
        if "Y" in word[1:-1]:
            site = word.index("Y", 1, length - 1)
            target = word[:site] + "Z" + word[site + 1:]
            assert target not in marker
            marker[target] = word
    all_x = [word for word in sources if "Y" not in word[1:-1]]
    deep_marker = {word[:2] + "Y" + word[3:]: word for word in all_x}
    marker_id = {encode(word): word for word in marker}
    deep_id = {encode(word): word for word in deep_marker}
    marker_preimage = {word: [] for word in marker}
    deep_preimage = {word: [] for word in deep_marker}
    count = 0
    for input_length in (length - 1, length, length + 1):
        for word in allowed(input_length):
            count += 1
            image = commutator({encode(word): 1})
            for target, coefficient in image.items():
                if target in marker_id:
                    marker_preimage[marker_id[target]].append((word, Fraction(coefficient, SCALE)))
                if target in deep_id and "Y" not in word[1:-1]:
                    deep_preimage[deep_id[target]].append((word, Fraction(coefficient, SCALE)))
    for target, word in marker.items():
        assert marker_preimage[target] == [(word, -2 * G)]
    for target, word in deep_marker.items():
        assert deep_preimage[target] == [(word, -2 * H)]
    return {
        "g_exact": str(G), "h_exact": str(H), "output_span": length,
        "input_spans": [length - 1, length, length + 1],
        "allowed_input_count": count,
        "interior_y_unique_marker_count": len(marker),
        "deep_y_unique_marker_after_elimination_count": len(deep_marker),
        "interior_y_marker_coefficient_exact": str(-2 * G),
        "deep_y_marker_coefficient_exact": str(-2 * H),
        "example": {
            "interior_y": {"input": "ZXXYXZ", "marker": "ZXXZXZ", "coefficient_exact": str(-2 * G)},
            "all_x_after_elimination": {"input": "ZXXXXY", "marker": "ZXYXXY", "coefficient_exact": str(-2 * H)},
        },
        "scope": "One exact local-motif check only. The accompanying proof applies to every length and to eventual X/Y-interior tails in the generator domain. It does not exclude bulk Z/I propagation or arbitrary finite-bond MPS inverses.",
    }


def main():
    data = calculate()
    destination = Path(__file__).with_name("coupled-string-closure.json")
    destination.write_text(json.dumps(data, indent=2) + "\n")
    assert json.loads(destination.read_text()) == data
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
