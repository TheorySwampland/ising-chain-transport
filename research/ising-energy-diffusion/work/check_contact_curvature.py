# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Check the new contact-curvature identity in a finite Pauli compression.

This checks the algebraic identity only. It is not a certificate for the
infinite-volume resolvent or its low-frequency limit.
"""

import json
from pathlib import Path

import numpy as np

from curvature_resolvent import CHI, PREF, build_matrix, index, word_at
from current_moment import G, H


def main():
    delta, _, _, q, _ = build_matrix(4)
    delta = delta.toarray()
    chi = float(CHI)
    identity = np.eye(len(q))
    projection = identity - np.outer(q, q) / chi
    center = np.array([((word_at(i).bit_length() + 1) // 2 - 1) / 2
                       for i in range(len(q))])
    a = projection @ (center * q / np.sqrt(chi))
    b = -1j * (delta @ a)
    j = np.zeros(len(q))
    j[index(14)], j[index(11)] = float(G), -float(G)
    w = -j / np.sqrt(chi)
    u = np.zeros(len(q))
    u[index(11)] = 1
    np.testing.assert_allclose(u, np.sqrt(chi) / (2 * float(G)) * (w + 1j * b), atol=1e-14)
    contact = (2j * (np.outer(w, a) - np.outer(a, w))
               - np.outer(b, a) - np.outer(a, b.conj()))
    np.testing.assert_allclose(contact, contact.conj().T, atol=1e-14)
    mass = float(a @ a)
    expected_mass = float((G * G + H * H) / (4 * CHI * CHI))
    np.testing.assert_allclose(mass, expected_mass, atol=1e-15)
    np.testing.assert_allclose(np.vdot(b, b).real, float(2 * G * G / CHI), atol=1e-14)
    np.testing.assert_allclose(np.vdot(delta @ b, delta @ b).real,
                               float(8 * G * G * (4 * G * G + H * H + 4) / CHI),
                               atol=1e-12)
    record = []
    for eta in (1.0, 3.0, 10.0):
        matrix = eta * identity - delta
        y = np.linalg.solve(matrix, u)
        x = np.linalg.solve(matrix.T, u)
        direct = float(PREF) * 0.5j * (x @ contact @ y)
        f = float(w @ np.linalg.solve(matrix, w))
        r = float(a @ np.linalg.solve(matrix, a))
        d = mass - eta * r
        formula = 2 * f * d + eta * d * d
        assert abs(direct.imag) < 1e-14
        np.testing.assert_allclose(direct.real, formula, atol=2e-14, rtol=2e-12)
        assert 0 <= d <= mass
        assert 0 <= formula <= 2 * mass * f + eta * mass * mass
        record.append({"eta": eta, "direct_contact_curvature": direct.real,
                       "formula_contact_curvature": formula, "f": f, "d": d})
    result = {"status": "PASS", "span": 4, "dimension": len(q),
              "primitive_mass_exact": str((G * G + H * H) / (4 * CHI * CHI)),
              "record": record,
              "meaning": "Finite-compression check of an exact algebraic identity; no infinite-volume approximation claim."}
    Path(__file__).with_name("contact-curvature-check.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
