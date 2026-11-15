"""Construct and verify one finite dual against all weight-at-most-four trials.

This is one exact span-five linear problem, not a support or parameter grid.
The certificate is the resulting local vector and its complete commutator.
Run with uv run --no-project python -B
research/ising-energy-diffusion/work/check_weight_four_dual.py.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import itertools
import json
from pathlib import Path

from check_relative_contact import (
    G, H, add, derivative, label, norm_squared, record, scale, word,
)


def weight(value: int) -> int:
    return sum(letter != "I" for letter in label(value))


def basis() -> list[dict[int, Fraction]]:
    result = []
    for span in range(2, 6):
        for letters in itertools.product("IXYZ", repeat=span):
            if letters[0] == "I" or letters[-1] == "I":
                continue
            if letters.count("Y") % 2 != 1:
                continue
            text = "".join(letters)
            if text >= text[::-1]:
                continue
            result.append({word(text): Fraction(1), word(text[::-1]): Fraction(-1)})
    return result


def solve() -> tuple[dict[int, Fraction], dict[str, int]]:
    vectors = basis()
    columns = [{key: value for key, value in derivative(vector).items()
                if weight(key) <= 4} for vector in vectors]
    keys = sorted({key for column in columns for key in column},
                  key=lambda key: (-len(label(key)), label(key)))
    current_column = next(index for index, vector in enumerate(vectors)
                          if word("YZ") in vector)
    matrix = [[column.get(key, Fraction()) for column in columns] + [Fraction()]
              for key in keys]
    normalization = [Fraction()] * (len(vectors) + 1)
    normalization[current_column] = Fraction(1)
    normalization[-1] = Fraction(1)
    matrix.append(normalization)
    pivots = []
    row = 0
    for column in range(len(vectors)):
        selected = next((index for index in range(row, len(matrix))
                         if matrix[index][column]), None)
        if selected is None:
            continue
        matrix[row], matrix[selected] = matrix[selected], matrix[row]
        pivot = matrix[row][column]
        matrix[row] = [value / pivot for value in matrix[row]]
        for index in range(len(matrix)):
            if index == row or not matrix[index][column]:
                continue
            coefficient = matrix[index][column]
            matrix[index] = [left - coefficient * right
                             for left, right in zip(matrix[index], matrix[row])]
        pivots.append(column)
        row += 1
    assert all(any(values[:-1]) or not values[-1] for values in matrix)
    witness = {}
    for index, column in enumerate(pivots):
        witness = add(witness, scale(vectors[column], matrix[index][-1]))
    return witness, {
        "maximum_span": 5,
        "reflection_odd_Y_odd_coordinates": len(vectors),
        "low_weight_output_rows": len(keys),
        "normalization_rows": 1,
        "pivots_with_normalization": len(pivots),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("weight-four-dual-check.json"),
    )
    args = parser.parse_args()
    witness, construction = solve()
    force = derivative(witness)
    low_witness = {key: value for key, value in witness.items() if weight(key) <= 4}
    high_witness = {key: value for key, value in witness.items() if weight(key) == 5}
    low_force = derivative(low_witness)
    interface_force = {key: value for key, value in low_force.items() if weight(key) == 5}
    overlap = witness.get(word("YZ"), 0) - witness.get(word("ZY"), 0)
    checks = {
        "all_coefficients_real_rational": all(isinstance(value, Fraction)
                                               for value in witness.values()),
        "odd_Y_parity": all(label(key).count("Y") % 2 for key in witness),
        "odd_reflection": all(witness.get(word(label(key)[::-1]), 0) == -value
                              for key, value in witness.items()),
        "current_overlap_two": overlap == 2,
        "low_weight_commutator_zero": all(weight(key) >= 5 for key in force),
    }
    assert all(checks.values()), checks
    witness_norm = norm_squared(witness)
    force_norm = norm_squared(force)
    residual_floor = overlap * overlap / witness_norm
    high_norm_floor = overlap * overlap / force_norm
    by_weight = []
    for n in sorted({weight(key) for key in force}):
        part = {key: value for key, value in force.items() if weight(key) == n}
        by_weight.append({"weight": n, "terms": len(part),
                          "norm_squared_exact": str(norm_squared(part))})
    output = {
        "g": str(G), "h": str(H), "construction": construction, "check": checks,
        "witness": record(witness), "commutator": record(force),
        "low_witness": record(low_witness), "weight_five_witness": record(high_witness),
        "interface_force_of_low_witness": record(interface_force),
        "interface_force_of_low_witness_is_zero": not interface_force,
        "interface_force_of_low_witness_norm_squared_exact": str(norm_squared(interface_force)),
        "witness_terms": len(witness), "commutator_terms": len(force),
        "witness_max_span": max(len(label(key)) for key in witness),
        "commutator_max_span": max(len(label(key)) for key in force),
        "commutator_by_weight": by_weight,
        "current_overlap_exact": str(overlap),
        "witness_norm_squared_exact": str(witness_norm),
        "witness_norm_squared": float(witness_norm),
        "commutator_norm_squared_exact": str(force_norm),
        "commutator_norm_squared": float(force_norm),
        "unit_current_residual_squared_floor_exact": str(residual_floor),
        "unit_current_residual_squared_floor": float(residual_floor),
        "physical_current_residual_squared_floor_exact": str(G * G * residual_floor),
        "physical_current_residual_squared_floor": float(G * G * residual_floor),
        "vanishing_unit_residual_high_weight_norm_squared_floor_exact": str(high_norm_floor),
        "vanishing_unit_residual_high_weight_norm_squared_floor": float(high_norm_floor),
        "scope": "All separation, all Hilbert-space primitives of Pauli weight at most four. This is not a lower bound on the unrestricted current atom.",
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "all_checks_pass": all(checks.values()),
        "witness_terms": len(witness), "commutator_terms": len(force),
        "witness_norm_squared": float(witness_norm),
        "commutator_norm_squared": float(force_norm),
        "unit_current_residual_squared_floor": float(residual_floor),
        "physical_current_residual_squared_floor": float(G * G * residual_floor),
        "high_weight_norm_squared_floor": float(high_norm_floor),
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
