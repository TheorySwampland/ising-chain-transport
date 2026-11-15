"""Exact finite-field exclusion of additional finite-range conserved densities.

Run with `uv run --no-project local_charge.py --max-range 5`.
Pauli words have their identity endpoints removed, so a word labels a sum of
all translates on the infinite chain. Identity densities are omitted.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import product
import json
from pathlib import Path
import time


# 0 = I, 1 = X, 2 = Y, 3 = Z. Nontrivial products are phase * Pauli.
MULTIPLY = {
    (1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
    (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2),
}


def words(max_range):
    for length in range(1, max_range + 1):
        if length == 1:
            yield from ((a,) for a in (1, 2, 3))
        else:
            for left, middle, right in product(
                (1, 2, 3), product(range(4), repeat=length - 2), (1, 2, 3)
            ):
                yield (left,) + middle + (right,)


def trim(word):
    start, end = 0, len(word)
    while start < end and word[start] == 0:
        start += 1
    while end > start and word[end - 1] == 0:
        end -= 1
    return tuple(word[start:end])


def commutator_term(word, term):
    """Return [term,word]/(2i), as (real sign, translated word), or None."""
    start = min(0, min(term))
    end = max(len(word), max(term) + 1)
    result = [0] * (end - start)
    phase = 1 + 0j
    n_anticommute = 0
    for position in range(start, end):
        a = term.get(position, 0)
        b = word[position] if 0 <= position < len(word) else 0
        if not a:
            c = b
        elif not b:
            c = a
        elif a == b:
            c = 0
        else:
            sign, c = MULTIPLY[a, b]
            phase *= sign * 1j
            n_anticommute += 1
        result[position - start] = c
    if n_anticommute % 2 == 0:
        return None
    return int(phase.imag), trim(result)


def commutator(word, coupling=(2000, 2800, 1809)):
    """Return [2000 H,sum_x shift_x(word)]/(2i) in translation quotient."""
    bond, transverse, longitudinal = coupling
    answer = defaultdict(int)
    local_terms = []
    for position in range(-1, len(word)):
        local_terms.append((bond, {position: 3, position + 1: 3}))
    for position in range(len(word)):
        local_terms.append((transverse, {position: 1}))
        local_terms.append((longitudinal, {position: 3}))
    for coefficient, term in local_terms:
        entry = commutator_term(word, term)
        if entry is not None:
            sign, result = entry
            answer[result] += sign * coefficient
    return {key: value for key, value in answer.items() if value}


def modular_rank(columns, row_index, prime):
    echelon = {}
    max_entries = 0
    for column in columns:
        vector = {row_index[word]: value % prime for word, value in column.items()}
        vector = {key: value for key, value in vector.items() if value}
        while vector:
            pivot = min(vector)
            if pivot not in echelon:
                inverse = pow(vector[pivot], -1, prime)
                echelon[pivot] = {
                    key: (value * inverse) % prime for key, value in vector.items()
                }
                max_entries = max(max_entries, len(vector))
                break
            scale = vector[pivot]
            for row, value in echelon[pivot].items():
                value = (vector.get(row, 0) - scale * value) % prime
                if value:
                    vector[row] = value
                else:
                    vector.pop(row, None)
    return len(echelon), max_entries


def combine(operator, coupling=(2000, 2800, 1809)):
    result = defaultdict(int)
    for word, coefficient in operator.items():
        for out, value in commutator(word, coupling).items():
            result[out] += coefficient * value
    return {word: value for word, value in result.items() if value}


def label(word):
    return "".join("IXYZ"[a] for a in word)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-range", type=int, default=5)
    parser.add_argument("--prime", type=int, default=1000003)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    hamiltonian = {(3, 3): 2000, (1,): 2800, (3,): 1809}
    assert combine(hamiltonian) == {}
    # For dot(e_x) = j_x - j_{x+1}, total current/g = sum_x (YZ - ZY).
    current = {(2, 3): 1, (3, 2): -1}
    force = combine(current)
    result = {
        "prime": args.prime,
        "scaled_hamiltonian": {label(k): v for k, v in hamiltonian.items()},
        "current_over_g": {label(k): v for k, v in current.items()},
        "commutator_scaled_h_current_over_2ig": {
            label(k): v for k, v in force.items()
        },
        "range": [],
    }
    for max_range in range(1, args.max_range + 1):
        start = time.monotonic()
        basis = list(words(max_range))
        row_index = {word: index for index, word in enumerate(words(max_range + 1))}
        columns = [commutator(word) for word in basis]
        rank, max_entries = modular_rank(columns, row_index, args.prime)
        item = {
            "maximum_support": max_range,
            "domain_dimension": len(basis),
            "codomain_dimension": len(row_index),
            "rank_mod_prime": rank,
            "nullity_mod_prime": len(basis) - rank,
            "max_pivot_entries": max_entries,
            "elapsed_seconds": round(time.monotonic() - start, 6),
        }
        result["range"].append(item)
        print(json.dumps(item), flush=True)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
