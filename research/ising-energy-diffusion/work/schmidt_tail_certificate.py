# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Certify Frobenius Schmidt tails of an exact Gaussian-rational matrix.

Only a rounded numerical SVD is used to choose factors. All contraction
scalars are computed exactly using Python-object integer arrays. If the
Frobenius Gram defects are below one, polar isometries give a rigorous error
bound to a matrix with the specified rational singular values. The distance
to rank-r matrices is 1-Lipschitz, so subtracting this error certifies a tail.

API:
    report, factors = certify_schmidt_tail(Ar, Ai, denominator, ranks)
    save_factor_archive(path, factors, certificate=report, metadata={...})
    factors = load_factor_archive(path)
    # Recompute using the retained factors; no numerical SVD is repeated:
    report, _ = certify_schmidt_tail(Ar, Ai, denominator, ranks, factors=factors)

Reports contain fractions.Fraction values. Factor archives retain them and
int64 U/V/s numerators without pickle. This module performs no transport
optimization and makes no claim about rank restriction of an unsaved matrix.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import gcd, isqrt, lcm
import operator
from pathlib import Path
import tempfile

import numpy as np


def _integer_array(values, ndim):
    array = np.asarray(values, dtype=object)
    if array.ndim != ndim:
        raise ValueError(f"Expected a {ndim}-dimensional integer array")
    result = np.empty(array.shape, dtype=object)
    for source, target in zip(array.flat, range(array.size)):
        result.flat[target] = int(operator.index(source))
    return result


def _matrix_input(real_numerator, imag_numerator, denominator):
    denominator = int(operator.index(denominator))
    if denominator <= 0:
        raise ValueError("The common matrix denominator must be positive")
    real = _integer_array(real_numerator, 2)
    imag = _integer_array(imag_numerator, 2)
    if real.shape != imag.shape or not all(real.shape):
        raise ValueError("Real and imaginary numerator matrices need the same nonempty shape")
    return real, imag, denominator


