# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Check curvature insertions against finite momentum, and residual arithmetic."""

import numpy as np

from curvature_resolvent import CHI, PREF, build_matrix, enclose, index, quantize
from fractions import Fraction


def main():
    a, c, d, q, parity = build_matrix(4)
    a, c, d = a.toarray(), c.toarray(), d.toarray()
    identity = np.eye(len(q))
    projection = identity - np.outer(q, q) / float(CHI)
    c, d = projection @ c @ projection, projection @ d @ projection
    u = np.zeros(len(q))
    u[index(11)] = 1
    for eta in (1, 3, 10):
        base = eta * identity - a
        y = np.linalg.solve(base, u)
        z = np.linalg.solve(base, c @ y)
        x = -parity * y
        coefficient = float(PREF) * (-x @ c @ z - x @ d @ y / 2)
        memory_zero = float(PREF) * (u @ y)
        def quotient(k):
            operator = base - 1j * np.sin(k) * c + (1 - np.cos(k)) * d
            memory = float(PREF) * (u @ np.linalg.solve(operator, u))
            assert abs(memory.imag) < 2e-14
            return (memory.real - memory_zero) / (k * k)
        h = 0.002
        extrapolated = (4 * quotient(h) - quotient(2 * h)) / 3
        np.testing.assert_allclose(coefficient, extrapolated, atol=2e-9, rtol=2e-8)
        p = np.linalg.solve(base, -c @ z - d @ y / 2)
        result = enclose(Fraction(eta), quantize(y, 44), quantize(z, 44), quantize(p, 44))
        np.testing.assert_allclose(coefficient, result["curvature_center"], atol=2e-12, rtol=2e-11)
        assert result["curvature_lower"] <= coefficient <= result["curvature_upper"]
        print(f"eta={eta}: insertion={coefficient:.12g}, finite-momentum={extrapolated:.12g}")
    print("PASS: finite-momentum curvature and exact residual center agree.")


if __name__ == "__main__":
    main()
