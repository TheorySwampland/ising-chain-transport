# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Complete exact source-range intersection: odd-Y/even-reflection span<=3.

Primitive span is capped at four, and every exterior output through span five
is retained. This is one block range calculation, not a per-word inverse grid
or a conserved-charge search. The saved certificate consists of ten right
inverse columns and three local cokernel witnesses.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from math import lcm
from pathlib import Path
import time

import sympy as sp

from current_moment import G, H, SCALE, commutator


def span(word):
    return (word.bit_length()+1)//2


def reverse(word):
    result = 0
    while word:
        result = (result << 2) | (word & 3)
        word >>= 2
    return result


def even_y(word):
    count = 0
    while word:
        count += (word & 3) == 2
        word >>= 2
    return count % 2 == 0


def label(word):
    result = ""
    while word:
        result += "IXYZ"[word & 3]
        word >>= 2
    return result


def basis(maximum, parity):
    return [word for word in range(1, 4**maximum)
            if word & 3 and even_y(word) == parity and word <= reverse(word)]


def vector(word):
    return {word: F(1)} if word == reverse(word) else {word: F(1), reverse(word): F(1)}


def basis_name(word):
    return "+".join(sorted({label(word), label(reverse(word))}))


def derivative(value):
    denominator = lcm(*(coefficient.denominator for coefficient in value.values())) if value else 1
    integer = {word: int(coefficient * denominator) for word, coefficient in value.items()}
    return {word: F(coefficient, denominator*SCALE)
            for word, coefficient in commutator(integer).items() if coefficient}


def endpoint_vertex(value):
    result = {}
    for word, coefficient in value.items():
        last = 2*(span(word)-1)
        if (word & 3) in (2, 3):
            result[word ^ 1] = result.get(word ^ 1, F(0))-G*coefficient
        if ((word >> last) & 3) in (2, 3):
            target = word ^ (1 << last)
            result[target] = result.get(target, F(0))+G*coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def word_from_label(text):
    return sum("IXYZ".index(symbol) << (2*i) for i, symbol in enumerate(text))


def vertex_observation():
    def pair(first, second, sign=-1):
        return {word_from_label(first): F(1), word_from_label(second): F(sign)}
    first, second = pair("XIZ", "ZIX"), pair("XZZ", "ZZX")
    first_source, second_source = pair("XIY", "YIX", 1), pair("XZY", "YZX", 1)
    assert endpoint_vertex(first) == {word: G*value for word, value in first_source.items()}
    assert endpoint_vertex(second) == {word: G*value for word, value in second_source.items()}
    assert not endpoint_vertex({word_from_label("XYX"): F(1)})
    other = pair("YYZ", "ZYY")
    coupling = inner(derivative(first), derivative(other))
    current = {14: G, 11: -G}
    assert coupling == 8*G and inner(current, derivative(first)) == 0
    return {"C_XIZ_minus_ZIX": encode(endpoint_vertex(first)),
            "C_XZZ_minus_ZZX": encode(endpoint_vertex(second)),
            "C_XYX_zero": True,
            "first_trial_bad_direction": encode(first),
            "first_trial_coupled_direction": encode(other),
            "derivative_inner_product_exact": str(coupling),
            "bad_direction_current_source_overlap_exact": "0",
            "bad_direction_norm_squared_exact": str(inner(first, first)),
            "bad_direction_derivative_norm_squared_exact": str(inner(derivative(first), derivative(first))),
            "meaning": "Removing the excluded vertex-input coordinates is not a generally cost-decreasing projection for the first corrector."}


def inner(left, right):
    return sum((value * right.get(word, F(0)) for word, value in left.items()), F(0))


def encode(value):
    return [[word, str(coefficient)] for word, coefficient in sorted(value.items()) if coefficient]


def decode(value):
    return {int(word): F(coefficient) for word, coefficient in value}


def expand(coordinates, representatives):
    result = {}
    for coefficient, word in zip(coordinates, representatives):
        coefficient = F(str(coefficient))
        if coefficient:
            result[word] = coefficient
            result[reverse(word)] = coefficient
    return result


def particular(matrix, rhs):
    solution, parameters = matrix.gauss_jordan_solve(rhs)
    return solution.subs({symbol: 0 for symbol in parameters})


