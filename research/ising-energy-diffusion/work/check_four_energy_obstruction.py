# /// script
# dependencies = ["sympy>=1.14"]
# ///
"""Check the finite dual for all oriented energy products of degree at most four."""

from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path

import sympy as sp

from check_three_energy_obstruction import clean, derivative, g, h, inner, pauli
from current_moment import G, H


@lru_cache(None)
def symmetrized(sites):
    if len(sites) == 1:
        return pauli.energy(sites[0])
    return clean(pauli.scale(pauli.add(*(
        pauli.jordan(pauli.energy(site), symmetrized(sites[:i] + sites[i + 1:]))
        for i, site in enumerate(sites)
    )), Fraction(1, len(sites))))


@lru_cache(None)
def oriented(gaps):
    positions = [1]
    reflected = [1]
    for gap in gaps:
        positions.append(positions[-1] + gap)
    for gap in reversed(gaps):
        reflected.append(reflected[-1] + gap)
    return clean(pauli.quotient(pauli.add(
        symmetrized(tuple(positions)),
        pauli.scale(symmetrized(tuple(reflected)), -1))))


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for rest in compositions(total - first, length - 1):
                yield (first,) + rest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("four-energy-obstruction-check.json"))
    args = parser.parse_args()
    j = pauli.from_labels({"YZ": 1, "ZY": -1})
    v = pauli.from_labels({"XY": 1, "YX": -1})
    witness = pauli.from_labels({
        "YZ": 1, "ZY": -1,
        "XY": h / g, "YX": -h / g,
        "XXY": h * (1 + 2 * h**2) / g**2,
        "YXX": -h * (1 + 2 * h**2) / g**2,
        "XYZ": 2 * h**2 / g, "ZYX": -2 * h**2 / g,
        "XZY": -2 * h**2 / g, "YZX": 2 * h**2 / g,
        "ZXYX": 2 * h**2 / g**2, "XYXZ": -2 * h**2 / g**2,
    })
    force = derivative(witness)
    checks = {
        "current_overlap": inner(j, witness) == 2,
        "force_span_at_most_five": max((word.bit_length() + 1) // 2 for word in force) <= 5,
        "h_zero_is_conserved_current": clean({word: value.subs(h, 0)
                                              for word, value in force.items()}) == {},
    }
    contact = []
    for degree, maximum_total in ((3, 6), (4, 7)):
        for total in range(1, maximum_total + 1):
            for gaps in compositions(total, degree - 1):
                if gaps >= tuple(reversed(gaps)):
                    continue
                primitive = oriented(gaps)
                overlap = inner(force, primitive)
                name = f"degree_{degree}_gap_{','.join(map(str, gaps))}"
                checks[name] = overlap == 0
                contact.append({"degree": degree, "gaps": gaps,
                                "force_overlap": str(overlap),
                                "primitive_terms": len(primitive)})

    corner = oriented((0, 0, 1))
    expected_corner = pauli.from_labels({"XYY": g**3 / 4, "YYX": -g**3 / 4,
                                         "YYZ": -g**2 * h / 4, "ZYY": g**2 * h / 4})
    checks["quartic_corner"] = corner == expected_corner
    triple_witness = clean(pauli.add(j, pauli.scale(v, h / g)))
    checks["quartic_escapes_triple_dual"] = sp.factor(
        -inner(derivative(triple_witness), corner) - g * h**2) == 0

    substitutions = {g: sp.Rational(G.numerator, G.denominator),
                     h: sp.Rational(H.numerator, H.denominator)}
    parent_dual = json.loads(Path(__file__).with_name("weight-four-dual-check.json").read_text())
    weight_force = {pauli.word(word): sp.Rational(value)
                    for word, value in parent_dual["commutator"].items()}
    escaping_contact = oriented((0, 1, 2))
    escaping_value = sp.factor(inner(weight_force, escaping_contact).subs(substitutions))
    checks["quartic_escapes_weight_four_dual"] = escaping_value == sp.Rational(
        -10829593168267111, 31925637598341000)

    pencil = clean(pauli.add(*(pauli.scale(pauli.energy(site + 1), coefficient)
                              for site, coefficient in enumerate((1, 2, 4, 7)))))
    pencil = {word: value.subs(substitutions) for word, value in pencil.items()}
    power = {0: sp.Integer(1)}
    for _ in range(5):
        power = pauli.jordan(power, pencil)
    power = pauli.quotient(power)
    reflected_power = {pauli.word(pauli.label(word)[::-1]): value
                       for word, value in power.items()}
    odd_power = pauli.add(power, pauli.scale(reflected_power, -1))
    target_force = {word: value.subs(substitutions) for word, value in force.items()}
    degree_five_escape = inner(target_force, odd_power)
    checks["degree_five_escapes_new_dual"] = degree_five_escape == sp.Rational(
        1122521798142225243, 5000000000000)

    norm = inner(witness, witness)
    floor = sp.factor(2 / norm)
    target_floor = sp.factor(floor.subs(substitutions))
    assert all(checks.values()), {name: passed for name, passed in checks.items() if not passed}
    output = {
        "check": checks,
        "witness": pauli.record(witness),
        "force": pauli.record(force),
        "witness_norm_squared": str(norm),
        "normalized_residual_floor": str(floor),
        "target_floor_exact": str(target_floor),
        "target_floor": float(target_floor),
        "contact": contact,
        "quartic_corner": pauli.record(corner),
        "weight_four_escape_contact": pauli.record(escaping_contact),
        "weight_four_force_overlap_exact": str(escaping_value),
        "degree_five_pencil": [1, 2, 4, 7],
        "degree_five_force_overlap_exact": str(degree_five_escape),
        "scope": "Exact symbolic finite dual for the oriented energy-degree-at-most-four ansatz. All-separation extension uses the support/contraction proof in four-energy-current-obstruction.md. No unrestricted Drude lower bound or sharpness claim.",
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"checks_passed": len(checks), "contacts_checked": len(contact),
                      "target_floor": float(target_floor),
                      "target_floor_exact": str(target_floor),
                      "witness_norm_squared": str(norm),
                      "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
