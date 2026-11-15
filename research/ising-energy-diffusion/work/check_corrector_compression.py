# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Check tensor indexing on a product tensor and an untruncated dense tensor."""

import numpy as np

from compress_current_corrector import tensor_train


def main():
    product = np.array([1.0, -2.0, 3.0, 0.5])
    tensor = product
    for factor in (product[::-1], product + 1, product * 0.3):
        tensor = np.multiply.outer(tensor, factor)
    vector = tensor.reshape(-1, order="F")
    reconstructed, _ = tensor_train(vector, 4, 1)
    np.testing.assert_allclose(reconstructed, vector, rtol=2e-13, atol=2e-13)
    vector = np.cos(np.arange(256) ** 2 / 37)
    reconstructed, _ = tensor_train(vector, 4, 16)
    np.testing.assert_allclose(reconstructed, vector, rtol=2e-12, atol=2e-12)
    print("PASS: rank-one product and full-rank dense tensor reconstruct with the stated site ordering.")


if __name__ == "__main__":
    main()
