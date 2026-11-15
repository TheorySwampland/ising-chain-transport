# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact finite-momentum primal-dual bounds from complex local trial vectors.

The numerical solve selects trials only. Quantization, the fixed energy
projection, the full commutator, and certificate endpoints use exact rationals.
No finite support boundary is imposed on the residuals.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import gzip
import json
from math import atan, nextafter
from pathlib import Path
import time

import numpy as np
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import LinearOperator, cg

from curvature_resolvent import (
    CHI, PREF, QINT, SCALE, RationalVector, combine, dot, index, quantize,
    transitions, word_at,
)


@dataclass
class ComplexRationalVector:
    real: RationalVector
    imag: RationalVector

    def norm_squared(self):
        return dot(self.real, self.real) + dot(self.imag, self.imag)

    def delta(self, sine, cosine):
        # A0=i[H,.], C=Q V1 Q, D=Q i V2 Q. Inputs already belong to Q.
        real = combine((F(1), self.real.a()),
                       (cosine - 1, self.real.boundary(2)),
                       (-sine, self.imag.boundary(1))).project()
        imag = combine((F(1), self.imag.a()),
                       (cosine - 1, self.imag.boundary(2)),
                       (sine, self.real.boundary(1))).project()
        return ComplexRationalVector(real, imag)


def complex_combine(*terms):
    return ComplexRationalVector(
        combine(*((coefficient, vector.real) for coefficient, vector in terms)),
        combine(*((coefficient, vector.imag) for coefficient, vector in terms)),
    )


def complex_quantize(vector, bits):
    return ComplexRationalVector(quantize(vector.real, bits),
                                 quantize(vector.imag, bits))


def real_inner(left, right):
    return dot(left.real, right.real) + dot(left.imag, right.imag)


def rational_kinematics(t, z):
    return 2 * t / (1 + t * t), (1 - t * t) / (1 + t * t), 4 * t * t * z / (1 + t * t)


def build_full_operator(span, sine, cosine):
    """Q_out delta_k Q_in, retaining all words up through span+1."""
    n, m = 3 * 4 ** (span - 1), 3 * 4 ** span
    rows, columns, values = [], [], []
    for column in range(n):
        for target, coefficient, shift in transitions(word_at(column)):
            assert shift in (-1, 0, 1)
            phase = complex(float(cosine), float(sine) * shift) if shift else 1
            rows.append(index(target))
            columns.append(column)
            values.append(coefficient * phase / SCALE)
    raw = coo_matrix((values, (rows, columns)), shape=(m, n)).tocsr()
    q = coo_matrix(([value / SCALE for value in QINT.values()],
                    ([index(word) for word in QINT], [0] * len(QINT))), shape=(m, 1)).tocsr()
    qin = q[:n]
    density_derivative = np.zeros(m, dtype=np.complex128)
    density_derivative[index(11)] = 2 * QINT[1] / SCALE * complex(1 - float(cosine), float(sine))
    assert np.linalg.norm(raw @ qin.toarray().ravel() - density_derivative) < 2e-14
    qout_projector = eye(m, format="csr") - q @ q.T / float(CHI)
    qin_projector = eye(n, format="csr") - qin @ qin.T / float(CHI)
    operator = (qout_projector @ raw @ qin_projector).tocsr()
    operator.eliminate_zeros()
    # This is the only square compression used, and only for a symmetry check.
    skew_error = operator[:n] + operator[:n].getH()
    assert np.max(np.abs(skew_error.data), initial=0) < 2e-14
    assert np.linalg.norm(operator @ qin.toarray().ravel()) < 2e-14
    return operator


def exact_certificate(t, z, primal, dual):
    sine, cosine, eta = rational_kinematics(t, z)
    u = ComplexRationalVector(RationalVector({11: 1}), RationalVector({}))
    da, db = primal.delta(sine, cosine), dual.delta(sine, cosine)
    residual = complex_combine((F(1), u), (F(-1), da))
    first = complex_combine((F(1), residual), (-eta, dual))
    second = complex_combine((F(1), db), (eta, primal))
    primitive_norm, dual_norm = primal.norm_squared(), dual.norm_squared()
    residual_norm, derivative_norm = residual.norm_squared(), db.norm_squared()
    primal_value = eta * primitive_norm + residual_norm / eta
    dual_value = 2 * real_inner(u, dual) - eta * dual_norm - derivative_norm / eta
    gap_first, gap_second = first.norm_squared() / eta, second.norm_squared() / eta
    assert primal_value - dual_value == gap_first + gap_second
    assert real_inner(da, dual) == -real_inner(primal, db)
    for vector in (primal, dual, da, db):
        for component in (vector.real, vector.imag):
            assert sum(value * component.numerator.get(word, 0)
                       for word, value in QINT.items()) == 0
    lower, upper = PREF * max(F(0), dual_value), PREF * primal_value
    return {
        "t": str(t), "z": str(z), "sin_k": str(sine), "cos_k": str(cosine),
        "eta": str(eta), "k_approx": 2 * atan(float(t)),
        "memory_lower_exact": str(lower), "memory_upper_exact": str(upper),
        "memory_lower": nextafter(float(lower), -float("inf")),
        "memory_upper": nextafter(float(upper), float("inf")),
        "memory_unclipped_gap_exact": str(PREF * (gap_first + gap_second)),
        "primal_exact": str(primal_value), "dual_exact": str(dual_value),
        "primal_norm_squared_exact": str(primitive_norm),
        "dual_norm_squared_exact": str(dual_norm),
        "residual_norm_squared_exact": str(residual_norm),
        "dual_derivative_norm_squared_exact": str(derivative_norm),
        "gap_first_exact": str(gap_first), "gap_second_exact": str(gap_second),
        "full_residual_span": max((word.bit_length() + 1) // 2
                                  for vector in (da, db)
                                  for component in (vector.real, vector.imag)
                                  for word in component.numerator),
        "primal_terms": [len(primal.real.numerator), len(primal.imag.numerator)],
        "dual_terms": [len(dual.real.numerator), len(dual.imag.numerator)],
    }