def sqrt_bounds(value, bits=80):
    """Exact dyadic lower and upper bounds on sqrt(nonnegative Fraction)."""
    value = F(value)
    bits = int(operator.index(bits))
    if value < 0 or bits < 0:
        raise ValueError("Square-root argument and precision must be nonnegative")
    scale = 1 << bits
    root = isqrt(value.numerator * scale * scale // value.denominator)
    lower = F(root, scale)
    upper = lower if root * root * value.denominator == value.numerator * scale * scale else F(root + 1, scale)
    assert lower * lower <= value <= upper * upper
    return lower, upper


def matrix_fingerprint(real_numerator, imag_numerator, denominator):
    """Hash the exact matrix, invariant under a common rescaling of its integers."""
    real, imag, denominator = _matrix_input(real_numerator, imag_numerator, denominator)
    divisor = denominator
    for component in (real, imag):
        for value in component.flat:
            divisor = gcd(divisor, value)
            if divisor == 1:
                break
        if divisor == 1:
            break
    digest = sha256(f"{real.shape[0]} {real.shape[1]} {denominator // divisor}\n".encode())
    for component in (real, imag):
        for value in component.flat:
            digest.update(f"{value // divisor}\n".encode())
    return digest.hexdigest()


def _quantize_int64(values, denominator):
    rounded = np.rint(np.asarray(values) * denominator)
    if not np.all(np.isfinite(rounded)) or np.any(rounded >= 2.0 ** 63) or np.any(rounded < -2.0 ** 63):
        raise OverflowError("Rounded SVD factors exceed int64; decrease factor precision")
    return rounded.astype(np.int64)


def rounded_svd_factors(real_numerator, imag_numerator, denominator, bits=40):
    """Choose full reduced-SVD factors and quantize them to one dyadic grid."""
    real, imag, denominator = _matrix_input(real_numerator, imag_numerator, denominator)
    bits = int(operator.index(bits))
    if bits < 1 or bits > 62:
        raise ValueError("Factor precision must lie between 1 and 62 bits")
    numerical = np.empty(real.shape, dtype=np.complex128)
    for i in range(real.size):
        numerical.flat[i] = complex(float(F(real.flat[i], denominator)), float(F(imag.flat[i], denominator)))
    u, singular, vh = np.linalg.svd(numerical, full_matrices=False)
    v = vh.conj().T
    scale = 1 << bits
    return {"ur": _quantize_int64(u.real, scale), "ui": _quantize_int64(u.imag, scale),
            "vr": _quantize_int64(v.real, scale), "vi": _quantize_int64(v.imag, scale),
            "s": _quantize_int64(singular, scale), "denominator": scale}


def _factor_input(factors, shape):
    denominator = int(operator.index(factors["denominator"]))
    if denominator <= 0:
        raise ValueError("The factor denominator must be positive")
    ur, ui, vr, vi = (_integer_array(factors[key], 2) for key in ("ur", "ui", "vr", "vi"))
    singular = _integer_array(factors["s"], 1)
    p = singular.size
    if p < 1 or p > min(shape):
        raise ValueError("The number of columns must be between one and min(matrix.shape)")
    if ur.shape != ui.shape or vr.shape != vi.shape or ur.shape != (shape[0], p) or vr.shape != (shape[1], p):
        raise ValueError("Inconsistent SVD factor dimensions")
    if any(s < 0 for s in singular) or any(singular[i] < singular[i + 1] for i in range(p - 1)):
        raise ValueError("Rounded singular values must be nonnegative and descending")
    return ur, ui, vr, vi, singular, denominator


def _matmul(left, right):
    """The integer dtype is intentional; never contract int64 factors directly."""
    assert left.dtype == object and right.dtype == object
    if not np.any(left) or not np.any(right):
        return np.zeros((left.shape[0], right.shape[1]), dtype=object)
    return left @ right


def _squared_sum(*arrays):
    return sum(value * value for array in arrays for value in array.flat)


def _gram_defect_squared(real, imag, denominator):
    gram_real = _matmul(real.T, real) + _matmul(imag.T, imag)
    gram_imag = _matmul(real.T, imag) - _matmul(imag.T, real)
    for i in range(real.shape[1]):
        gram_real[i, i] -= denominator * denominator
    return F(_squared_sum(gram_real, gram_imag), denominator ** 4)


def certify_schmidt_tail(real_numerator, imag_numerator, denominator, ranks,
                         *, factors=None, bits=40, sqrt_bits=80):
    """Return (exact report, rounded factors) for tail_r(A)=dist_F(A, rank<=r).

    A=(real_numerator+i*imag_numerator)/denominator. Ranks are nonnegative
    integers. A supplied factor dictionary bypasses the numerical SVD; its
    arrays may come directly from load_factor_archive. Every arithmetic
    scalar in the returned certificate is a Fraction or an integer.
    """
    real, imag, denominator = _matrix_input(real_numerator, imag_numerator, denominator)
    ranks = [int(operator.index(rank)) for rank in ranks]
    if any(rank < 0 for rank in ranks):
        raise ValueError("Ranks must be nonnegative")
    if factors is None:
        factors = rounded_svd_factors(real, imag, denominator, bits=bits)
    ur, ui, vr, vi, singular, scale = _factor_input(factors, real.shape)
    # All products below are Python-object integer operations, including
    # diagonal scaling, before any denominator is applied.
    us_real, us_imag = ur * singular, ui * singular
    reconstruction_real = _matmul(us_real, vr.T) + _matmul(us_imag, vi.T)
    reconstruction_imag = _matmul(us_imag, vr.T) - _matmul(us_real, vi.T)
    residual_denominator = lcm(denominator, scale ** 3)
    residual_real = real * (residual_denominator // denominator) - reconstruction_real * (residual_denominator // scale ** 3)
    residual_imag = imag * (residual_denominator // denominator) - reconstruction_imag * (residual_denominator // scale ** 3)
    residual_squared = F(_squared_sum(residual_real, residual_imag), residual_denominator ** 2)
    gram_u_squared = _gram_defect_squared(ur, ui, scale)
    gram_v_squared = _gram_defect_squared(vr, vi, scale)
    residual_upper = sqrt_bounds(residual_squared, sqrt_bits)[1]
    du = sqrt_bounds(gram_u_squared, sqrt_bits)[1]
    dv = sqrt_bounds(gram_v_squared, sqrt_bits)[1]
    if du >= 1 or dv >= 1:
        raise ValueError("Rounded factors are too far from isometries: certified Gram defect is >=1")
    singular_squared = F(sum(value * value for value in singular), scale * scale)
    singular_upper = sqrt_bounds(singular_squared, sqrt_bits)[1]
    total_error = residual_upper + singular_upper * (du * (1 + dv) + dv)
    bounds = []
    for rank in ranks:
        tail_squared = F(sum(value * value for value in singular[rank:]), scale * scale)
        tail_lower, tail_upper = sqrt_bounds(tail_squared, sqrt_bits)
        certified_lower = max(F(0), tail_lower - total_error)
        bounds.append({"rank": rank, "rounded_tail_squared": tail_squared,
                       "rounded_tail_lower": tail_lower, "rounded_tail_upper": tail_upper,
                       "tail_lower": certified_lower, "tail_squared_lower": certified_lower ** 2,
                       "tail_upper": tail_upper + total_error})
    certificate = {
        "shape": list(real.shape), "matrix_fingerprint": matrix_fingerprint(real, imag, denominator),
        "factor_columns": len(singular), "factor_denominator": scale, "sqrt_bits": sqrt_bits,
        "residual_squared": residual_squared, "gram_u_defect_squared": gram_u_squared,
        "gram_v_defect_squared": gram_v_squared, "singular_norm_squared": singular_squared,
        "residual_upper": residual_upper, "gram_u_defect_upper": du, "gram_v_defect_upper": dv,
        "singular_norm_upper": singular_upper, "total_error_upper": total_error, "bound": bounds,
        "scope": "Frobenius Schmidt tail of this exact Gaussian-rational matrix only.",
    }
    return certificate, factors


def _json_default(value):
    if isinstance(value, F):
        return {"__fraction__": str(value)}
    if isinstance(value, np.integer):
        return int(value)
    raise TypeError(f"Cannot serialize {type(value)}")


def _json_hook(value):
    if set(value) == {"__fraction__"}:
        return F(value["__fraction__"])
    return value


def save_factor_archive(path, factors, *, certificate=None, metadata=None):
    """Store exact int64 factors plus optional exact certificate without pickle."""
    arrays = {}
    for key in ("ur", "ui", "vr", "vi", "s"):
        array = np.asarray(factors[key])
        if array.dtype != np.int64:
            raise TypeError("Factor archives require int64 numerator arrays")
        arrays[key] = array
    arrays["denominator"] = np.array(str(int(factors["denominator"])))
    if certificate is None:
        certificate = factors.get("certificate")
    if metadata is None:
        metadata = factors.get("metadata")
    arrays["certificate_json"] = np.array(json.dumps(certificate, default=_json_default, separators=(",", ":")))
    arrays["metadata_json"] = np.array(json.dumps(metadata, default=_json_default, separators=(",", ":")))
    with Path(path).open("wb") as stream:
        np.savez_compressed(stream, **arrays)


def load_factor_archive(path):
    """Return factor arrays with optional ['certificate'] and ['metadata']."""
    with np.load(path, allow_pickle=False) as archive:
        result = {key: archive[key].copy() for key in ("ur", "ui", "vr", "vi", "s")}
        if any(array.dtype != np.int64 for array in result.values()):
            raise TypeError("Stored factor numerators must have dtype int64")
        result["denominator"] = int(archive["denominator"].item())
        result["certificate"] = json.loads(archive["certificate_json"].item(), object_hook=_json_hook)
        result["metadata"] = json.loads(archive["metadata_json"].item(), object_hook=_json_hook)
    return result


def self_test():
    real = np.array([[3, 0], [0, 2], [0, 0]], dtype=np.int64)
    imag = np.zeros_like(real)
    certificate, factors = certify_schmidt_tail(real, imag, 1, [0, 1, 2, 3])
    assert certificate["total_error_upper"] == 0
    assert certificate["bound"][1]["tail_lower"] == 2
    assert certificate["bound"][2]["tail_lower"] == 0
    assert certificate["bound"][3]["tail_lower"] == 0
    # A non-dyadic complex phase forces nonzero factor-rounding defects.
    real = np.array([[3, 0], [0, 0], [0, 0]], dtype=np.int64)
    imag = np.array([[4, 0], [0, 2], [0, 0]], dtype=np.int64)
    certificate, factors = certify_schmidt_tail(real, imag, 2, [0, 1, 2])
    one = certificate["bound"][1]
    assert one["tail_lower"] <= 1 <= one["tail_upper"]
    assert 0 < 1 - one["tail_lower"] < F(1, 10 ** 8)
    assert matrix_fingerprint(real * 3, imag * 3, 6) == certificate["matrix_fingerprint"]
    with tempfile.TemporaryDirectory(prefix="schmidt-tail-") as directory:
        path = Path(directory) / "factor.npz"
        save_factor_archive(path, factors, certificate=certificate, metadata={"test": "complex diagonal"})
        restored = load_factor_archive(path)
        readback, _ = certify_schmidt_tail(real, imag, 2, [0, 1, 2], factors=restored)
        assert readback == certificate == restored["certificate"]
    print(json.dumps({"known_matrix_test": "passed", "complex_rounding_test": "passed",
                      "factor_archive_readback": "passed", "complex_tail_error_upper": float(certificate["total_error_upper"])}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        parser.error("Import the array API, or pass --self-test")


if __name__ == "__main__":
    main()
