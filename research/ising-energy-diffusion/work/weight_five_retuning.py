"""One affine test of retuning a weight-four dual to the weight-five cutoff.

Keep every weight-at-most-three coefficient of the saved dual fixed, and
retune weights four, five and six within span six. This is not a cutoff sweep.
Construction uses exact FLINT rationals; verification uses the Pauli routine.

Run: uv run --no-project --with python-flint python -B
research/ising-energy-diffusion/work/weight_five_retuning.py
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import itertools
import json
from pathlib import Path
import time

from flint import fmpq, fmpq_mat

from check_relative_contact import (
    G, H, add, derivative, from_labels, label, norm_squared, record, scale, word,
)


def weight(key: int) -> int:
    return sum(letter != "I" for letter in label(key))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("weight-five-retuning.json"))
    args = parser.parse_args()
    old = json.loads(Path(__file__).with_name("weight-four-dual-check.json").read_text())
    fixed = from_labels({key: Fraction(value) for key, value in old["witness"].items()
                         if sum(letter != "I" for letter in key) <= 3})
    fixed_force = {key: value for key, value in derivative(fixed).items()
                   if weight(key) <= 5}
    basis = []
    for span in range(2, 7):
        for letters in itertools.product("IXYZ", repeat=span):
            if letters[0] == "I" or letters[-1] == "I" or letters.count("Y") % 2 != 1:
                continue
            text = "".join(letters)
            if text >= text[::-1] or not 4 <= sum(letter != "I" for letter in text) <= 6:
                continue
            basis.append({word(text): Fraction(1), word(text[::-1]): Fraction(-1)})
    columns = [{key: value for key, value in derivative(vector).items() if weight(key) <= 5}
               for vector in basis]
    keys = sorted(set(fixed_force) | {key for column in columns for key in column},
                  key=lambda key: (-len(label(key)), label(key)))
    index = {key: row for row, key in enumerate(keys)}
    matrix = fmpq_mat(len(keys), len(basis) + 1)
    for column, values in enumerate(columns):
        for key, value in values.items():
            matrix[index[key], column] = fmpq(value.numerator, value.denominator)
    for key, value in fixed_force.items():
        matrix[index[key], len(basis)] = -fmpq(value.numerator, value.denominator)
    started = time.monotonic()
    print(json.dumps({"unknowns": len(basis), "equations": len(keys),
                      "fixed_coefficients": len(fixed)}), flush=True)
    reduced, augmented_rank = matrix.rref()
    pivot_rows = []
    for row in range(augmented_rank):
        pivot = next(column for column in range(len(basis) + 1) if reduced[row, column])
        pivot_rows.append((row, pivot))
    consistent = all(pivot < len(basis) for _, pivot in pivot_rows)
    output = {
        "g": str(G), "h": str(H),
        "hypothesis": "Freeze the saved dual at weights at most three; retune weights four through six within span six to cancel every output of weight at most five.",
        "unknowns": len(basis), "equations": len(keys),
        "fixed_coefficients": record(fixed),
        "augmented_rank": augmented_rank,
        "coefficient_rank": augmented_rank if consistent else augmented_rank - 1,
        "consistent": consistent,
        "elapsed_seconds": time.monotonic() - started,
    }
    if consistent:
        witness = dict(fixed)
        for row, pivot in pivot_rows:
            value = Fraction(str(reduced[row, len(basis)]))
            if value:
                witness = add(witness, scale(basis[pivot], value))
        force = derivative(witness)
        assert all(weight(key) >= 6 for key in force)
        overlap = witness.get(word("YZ"), 0) - witness.get(word("ZY"), 0)
        assert overlap == 2
        checks = {
            "low_weight_commutator_zero": all(weight(key) >= 6 for key in force),
            "current_overlap_two": overlap == 2,
            "weights_at_most_three_unchanged":
                {key: value for key, value in witness.items() if weight(key) <= 3} == fixed,
            "odd_Y_parity": all(label(key).count("Y") % 2 for key in witness),
            "odd_reflection": all(witness.get(word(label(key)[::-1]), 0) == -value
                                  for key, value in witness.items()),
        }
        assert all(checks.values())
        nw = norm_squared(witness)
        output.update({
            "witness": record(witness), "commutator": record(force),
            "check": checks,
            "witness_terms": len(witness), "commutator_terms": len(force),
            "witness_max_span": max(len(label(key)) for key in witness),
            "commutator_max_span": max(len(label(key)) for key in force),
            "witness_weight_count": {str(n): sum(weight(key) == n for key in witness)
                                     for n in sorted({weight(key) for key in witness})},
            "commutator_weight_count": {str(n): sum(weight(key) == n for key in force)
                                        for n in sorted({weight(key) for key in force})},
            "current_overlap_exact": str(overlap),
            "witness_norm_squared_exact": str(nw),
            "witness_norm_squared": float(nw),
            "unit_current_residual_squared_floor_exact": str(Fraction(4) / nw),
            "unit_current_residual_squared_floor": float(Fraction(4) / nw),
            "physical_current_residual_squared_floor_exact": str(4 * G * G / nw),
            "physical_current_residual_squared_floor": float(4 * G * G / nw),
            "norm_squared_less_than_96000": nw < 96000,
        })
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: output[key] for key in (
        "consistent", "augmented_rank", "coefficient_rank", "elapsed_seconds",
        "witness_terms", "commutator_terms", "witness_norm_squared",
        "unit_current_residual_squared_floor", "norm_squared_less_than_96000",
    ) if key in output}, indent=2), flush=True)


if __name__ == "__main__":
    main()
