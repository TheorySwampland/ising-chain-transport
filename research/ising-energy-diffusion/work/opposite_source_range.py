# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""One exact opposite-symmetry block for the two short coefficient sources.

Primitives have odd Y parity, odd reflection, and span<=3. Every even-Y,
odd-reflection output through span four is retained. The source-space
intersection is computed as a block; no per-word or support grid is run.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import time

import sympy as sp

from current_moment import G, H, SCALE, commutator
from local_source_range import (
    decode, derivative, encode, endpoint_vertex, even_y, inner, label,
    particular, reverse, span, word_from_label,
)


def pair(first, second, sign=-1):
    return {word_from_label(first): F(1), word_from_label(second): F(sign)}


def basis(maximum, parity):
    return [word for word in range(1, 4**maximum)
            if word & 3 and even_y(word) == parity and word < reverse(word)]


def raw_pair(word):
    return {word: 1, reverse(word): -1}


def expand(coordinates, representatives):
    result = {}
    for coefficient, word in zip(coordinates, representatives):
        value = F(str(coefficient))
        if value:
            result[word], result[reverse(word)] = value, -value
    return result


def calculate():
    started = time.monotonic()
    primitive = basis(3, False)
    output = basis(4, True)
    row_index = {word: i for i, word in enumerate(output)}
    names = ["XZ-ZX", "XIZ-ZIX", "XXZ-ZXX", "XYY-YYX", "XZZ-ZZX", "YYZ-ZYY"]
    sources = [pair(*name.split("-")) for name in names]
    source_matrix = sp.Matrix([[source.get(word, F(0)) for source in sources] for word in output])
    matrix = sp.zeros(len(output), len(primitive))
    for column, word in enumerate(primitive):
        raw = commutator(raw_pair(word))
        for target, value in raw.items():
            assert even_y(target) and raw.get(reverse(target)) == -value
            if target < reverse(target):
                matrix[row_index[target], column] = value
    inside = [i for i, word in enumerate(output) if span(word) <= 3]
    outside = [i for i, word in enumerate(output) if span(word) > 3]
    exterior = matrix[outside, :]
    nullspace = exterior.nullspace()
    null_matrix = sp.Matrix.hstack(*nullspace)
    source_coordinates = source_matrix[inside, :]
    assert source_coordinates.T * source_coordinates == sp.eye(len(sources))
    effective = source_coordinates.T * matrix[inside, :] * null_matrix
    constraints = effective.T.nullspace()
    assert len(primitive) == 9 and len(output) == 37 and len(nullspace) == 4
    assert effective.rank() == 4
    assert sp.Matrix([[0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 1, 0]]) * effective == sp.zeros(2, 4)
    selected = [1, 4]
    intersection_dimension = len(selected) - sp.Matrix.hstack(*constraints).T[:, selected].rank()
    assert intersection_dimension == 0

    # Keep an explicit source-range basis, using all four analytic exterior
    # cancellations in one block rather than separate inverse searches.
    primitive_names = ["YZ-ZY", "XY-YX", "XYZ-ZYX", "YXZ-ZXY"]
    primitive_vectors = [pair(*name.split("-")) for name in primitive_names]
    image_columns = []
    for value in primitive_vectors:
        dv = derivative(value)
        assert max(map(span, dv)) <= 3
        image_columns.append([inner(source, dv)/inner(source, source) for source in sources])
    expected = sp.Matrix([
        [2*H, -2*G, 0, 0],
        [0, 0, 0, 0],
        [0, 2, 2*H, 2*H],
        [0, 0, 2*G, 0],
        [0, 0, -2*G, 0],
        [0, 2, -2*H, -2*H],
    ])
    actual = sp.Matrix.hstack(*(sp.Matrix(column) for column in image_columns))
    assert actual == expected and actual.rank() == 4

    # Two simultaneous local cokernel witnesses, normalized on the selected
    # p1,p2 sources; the second also detects the ell coordinate.
    source_functionals = sp.Matrix([[0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 1, 0]])
    inside_functionals = source_coordinates * source_functionals.T
    witness_rhs = -matrix[inside, :].T * inside_functionals
    exterior_functionals = particular(exterior.T, witness_rhs)
    witnesses = []
    for column, selected_index in enumerate(selected):
        functional = sp.zeros(len(output), 1)
        for k, row in enumerate(inside):
            functional[row] = inside_functionals[k, column]
        for k, row in enumerate(outside):
            functional[row] = exterior_functionals[k, column]
        assert functional.T * matrix == sp.zeros(1, len(primitive))
        witness = expand(functional/2, output)  # all odd-reflection basis norms are two
        dw = derivative(witness)
        assert dw and all(span(word) > 3 for word in dw)
        witnesses.append({"selected_source": names[selected_index],
                          "witness": encode(witness), "witness_span": max(map(span, witness)),
                          "source_pairing": [str(inner(witness, source)) for source in sources],
                          "witness_norm_squared_exact": str(inner(witness, witness)),
                          "derivative_minimum_span": min(map(span, dw)),
                          "derivative_maximum_span": max(map(span, dw)),
                          "not_conserved": True})

    # The complete first-corrector source sector has six coordinates. Modulo
    # F10 its C-image has only q1 and q2, with coefficient g on p1 and p2.
    q1, q2 = pair("XIY", "YIX", 1), pair("XZY", "YZX", 1)
    vertex_images = [endpoint_vertex(source) for source in sources]
    quotient = [[inner(q, value)/inner(q, q) for value in vertex_images] for q in (q1, q2)]
    assert quotient == [[F(0), G, F(0), F(0), F(0), F(0)],
                        [F(0), F(0), F(0), F(0), G, F(0)]]
    return {
        "g_exact": str(G), "h_exact": str(H),
        "primitive_sector": "odd Y, odd reflection, span<=3",
        "source_sector": "even Y, odd reflection, span<=3",
        "full_output_span": 4, "primitive_dimension": len(primitive),
        "full_output_dimension": len(output), "source_dimension": len(sources),
        "exterior_kernel_dimension": len(nullspace), "attained_source_dimension": 4,
        "source_basis": names, "source_vectors": [encode(value) for value in sources],
        "source_constraints": [[str(value) for value in row] for row in source_functionals.tolist()],
        "selected_source": [names[i] for i in selected], "selected_intersection_dimension": 0,
        "exterior_kernel_basis": [{"primitive": name, "vector": encode(value),
                                    "derivative_source_coordinates": list(map(str, actual[:, i]))}
                                   for i, (name, value) in enumerate(zip(primitive_names, primitive_vectors))],
        "local_cokernel_witness": witnesses,
        "vertex_quotient": {"quotient_source": ["XIY+YIX", "XZY+YZX"],
                            "matrix_exact": [[str(value) for value in row] for row in quotient],
                            "rank": 2, "full_vertex_images": [encode(value) for value in vertex_images],
                            "raw_pair_coefficient_formula": "beta_q1=g*alpha_(XIZ-ZIX); beta_q2=g*alpha_(XZZ-ZZX)"},
        "scope": "Exact cap-three range and local witnesses. All-finite-support reduction is supplied separately by the row-local reflection-odd argument.",
        "elapsed_seconds": time.monotonic()-started,
    }


