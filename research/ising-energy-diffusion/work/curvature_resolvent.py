# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Finite-support curvature approximants with exact full-generator residuals.

Numerical solves choose trial vectors only. Trial vectors are rounded to a
fixed dyadic grid, projected away from energy exactly, and all residuals and
reported enclosures are then evaluated with integer/rational arithmetic.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
import json
from math import gcd, isqrt, lcm, nextafter
from pathlib import Path
import time

import numpy as np
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import gmres

from current_moment import G, H, PHASE, SCALE, commutator


QINT = {15: 2000, 1: 2800, 3: 1809}
QNORM = sum(x * x for x in QINT.values())
CHI = F(QNORM, SCALE * SCALE)
PREF = 4 * G * G / CHI


def transitions(word):
    """Yield (target, integer i[2000H,.] coefficient, anchor displacement)."""
    length = (word.bit_length() + 1) // 2
    for site in range(length):
        local = (word >> (2 * site)) & 3
        for p, coupling in ((1, 2800), (3, 1809)):
            phase = PHASE[p][local]
            if phase & 1:
                yield word ^ (p << (2 * site)), (-2 if phase == 1 else 2) * coupling, 0
    for site in range(-1, length):
        shifted = word << 2 if site == -1 else word
        anchor = -1 if site == -1 else 0
        pos = max(site, 0)
        a = (shifted >> (2 * pos)) & 3
        b = (shifted >> (2 * (pos + 1))) & 3
        phase = (PHASE[3][a] + PHASE[3][b]) % 4
        if phase & 1:
            target = shifted ^ (15 << (2 * pos))
            while not target & 3:
                target >>= 2
                anchor += 1
            yield target, (-2 if phase == 1 else 2) * SCALE, anchor


def index(word):
    return 3 * (word >> 2) + (word & 3) - 1