def calculate():
    started = time.monotonic()
    prim, output, source = basis(4, True), basis(5, False), basis(3, False)
    output_row = {word: i for i, word in enumerate(output)}
    matrix = sp.zeros(len(output), len(prim))
    for j, word in enumerate(prim):
        raw = commutator({w: int(v) for w, v in vector(word).items()})
        for target, coefficient in raw.items():
            assert not even_y(target) and raw.get(reverse(target)) == coefficient
            if target <= reverse(target):
                matrix[output_row[target], j] = coefficient
    inside = [output_row[word] for word in source]
    outside = [i for i, word in enumerate(output) if span(word) > 3]
    exterior = matrix[outside, :]
    nullspace = exterior.nullspace()
    null_matrix = sp.Matrix.hstack(*nullspace)
    effective = matrix[inside, :] * null_matrix
    annihilator = effective.T.nullspace()
    # The calculated source cokernel is particularly simple: three individual
    # source coordinates, not three unexplained numerical singular vectors.
    excluded = []
    for row in annihilator:
        positions = [i for i, value in enumerate(row) if value]
        assert len(positions) == 1
        excluded.append(positions[0])
    excluded = sorted(excluded)
    included = [i for i in range(len(source)) if i not in excluded]
    assert len(source) == 13 and len(included) == 10 and len(excluded) == 3
    assert effective.rank() == len(included)

    rhs = sp.zeros(len(source), len(included))
    for j, coordinate in enumerate(included):
        rhs[coordinate, j] = SCALE
    right = null_matrix * particular(effective, rhs)
    # Fix the one finite kernel direction by orthogonal projection off energy.
    energy = sp.zeros(len(prim), 1)
    for word, coefficient in ((1, G), (3, H), (15, F(1))):
        energy[prim.index(word)] = sp.Rational(coefficient.numerator, coefficient.denominator)
    gram = sp.diag(*[1 if word == reverse(word) else 2 for word in prim])
    chi = (energy.T * gram * energy)[0]
    assert matrix * energy == sp.zeros(len(output), 1)
    right -= energy * (energy.T * gram * right) / chi
    assert matrix[inside, :] * right == rhs
    assert matrix[outside, :] * right == sp.zeros(len(outside), len(included))

    right_record = []
    hs_squared = F(0)
    for j, coordinate in enumerate(included):
        target, primitive = vector(source[coordinate]), expand(right[:, j], prim)
        norm = inner(primitive, primitive)
        source_norm = inner(target, target)
        hs_squared += norm/source_norm
        right_record.append({"source_coordinate": coordinate,
                             "source": basis_name(source[coordinate]),
                             "source_vector": encode(target), "primitive": encode(primitive),
                             "primitive_span": max(map(span, primitive), default=0),
                             "primitive_norm_squared_exact": str(norm),
                             "source_norm_squared_exact": str(source_norm)})

    witness_rhs = -matrix[[inside[i] for i in excluded], :].T
    witness_exterior = particular(exterior.T, witness_rhs)
    witnesses = []
    for j, coordinate in enumerate(excluded):
        functional = sp.zeros(len(output), 1)
        functional[inside[coordinate]] = 1
        for k, row in enumerate(outside):
            functional[row] = witness_exterior[k, j]
        assert functional.T * matrix == sp.zeros(1, len(prim))
        hilbert = [functional[i]/(1 if word == reverse(word) else 2)
                   for i, word in enumerate(output)]
        witness = expand(hilbert, output)
        dw = derivative(witness)
        assert dw and all(span(word) > 4 for word in dw)
        witnesses.append({"excluded_source_coordinate": coordinate,
                          "source": basis_name(source[coordinate]),
                          "source_vector": encode(vector(source[coordinate])),
                          "witness": encode(witness),
                          "witness_span": max(map(span, witness)),
                          "witness_norm_squared_exact": str(inner(witness, witness)),
                          "source_pairing_exact": str(inner(witness, vector(source[coordinate]))),
                          "derivative_minimum_span": min(map(span, dw)),
                          "derivative_maximum_span": max(map(span, dw)),
                          "derivative_nonzero_terms": len(dw),
                          "not_a_conserved_charge": True})
    result = {
        "source_sector": "reflection-even and odd in linear Y parity",
        "primitive_sector": "reflection-even and even in linear Y parity",
        "source_span": 3, "primitive_span_cap": 4, "full_output_span": 5,
        "source_dimension": len(source), "primitive_dimension": len(prim),
        "full_output_dimension": len(output), "exterior_nullity": len(nullspace),
        "range_dimension": len(included), "source_cokernel_dimension": len(excluded),
        "source_basis": [basis_name(word) for word in source],
        "source_basis_representative": source,
        "included_source_coordinate": included, "excluded_source_coordinate": excluded,
        "excluded_source": [basis_name(source[i]) for i in excluded],
        "right_inverse": right_record, "cokernel_witness": witnesses,
        "right_inverse_hilbert_schmidt_squared_exact": str(hs_squared),
        "right_inverse_hilbert_schmidt_squared": float(hs_squared),
        "right_inverse_energy_orthogonal": True,
        "g_exact": str(G), "h_exact": str(H),
        "vertex_observation": vertex_observation(),
        "analytic_support_reduction_note": "local-source-range.md; the all-support extension uses separate row-local identities, not finite-rank extrapolation",
        "scope": "Complete cap-four local inverse range for span-three sources. No all-support exclusion is inferred from this finite calculation.",
        "elapsed_seconds": time.monotonic()-started,
    }
    verify(result)
    return result


def verify(data):
    """Check the saved finite range certificate without repeating elimination."""
    sources = [vector(word) for word in data["source_basis_representative"]]
    for row in data["right_inverse"]:
        primitive, target = decode(row["primitive"]), decode(row["source_vector"])
        assert max(map(span, primitive)) <= data["primitive_span_cap"]
        assert derivative(primitive) == target
        assert inner(primitive, primitive) == F(row["primitive_norm_squared_exact"])
    for row in data["cokernel_witness"]:
        witness = decode(row["witness"])
        dw = derivative(witness)
        assert dw and all(span(word) > data["primitive_span_cap"] for word in dw)
        coordinate = row["excluded_source_coordinate"]
        for i, source in enumerate(sources):
            assert inner(witness, source) == (1 if i == coordinate else 0)
    assert len(data["right_inverse"]) + len(data["cokernel_witness"]) == len(sources)
    return {"exact": True, "right_inverse_columns": len(data["right_inverse"]),
            "independent_cokernel_witnesses": len(data["cokernel_witness"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("local-source-range.json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        print(json.dumps(verify(json.loads(args.verify.read_text())), indent=2))
        return
    data = calculate()
    args.output.write_text(json.dumps(data, indent=2)+"\n")
    readback = verify(json.loads(args.output.read_text()))
    print(json.dumps({key: data[key] for key in (
        "source_dimension", "primitive_dimension", "full_output_dimension", "exterior_nullity",
        "range_dimension", "source_cokernel_dimension", "excluded_source",
        "right_inverse_hilbert_schmidt_squared", "elapsed_seconds")}, indent=2))
    print(json.dumps({"output": str(args.output), "readback": readback}, indent=2))


if __name__ == "__main__":
    main()