def encode_vector(vector):
    return {part: {"denominator": str(getattr(vector, part).denominator),
                   "numerator": [[word, str(value)]
                                 for word, value in sorted(getattr(vector, part).numerator.items())]}
            for part in ("real", "imag")}


def decode_vector(encoded):
    def component(part):
        return RationalVector({word: int(value) for word, value in encoded[part]["numerator"]},
                              int(encoded[part]["denominator"]))
    return ComplexRationalVector(component("real"), component("imag"))


def numerical_vector(vector, size):
    result = np.zeros(size, dtype=np.complex128)
    for coefficient, component in ((1, vector.real), (1j, vector.imag)):
        for word, value in component.numerator.items():
            result[index(word)] += coefficient * float(F(value, component.denominator))
    return result


def solve_trial(operator, eta, rhs, tolerance):
    n = operator.shape[1]
    adjoint = operator.getH()
    normal = LinearOperator((n, n), matvec=lambda v: eta * eta * v + adjoint @ (operator @ v),
                            dtype=np.complex128)
    diagonal = eta * eta + np.asarray(abs(operator).power(2).sum(axis=0)).ravel()
    preconditioner = LinearOperator((n, n), matvec=lambda v: v / diagonal, dtype=np.complex128)
    iterations = [0]
    def callback(_):
        iterations[0] += 1
    trial, status = cg(normal, rhs, M=preconditioner, rtol=tolerance, atol=1e-14,
                       maxiter=20000, callback=callback)
    return trial, {"status": int(status), "iterations": iterations[0],
                   "normal_residual": float(np.linalg.norm(normal @ trial - rhs))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--span", type=int, default=6)
    parser.add_argument("--t", nargs="+", default=["1/2", "1/4", "1/10"])
    parser.add_argument("--z", nargs="+", default=["1"])
    parser.add_argument("--bits", type=int, default=40)
    parser.add_argument("--rtol", type=float, default=2e-11)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("joint-memory-certificate.json"))
    parser.add_argument("--trial-output", type=Path)
    parser.add_argument("--verify", type=Path, help="Recompute rational certificates from a saved trial archive")
    args = parser.parse_args()
    if args.verify:
        with gzip.open(args.verify, "rt") as stream:
            archive = json.load(stream)
        for entry in archive["trial"]:
            t, z = F(entry["t"]), F(entry["z"])
            primal, dual = decode_vector(entry["primal"]), decode_vector(entry["dual"])
            row = exact_certificate(t, z, primal, dual)
            assert row == entry["certificate"]
            sine, cosine, _ = rational_kinematics(t, z)
            operator = build_full_operator(archive["span"], sine, cosine)
            for vector in (primal, dual):
                numerical = operator @ numerical_vector(vector, operator.shape[1])
                exact = numerical_vector(vector.delta(sine, cosine), operator.shape[0])
                np.testing.assert_allclose(numerical, exact, atol=2e-13, rtol=2e-12)
        print(json.dumps({"verified_certificates": len(archive["trial"]), "exact": True,
                          "full_operator_comparison": "passed"}))
        return
    if args.span < 2:
        parser.error("--span must be at least 2")
    if any(x <= 0 for x in map(F, args.t + args.z)):
        parser.error("--t and --z must be positive")
    started = time.monotonic()
    rows, saved = [], []
    for t in map(F, args.t):
        sine, cosine, _ = rational_kinematics(t, F(1))
        operator = build_full_operator(args.span, sine, cosine)
        m, n = operator.shape
        u = np.zeros(m, dtype=np.complex128)
        u[index(11)] = 1
        for z in map(F, args.z):
            _, _, eta = rational_kinematics(t, z)
            av, asolver = solve_trial(operator, float(eta), operator.getH() @ u, args.rtol)
            bv, bsolver = solve_trial(operator, float(eta), float(eta) * u[:n], args.rtol)
            a, b = complex_quantize(av, args.bits), complex_quantize(bv, args.bits)
            certificate = exact_certificate(t, z, a, b)
            row = dict(certificate)
            row.update({"primal_solver": asolver, "dual_solver": bsolver,
                        "elapsed_seconds": round(time.monotonic() - started, 3)})
            rows.append(row)
            saved.append({"t": str(t), "z": str(z), "primal": encode_vector(a),
                          "dual": encode_vector(b), "certificate": certificate})
            print(json.dumps({key: row[key] for key in ("t", "z", "eta", "memory_lower", "memory_upper",
                                                        "primal_solver", "dual_solver", "elapsed_seconds")}), flush=True)
    metadata = {"span": args.span, "input_basis_size": n, "output_basis_size": m,
                "dyadic_bits": args.bits, "chi": str(CHI), "prefactor": str(PREF),
                "scope": "Exact finite-momentum fixed-q memory enclosures; finite samples do not establish a joint limit."}
    args.output.write_text(json.dumps(dict(metadata, result=rows), indent=2) + "\n")
    trial_path = args.trial_output or args.output.with_suffix(".trial.json.gz")
    with gzip.open(trial_path, "wt") as stream:
        json.dump(dict(metadata, trial=saved), stream, separators=(",", ":"))
        stream.write("\n")


if __name__ == "__main__":
    main()
