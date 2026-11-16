# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact boundary matrix for independent first/last-letter swap endcaps.

One fixed padded-word motif, not a support or parameter search. Coefficients
b(a u b)=r**len(u) tr(K_ab product(u)); each K_ab is arbitrary.
The note also applies the two determinant polynomials as shift annihilators
to unrestricted span envelopes, without an additional matrix calculation.
"""
from __future__ import annotations

from itertools import product
import json
from pathlib import Path
import sympy as sp
from current_moment import PHASE, SCALE, commutator

LETTERS = 'IXYZ'
R = sp.Symbol('r')
KEYS = list(product(range(1, 4), range(1, 4), range(4)))
INDEX = {key: index for index, key in enumerate(KEYS)}


def encode(word):
    return sum(letter << (2 * site) for site, letter in enumerate(word))


def decode(word):
    result = []
    while word:
        result.append(word & 3)
        word >>= 2
    return result


def coefficient(word):
    letters = decode(word)
    pauli = phase = 0
    for letter in letters[1:-1]:
        phase = (phase + PHASE[pauli][letter]) % 4
        pauli ^= letter
    return INDEX[(letters[0], letters[-1], pauli)], sp.I ** phase, len(letters)


def build():
    rows, words, seen = [], [], set()
    for a, c, q, d, b in product(range(1,4), range(4), range(4), range(4), range(1,4)):
        word = (a,c,q,0,d,b)
        image = commutator({encode(word): 1})
        row = [sp.S.Zero] * len(KEYS)
        for target, value in image.items():
            index, phase, length = coefficient(target)
            row[index] += value * phase * R ** (length - len(word) + 1)
        row = tuple(map(sp.expand, row))
        if row not in seen and any(row):
            seen.add(row)
            rows.append(row)
            words.append(''.join(LETTERS[v] for v in word))
    return sp.Matrix(rows), words


def main():
    matrix, words = build()
    print('matrix', matrix.shape, flush=True)
    # One fixed admissible value selects an exact square minor. The retained
    # symbolic determinant then states precisely where this witness applies.
    at_quarter = matrix.subs(R, sp.Rational(1,4))
    pivots = at_quarter.T.to_DM().rref()[1]
    print('rank at r=1/4', len(pivots), flush=True)
    minor = matrix[list(pivots), :]
    determinant = sp.factor(sp.Poly(minor.det(method='domain-ge'), R).monic().as_expr())
    print('determinant (monic)', determinant, flush=True)
    reversed_indices = list(range(matrix.rows - 1, -1, -1))
    reverse_pivots = at_quarter[reversed_indices, :].T.to_DM().rref()[1]
    alternate_rows = [reversed_indices[i] for i in reverse_pivots]
    alternate = matrix[alternate_rows, :]
    alternate_determinant = sp.factor(sp.Poly(alternate.det(method='domain-ge'), R).monic().as_expr())
    common = sp.factor(sp.gcd(determinant, alternate_determinant))
    print('alternate determinant (monic)', alternate_determinant, flush=True)
    print('common factor', common, flush=True)
    data = {
        'matrix_shape': list(matrix.shape), 'boundary_coordinate_count': len(KEYS),
        'keys': [[LETTERS[a], LETTERS[b], LETTERS[p]] for a,b,p in KEYS],
        'motif': 'a c q I d b; a,b nonidentity; c,q,d arbitrary Pauli',
        'selected_rows': list(pivots), 'selected_words': [words[i] for i in pivots],
        'determinant_monic': str(determinant),
        'alternate_rows': alternate_rows, 'alternate_words': [words[i] for i in alternate_rows],
        'alternate_determinant_monic': str(alternate_determinant),
        'determinant_gcd_monic': str(common),
        'matrix': [[str(value) for value in row] for row in minor.tolist()],
        'alternate_matrix': [[str(value) for value in row] for row in alternate.tolist()],
        'scope': 'Complete one-letter endpoint closure, with a fixed-width analytic extension in the note. No arbitrary-width kernel exclusion is inferred.',
    }
    path = Path(__file__).with_name('permutation-endpoint-closure.json')
    path.write_text(json.dumps(data, indent=2)+'\n')
    assert json.loads(path.read_text()) == data
    assert common == R**15*(R-1)**2
    print(path, flush=True)

if __name__ == '__main__':
    main()
