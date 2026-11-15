# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Check the adaptive paired-coordinate map against full-word coordinates."""

import numpy as np

from adaptive_current_pair import PairedGenerator, seed
from regularized_current_pair import matrix


def main():
    generator = PairedGenerator()
    for span in (2, 3, 4):
        for parity in (True, False):
            basis = seed(span, parity)
            reference_basis, reference = matrix(span, parity)
            assert basis == reference_basis
            _, paired = generator.matrix(basis)
            np.testing.assert_allclose((paired.T @ paired).toarray(),
                                       (reference.T @ reference).toarray(), rtol=2e-14, atol=2e-13)
        # Full skew-adjointness between every retained even/odd pair.
        left, right = seed(span, True), seed(span, False)
        for a in left:
            for b in right:
                assert generator.image(a).get(b, 0) == -generator.image(b).get(a, 0)
    print("PASS: paired-coordinate Gram matrices and exact cross-parity skew-adjointness.")


if __name__ == "__main__":
    main()
