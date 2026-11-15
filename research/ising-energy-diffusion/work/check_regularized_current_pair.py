# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Compare the support-two optimizer with a closed-form one/two-variable solve."""

from fractions import Fraction as F

import numpy as np
from scipy.sparse.linalg import lsmr

from current_moment import G, H
from regularized_current_pair import PREF, certify, exact_vector, index, matrix


def main():
    reps_a, a = matrix(2, True)
    reps_b, b = matrix(2, False)
    assert len(reps_a) == 1 and len(reps_b) == 2
    source = np.zeros(a.shape[0])
    source[index(14)], source[index(11)] = 1, -1
    source_b = np.zeros(2)
    source_b[reps_b.index(11)] = -np.sqrt(2)
    for eta in map(F, ("1", "0.3", "0.1")):
        e = float(eta)
        ca = lsmr(a, source, damp=e, atol=1e-14, btol=1e-14)[0]
        cb = np.linalg.solve((b.T @ b).toarray() + e * e * np.eye(2), e * source_b)
        result = certify(eta, exact_vector(reps_a, ca), exact_vector(reps_b, cb))
        primal = 2 * (eta * eta + 4 * G * G) / (eta * (eta * eta + 4 * (G * G + H * H)))
        det = (eta * eta + 4 * H * H) * (eta * eta + 4 * G * G + 8) - 16 * G * G * H * H
        dual = 2 * eta * (eta * eta + 4 * G * G + 8) / det
        assert 0 <= F(result["upper_exact"]) - PREF * primal < F(1, 10 ** 20)
        assert 0 <= PREF * dual - F(result["lower_exact"]) < F(1, 10 ** 20)
        print(f"eta={eta}: exact analytic primal/dual optimum agrees after dyadic rounding")
    print("PASS: support-two solver signs, normalization, and exterior current commutator.")


if __name__ == "__main__":
    main()