def verify(data):
    sources = [decode(value) for value in data["source_vectors"]]
    for item in data["exterior_kernel_basis"]:
        primitive = decode(item["vector"])
        dv = derivative(primitive)
        expected = {}
        for coefficient, source in zip(map(F, item["derivative_source_coordinates"]), sources):
            for word, value in source.items():
                expected[word] = expected.get(word, F(0))+coefficient*value
        assert dv == {word: value for word, value in expected.items() if value}
    for item in data["local_cokernel_witness"]:
        witness = decode(item["witness"])
        assert [str(inner(witness, source)) for source in sources] == item["source_pairing"]
        assert all(span(word) > 3 for word in derivative(witness))
    return {"exact": True, "attained_basis_count": 4, "independent_selected_source_witnesses": 2}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("opposite-source-range.json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        print(json.dumps(verify(json.loads(args.verify.read_text())), indent=2))
        return
    data = calculate()
    verify(data)
    args.output.write_text(json.dumps(data, indent=2)+"\n")
    check = verify(json.loads(args.output.read_text()))
    print(json.dumps({key: data[key] for key in (
        "primitive_dimension", "full_output_dimension", "source_dimension", "exterior_kernel_dimension",
        "attained_source_dimension", "selected_intersection_dimension", "elapsed_seconds")}, indent=2))
    print(json.dumps({"output": str(args.output), "readback": check}, indent=2))


if __name__ == "__main__":
    main()