def word_at(i):
    return 4 * (i // 3) + i % 3 + 1


def build_matrix(span):
    n = 3 * 4 ** (span - 1)
    rows, columns, values, first, second = [], [], [], [], []
    for column in range(n):
        for target, coefficient, shift in transitions(word_at(column)):
            row = index(target)
            if row < n:
                rows.append(row)
                columns.append(column)
                values.append(coefficient / SCALE)
                first.append(shift * coefficient / SCALE)
                second.append(shift * shift * coefficient / SCALE)
    def sparse(data):
        result = coo_matrix((data, (rows, columns)), shape=(n, n)).tocsr()
        result.eliminate_zeros()
        return result
    a, c, d = map(sparse, (values, first, second))
    assert (a + a.T).nnz == 0
    assert (c - c.T).nnz == 0
    assert (d + d.T).nnz == 0
    q = np.zeros(n)
    for word, value in QINT.items():
        q[index(word)] = value / SCALE
    assert np.linalg.norm(a @ q) < 1e-12
    parity = np.ones(n)
    for i in range(n):
        word = word_at(i)
        while word:
            if word & 3 == 2:
                parity[i] *= -1
            word >>= 2
    return a, c, d, q, parity


@dataclass
class RationalVector:
    numerator: dict[int, int]
    denominator: int = 1

    def clean(self):
        self.numerator = {w: v for w, v in self.numerator.items() if v}
        divisor = self.denominator
        for value in self.numerator.values():
            divisor = gcd(divisor, value)
            if divisor == 1:
                break
        if divisor > 1:
            self.numerator = {w: v // divisor for w, v in self.numerator.items()}
            self.denominator //= divisor
        return self

    def project(self):
        overlap = sum(value * self.numerator.get(word, 0) for word, value in QINT.items())
        result = {w: QNORM * v for w, v in self.numerator.items()}
        for word, value in QINT.items():
            result[word] = result.get(word, 0) - value * overlap
        return RationalVector(result, self.denominator * QNORM).clean()

    def a(self):
        return RationalVector(commutator(self.numerator), self.denominator * SCALE).clean()

    def boundary(self, power):
        result = defaultdict(int)
        for word, value in self.numerator.items():
            for target, coefficient, shift in transitions(word):
                if shift:
                    result[target] += value * (coefficient // SCALE) * shift ** power
        return RationalVector(dict(result), self.denominator).project()

    def minus_parity(self):
        result = {}
        for word, value in self.numerator.items():
            probe, sign = word, -1
            while probe:
                if probe & 3 == 2:
                    sign *= -1
                probe >>= 2
            result[word] = sign * value
        return RationalVector(result, self.denominator)

    def norm_upper(self):
        squared = sum(value * value for value in self.numerator.values())
        # Ceiling of sqrt(squared) at 10^-24, divided by the exact denominator.
        precision = 10 ** 24
        scaled = squared * precision * precision
        root = isqrt(scaled)
        if root * root < scaled:
            root += 1
        return F(root, self.denominator * precision)


def combine(*terms):
    denominator = lcm(*(coefficient.denominator * vector.denominator for coefficient, vector in terms))
    result = defaultdict(int)
    for coefficient, vector in terms:
        multiplier = coefficient.numerator * (denominator // (coefficient.denominator * vector.denominator))
        for word, value in vector.numerator.items():
            result[word] += multiplier * value
    return RationalVector(dict(result), denominator).clean()


def dot(left, right):
    value = sum(v * right.numerator.get(w, 0) for w, v in left.numerator.items())
    return F(value, left.denominator * right.denominator)


def quantize(vector, bits):
    denominator = 2 ** bits
    numerator = {word_at(i): int(round(float(value) * denominator))
                 for i, value in enumerate(vector) if abs(value) >= 0.5 / denominator}
    return RationalVector(numerator, denominator).project()


def tdot(left, right):
    return -dot(left, right.minus_parity())


def enclose(eta, y, z, p):
    u = RationalVector({11: 1})
    cy, dy = y.boundary(1), y.boundary(2)
    residual_y = combine((eta, y), (F(-1), y.a()), (F(-1), u))
    residual_z = combine((eta, z), (F(-1), z.a()), (F(-1), cy))
    ey = residual_y.norm_upper() / eta
    ez = (2 * ey + residual_z.norm_upper()) / eta
    ny, nz = y.norm_upper(), z.norm_upper()
    x = y.minus_parity()
    double = -PREF * dot(x, z.boundary(1))
    cosine = -PREF * dot(x, dy) / 2
    center = double + cosine
    error = PREF * (2 * ey * nz + 2 * ny * ez + 2 * ey * ez + 2 * ey * ny + ey * ey)
    kz = combine((eta, z), (F(-1), z.a()))
    residual_p = combine((eta, p), (F(-1), p.a()), (F(1), z.boundary(1)), (F(1, 2), dy))
    ry, rz, rp = residual_y.norm_upper(), residual_z.norm_upper(), residual_p.norm_upper()
    ep = (2 * ez + ey + rp) / eta
    stationary = PREF * (tdot(z, kz) - 2 * tdot(z, cy) + tdot(y, dy) / 2 + 2 * tdot(p, residual_y))
    stationary_error = PREF * (2 * ez * ey + ez * rz + ey * ey + 2 * ep * ry)
    lower = max(center - error, stationary - stationary_error)
    upper = min(center + error, stationary + stationary_error)
    assert lower <= upper
    m_center, m_error = PREF * dot(u, y), PREF * ey
    return {
        "eta": str(eta), "memory_center": float(m_center),
        "memory_lower_exact": str(m_center - m_error), "memory_upper_exact": str(m_center + m_error),
        "curvature_center_exact": str(center), "curvature_error_upper_exact": str(error),
        "stationary_center_exact": str(stationary), "stationary_error_upper_exact": str(stationary_error),
        "curvature_lower_exact": str(lower), "curvature_upper_exact": str(upper),
        "curvature_center": float(center), "curvature_error_upper": nextafter(float(error), float("inf")),
        "stationary_error_upper": nextafter(float(stationary_error), float("inf")),
        "curvature_lower": nextafter(float(lower), float("-inf")),
        "curvature_upper": nextafter(float(upper), float("inf")),
        "double_insertion": float(double), "cosine_insertion": float(cosine),
        "residual_y_norm_upper": float(residual_y.norm_upper()),
        "residual_z_norm_upper": float(residual_z.norm_upper()),
        "residual_p_norm_upper": float(rp),
        "trial_y_terms": len(y.numerator), "trial_z_terms": len(z.numerator),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--span", type=int, default=5)
    parser.add_argument("--eta", nargs="+", default=["10", "3", "1", "0.3"])
    parser.add_argument("--bits", type=int, default=44)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.span < 2:
        parser.error("--span must be at least 2")
    started = time.monotonic()
    a, c, d, q, parity = build_matrix(args.span)
    n = a.shape[0]
    def project(v):
        return v - q * (np.dot(q, v) / float(CHI))
    u = np.zeros(n)
    u[index(11)] = 1
    rows = []
    y_previous = z_previous = p_previous = None
    for eta in map(F, args.eta):
        operator = float(eta) * eye(n, format="csr") - a
        iteration = [0]
        def callback(_):
            iteration[0] += 1
        y, status_y = gmres(operator, u, x0=y_previous, rtol=2e-11, atol=1e-13,
                            restart=80, maxiter=200, callback=callback, callback_type="pr_norm")
        y = project(y)
        w = project(c @ y)
        z, status_z = gmres(operator, w, x0=z_previous, rtol=2e-11, atol=1e-13,
                            restart=80, maxiter=200, callback=callback, callback_type="pr_norm")
        z = project(z)
        p_rhs = project(-c @ z - d @ y / 2)
        p, status_p = gmres(operator, p_rhs, x0=p_previous, rtol=2e-11, atol=1e-13,
                            restart=80, maxiter=200, callback=callback, callback_type="pr_norm")
        p = project(p)
        row = enclose(eta, quantize(y, args.bits), quantize(z, args.bits), quantize(p, args.bits))
        row.update({"solver_status_y": int(status_y), "solver_status_z": int(status_z),
                    "solver_status_p": int(status_p),
                    "gmres_iterations": iteration[0], "elapsed_seconds": round(time.monotonic() - started, 3),
                    "linear_coefficient_check": float(np.dot(-parity * y, c @ y))})
        rows.append(row)
        y_previous, z_previous, p_previous = y, z, p
        print(json.dumps({k: row[k] for k in ("eta", "curvature_center", "double_insertion", "cosine_insertion", "stationary_error_upper", "curvature_lower", "curvature_upper", "gmres_iterations", "elapsed_seconds")}), flush=True)
    output = {"span": args.span, "basis_size": n, "dyadic_bits": args.bits, "chi": str(CHI),
              "prefactor": str(PREF), "result": rows,
              "scope": "Exact rational residual enclosures at positive eta; no hydrodynamic limit inferred."}
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
