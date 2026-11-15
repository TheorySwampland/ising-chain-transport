"""Exact local Pauli algebra for the second-order diagonal-resonant model."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import argparse
import json
from pathlib import Path

from obstruction.local_charge import commutator_term


H = Fraction(1809, 2000)


def word(text):
    return tuple("IXYZ".index(letter) for letter in text)


def operator(*pairs):
    return {word(text): Fraction(value) for text, value in pairs}


def add(*parts):
    result = defaultdict(Fraction)
    for coefficient, op in parts:
        for key, value in op.items():
            result[key] += coefficient * value
    return {key: value for key, value in result.items() if value}


def derivative(hamiltonian, op):
    """Return i[sum translates h, sum translates op] in anchored coordinates."""
    result = defaultdict(Fraction)
    for source, value in op.items():
        for term, coupling in hamiltonian.items():
            for shift in range(1 - len(term), len(source)):
                local = {shift + site: pauli for site, pauli in enumerate(term) if pauli}
                entry = commutator_term(source, local)
                if entry is not None:
                    sign, target = entry
                    result[target] -= 2 * sign * coupling * value
    return {key: value for key, value in result.items() if value}


def effective_hamiltonian(h=H):
    alpha = (h * h - 2) / (h * (h * h - 4))
    beta = -1 / (h * h - 4)
    gamma = 2 / (h * (h * h - 4))
    a = 1 / (h * h - 4)
    b = -2 / (h * (h * h - 4))
    return operator(
        ("Z", alpha / 2), ("ZZ", beta), ("ZZZ", gamma / 2),
        ("XX", a / 4), ("YY", a / 4), ("ZXXZ", a / 4), ("ZYYZ", a / 4),
        ("ZXX", b / 4), ("ZYY", b / 4), ("XXZ", b / 4), ("YYZ", b / 4),
    )


def norm_squared(op):
    return sum((value * value for value in op.values()), Fraction())


def spin(state, site, size):
    return 1 - 2 * ((state >> (site % size)) & 1)


def classical_energy(state, size):
    return sum((spin(state, i, size) * spin(state, i + 1, size)
                + H * spin(state, i, size) for i in range(size)), Fraction())


def pauli_matrix(op, size, parity=0):
    """Return exact real coefficient after removing one global i**parity."""
    result = defaultdict(Fraction)
    for state in range(1 << size):
        for shift in range(size):
            for letters, coefficient in op.items():
                target, phase, value = state, 0, coefficient
                for site, pauli in enumerate(letters):
                    position = (site + shift) % size
                    z = spin(state, position, size)
                    if pauli in (2, 3):
                        value *= z
                    if pauli == 2:
                        phase += 1
                    if pauli in (1, 2):
                        target ^= 1 << position
                phase %= 4
                assert phase % 2 == parity
                result[target, state] += value if phase == parity else -value
    return {key: value for key, value in result.items() if value}


def virtual_hamiltonian(size, energy):
    result = defaultdict(Fraction)
    for state in range(1 << size):
        for first in range(size):
            middle = state ^ (1 << first)
            result[state, state] += 1 / (energy[state] - energy[middle])
            for second in range(first + 1, size):
                target = middle ^ (1 << second)
                if energy[target] == energy[state]:
                    other = state ^ (1 << second)
                    result[target, state] += (1 / (energy[state] - energy[middle])
                                              + 1 / (energy[state] - energy[other]))
    return {key: value for key, value in result.items() if value}


def local_hamiltonian(size):
    result = defaultdict(Fraction)
    for state in range(1 << size):
        for site in range(size):
            z = spin(state, site, size)
            left = spin(state, site - 1, size)
            right = spin(state, site + 1, size)
            result[state, state] += Fraction(z, 2) / (H + left + right)
            outer = spin(state, site + 2, size)
            if z != right and left == outer:
                target = state ^ (1 << site) ^ (1 << ((site + 1) % size))
                result[target, state] += 1 / (H * (H + 2 * left))
    return {key: value for key, value in result.items() if value}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.size < 8:
        parser.error("--size must be at least eight for the retained local sign check")
    size = args.size
    ham = effective_hamiltonian()
    u = operator(("XY", 1), ("YX", -1), ("ZXYZ", 1), ("ZYXZ", -1))
    energy = [classical_energy(state, size) for state in range(1 << size)]
    virtual = virtual_hamiltonian(size, energy)
    local = local_hamiltonian(size)
    pauli = pauli_matrix(ham, size)
    u_matrix = pauli_matrix(u, size, parity=1)
    c_matrix = pauli_matrix(operator(("XY", 1), ("YX", -1)), size, parity=1)
    one_down = {1 << site for site in range(size)}
    e1 = size * (1 + H) - 4 - 2 * H
    epsilon = Fraction(size, 2) / (H + 2) + (2 - H) / (H * (H + 2))
    hopping = 1 / (H * (H + 2))
    expected_h = {}
    expected_u = {}
    for site in range(size):
        source = 1 << site
        expected_h[source, source] = epsilon
        for step in (-1, 1):
            target = 1 << ((site + step) % size)
            expected_h[target, source] = hopping
            expected_u[target, source] = 4 * step
    restricted_h = {key: value for key, value in pauli.items() if key[1] in one_down}
    restricted_u = {key: value for key, value in u_matrix.items() if key[1] in one_down}
    restricted_c = {key: value for key, value in c_matrix.items() if key[1] in one_down}

    # Check the sign A_eff=-i[H2,.] on a nonzero diagonal reflection-odd density.
    b_matrix = pauli_matrix(operator(("ZZZIZ", 1), ("ZIZZZ", -1)), size)
    b = [b_matrix.get((state, state), Fraction()) for state in range(1 << size)]
    inverse = {}
    for state in range(1 << size):
        for site in range(size):
            target = state ^ (1 << site)
            value = (b[target] - b[state]) / (energy[state] - energy[target])
            if value:
                inverse[state, target] = value
    effective = defaultdict(Fraction)
    for (row, column), value in inverse.items():
        for site in range(size):
            effective[row ^ (1 << site), column] += value
            effective[row, column ^ (1 << site)] -= value
    effective = {key: value for key, value in effective.items()
                 if value and energy[key[0]] == energy[key[1]]}
    predicted = {(row, column): value * (b[row] - b[column])
                 for (row, column), value in pauli.items() if b[row] != b[column]}
    checks = {
        "virtual_paths_equal_local_formula": virtual == local,
        "local_formula_equal_pauli_density": local == pauli,
        "effective_sign_on_nonzero_test": bool(effective) and effective == predicted,
        "diagonal_energy_conservation": all(energy[row] == energy[column] for row, column in pauli),
        "magnetization_conservation": derivative(ham, operator(("Z", 1))) == {},
        "bond_energy_conservation": derivative(ham, operator(("ZZ", 1))) == {},
        "one_down_energy_isolated": {state for state, value in enumerate(energy) if value == e1} == one_down,
        "one_down_effective_hamiltonian": restricted_h == expected_h,
        "one_down_source": restricted_u == expected_u,
        "one_down_unprojected_exchange_current": restricted_c == {key: value / 2 for key, value in expected_u.items()},
    }
    assert all(checks.values()), checks
    force = derivative(ham, u)
    result = {
        "h": str(H), "finite_ring_size": size,
        "effective_density": {"".join("IXYZ"[a] for a in key): str(value)
                              for key, value in sorted(ham.items())},
        "one_down_hopping": str(hopping), "one_down_diagonal": str(epsilon),
        "one_down_source_squared_trace": 32 * size,
        "one_down_conserved_norm_per_site": str(Fraction(32, 1 << size)),
        "full_effective_source_force_terms": len(force),
        "full_effective_source_force_norm_squared": str(norm_squared(force)),
        "effective_sign_test_nonzero_entries": len(effective),
        "full_current_eigenbranch_linear_coefficient_at_q_pi_over_two": str(4 / H),
        "check": checks,
        "scope": "Exact finite checks of the local effective Hamiltonian and conventions; all-size/local-primitive obstruction is proved in resonant-effective.md.",
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
