# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Check exact Pauli moments against direct finite-ring matrix commutators."""

from fractions import Fraction

import numpy as np

from current_moment import G, SCALE, commutator, inner


def main() -> None:
    size = 8
    identity = np.eye(2, dtype=complex)
    pauli = {"I": identity,
             "X": np.array([[0, 1], [1, 0]], dtype=complex),
             "Y": np.array([[0, -1j], [1j, 0]], dtype=complex),
             "Z": np.diag([1, -1]).astype(complex)}

    def matrix(site_map: dict[int, str]) -> np.ndarray:
        result = np.ones((1, 1), dtype=complex)
        for site in range(size):
            result = np.kron(result, pauli[site_map.get(site, "I")])
        return result

    dimension = 2 ** size
    hamiltonian = np.zeros((dimension, dimension), dtype=complex)
    current = np.zeros_like(hamiltonian)
    for site in range(size):
        neighbor = (site + 1) % size
        hamiltonian += matrix({site: "Z", neighbor: "Z"})
        hamiltonian += 1.4 * matrix({site: "X"}) + 0.9045 * matrix({site: "Z"})
        current += 1.4 * (matrix({site: "Y", neighbor: "Z"}) - matrix({site: "Z", neighbor: "Y"}))
    exact = {14: 1, 11: -1}
    for order in range(5):
        from_matrix = np.vdot(current, current).real / dimension / size
        from_pauli = float(G * G * Fraction(inner(exact, exact), SCALE ** (2 * order)))
        np.testing.assert_allclose(from_matrix, from_pauli, rtol=2e-13)
        print(f"moment {2 * order}: matrix={from_matrix:.14g}, exact={from_pauli:.14g}")
        if order < 4:
            current = 1j * (hamiltonian @ current - current @ hamiltonian)
            exact = commutator(exact)
    print("PASS: independent 8-site matrix calculation agrees through moment 8.")


if __name__ == "__main__":
    main()
