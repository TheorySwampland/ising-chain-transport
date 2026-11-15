# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Gaussian-rational certificates for the balanced bath and one removed block.

Coordinates are transformed back by the exact balanced diagonal gauge. Then
the density e_k, source j_k, raw delta_k, and i*s*C_b correction are all rational
complex at rational t=tan(k/2). The moving density projection and full cosine
vertex are retained. This is the symmetric-density normalization 1/||e_k||²,
not the older fixed-q source/prefactor.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
import json
from math import isqrt, lcm, nextafter

from curvature_resolvent import RationalVector, combine as real_combine, dot, transitions
from current_moment import G, H, PHASE, SCALE
from tensor_operator import Gaussian


@dataclass
class ComplexRationalVector:
    real: RationalVector
    imag: RationalVector

    def norm_squared(self):
        return norm_squared(self)

    def coefficient(self, word):
        return Gaussian(F(self.real.numerator.get(word, 0), self.real.denominator),
                        F(self.imag.numerator.get(word, 0), self.imag.denominator))


def _vector(value):
    if isinstance(value, RationalVector):
        return ComplexRationalVector(value, RationalVector({}))
    if hasattr(value, "real") and hasattr(value, "imag"):
        return ComplexRationalVector(value.real, value.imag)
    raise TypeError("Require real/imag RationalVector components")


def combine(*terms):
    real, imag = [], []
    for scalar, value in terms:
        scalar, value = Gaussian.coerce(scalar), _vector(value)
        real.extend(((scalar.real, value.real), (-scalar.imag, value.imag)))
        imag.extend(((scalar.imag, value.real), (scalar.real, value.imag)))
    return ComplexRationalVector(real_combine(*real), real_combine(*imag))


def inner(left, right):
    left, right = _vector(left), _vector(right)
    return Gaussian(dot(left.real, right.real)+dot(left.imag, right.imag),
                    dot(left.real, right.imag)-dot(left.imag, right.real))


def norm_squared(value):
    result = inner(value, value)
    assert not result.imag and result.real >= 0
    return result.real


def from_coefficients(values):
    values = {word: Gaussian.coerce(value) for word, value in values.items()}
    def part(name):
        denominator = lcm(*(getattr(value, name).denominator for value in values.values())) if values else 1
        return RationalVector({word: int(getattr(value, name)*denominator)
                               for word, value in values.items() if getattr(value, name)}, denominator).clean()
    return ComplexRationalVector(part("real"), part("imag"))


def phase(t):
    t = F(t)
    return Gaussian((1-t*t)/(1+t*t), 2*t/(1+t*t))


def density(t):
    half = (Gaussian(1)+phase(t))/2
    return from_coefficients({15: 1, 1: G*half, 3: H*half})


def density_norm_squared(t):
    t = F(t)
    return 1+(G*G+H*H)/(1+t*t)


def source(t):
    return from_coefficients({14: G*phase(t), 11: -G})


def local_sources(t):
    w = phase(t)
    return [from_coefficients({49: w-1, 19: w.conjugate()-1}),
            from_coefficients({61: w-1, 31: w.conjugate()-1}),
            from_coefficients({33: 1, 18: 1}),
            from_coefficients({45: 1, 30: 1})]


def project(value, t):
    value = _vector(value)
    e = density(t)
    overlap = inner(e, value)
    if not overlap:
        return value
    return combine((F(1), value), (-overlap/density_norm_squared(t), e))


def _boundary_pair(value):
    """Unprojected first/second anchor moments; only two endpoints can shift."""
    odd, even = defaultdict(int), defaultdict(int)
    for word, coefficient in value.numerator.items():
        first, second = word & 3, (word >> 2) & 3
        if first in (1, 2):
            c = -2 if PHASE[3][first] == 1 else 2
            target = (word << 2) ^ 15
            odd[target] -= c*coefficient
            even[target] += c*coefficient
        if first == 3 and second in (1, 2):
            c = -2 if PHASE[3][second] == 1 else 2
            target = (word ^ 15) >> 2
            odd[target] += c*coefficient
            even[target] += c*coefficient
    return (RationalVector(dict(odd), value.denominator).clean(),
            RationalVector(dict(even), value.denominator).clean())


def raw_delta(value, t):
    value = _vector(value)
    w = phase(t)
    odd_r, even_r = _boundary_pair(value.real)
    odd_i, even_i = _boundary_pair(value.imag)
    return ComplexRationalVector(
        real_combine((F(1), value.real.a()), (w.real-1, even_r), (-w.imag, odd_i)),
        real_combine((F(1), value.imag.a()), (w.real-1, even_i), (w.imag, odd_r)),
    )


def removed_block(value, t):
    value = _vector(value)
    r1, r2, q1, q2 = local_sources(t)
    return combine(*[(scalar, vector)
                     for r, q in ((r1, q1), (r2, q2))
                     for scalar, vector in ((G*inner(q, value)/2, r),
                                            (-G*inner(r, value)/2, q))])


def delta(value, t, removed=False):
    value = project(value, t)
    result = project(raw_delta(value, t), t)
    if removed:
        result = combine((F(1), result), (F(-1), removed_block(value, t)))
    return result


def _word_parity(word):
    sign = 1
    while word:
        if (word & 3) == 2:
            sign = -sign
        word >>= 2
    return sign


def parity(value):
    value = _vector(value)
    def part(component):
        return RationalVector({word: _word_parity(word)*coefficient
                               for word, coefficient in component.numerator.items()}, component.denominator)
    return ComplexRationalVector(part(value.real), part(value.imag))


def vector_span(value):
    value = _vector(value)
    return max(((word.bit_length()+1)//2 for part in (value.real, value.imag)
                for word, coefficient in part.numerator.items() if coefficient), default=0)


def encode_vector(value):
    value = _vector(value)
    return {name: {"denominator": str(getattr(value, name).denominator),
                   "numerator": [[word, str(coefficient)] for word, coefficient in
                                 sorted(getattr(value, name).numerator.items()) if coefficient]}
            for name in ("real", "imag")}


def decode_vector(encoded):
    def part(name):
        return RationalVector({int(word): int(value) for word, value in encoded[name]["numerator"]},
                              int(encoded[name]["denominator"]))
    return ComplexRationalVector(part("real"), part("imag"))


def encode_scalar(value):
    value = Gaussian.coerce(value)
    return {"real": str(value.real), "imag": str(value.imag)}


def _sqrt_upper(value, digits=24):
    value = F(value)
    scale = 10**digits
    target = value.numerator*scale*scale
    root = isqrt(target//value.denominator)
    if root*root*value.denominator < target:
        root += 1
    return F(root, scale)


def kinematics(t, z):
    t, z = F(t), F(z)
    if not t or z <= 0:
        raise ValueError("Require nonzero t and positive z")
    return t, z, 4*t*t*z/(1+t*t)


def certify(t, z, a, b, removed=False):
    t, z, eta = kinematics(t, z)
    a, b = project(a, t), project(b, t)
    f, e, se = source(t), density(t), density_norm_squared(t)
    da, db = delta(a, t, removed), delta(b, t, removed)
    residual = combine((F(1), f), (F(-1), da))
    first = combine((F(1), residual), (-eta, b))
    second = combine((F(1), db), (eta, a))
    aa, bb = norm_squared(a), norm_squared(b)
    rr, dbdb = norm_squared(residual), norm_squared(db)
    primal = eta*aa+rr/eta
    dual = 2*inner(f, b).real-eta*bb-dbdb/eta
    first_squared, second_squared = norm_squared(first), norm_squared(second)
    gap = (first_squared+second_squared)/eta
    assert primal-dual == gap
    assert inner(da, b)+inner(a, db) == Gaussian()
    for value in (a, b, da, db):
        assert inner(e, value) == Gaussian()
    lower, upper = max(F(0), dual)/se, primal/se
    return {
        "t": str(t), "z": str(z), "eta": str(eta), "removed": bool(removed),
        "density_norm_squared_exact": str(se), "source_norm_squared_exact": str(norm_squared(f)),
        "normalization": "physical symmetric-density memory, factor 1/s_e(k)",
        "coordinates": "exact inverse balanced gauge; e_k and j_k retained",
        "memory_lower_exact": str(lower), "memory_upper_exact": str(upper),
        "memory_lower": 0.0 if lower == 0 else nextafter(float(lower), -float("inf")),
        "memory_upper": nextafter(float(upper), float("inf")),
        "memory_unclipped_gap_exact": str(gap/se),
        "primal_exact": str(primal), "dual_exact": str(dual), "gap_exact": str(gap),
        "first_defect_squared_exact": str(first_squared), "second_defect_squared_exact": str(second_squared),
        "primal_norm_squared_exact": str(aa), "dual_norm_squared_exact": str(bb),
        "primal_residual_squared_exact": str(rr), "dual_derivative_squared_exact": str(dbdb),
        "full_residual_span": max(vector_span(first), vector_span(second)),
        "gap_identity": True,
        "scope": "Finite-momentum symmetric-density memory for the selected original or C_b-removed bath; no fixed-q normalization substitution.",
    }


def certify_forms(t, z, sources, right_trials, removed=False, labels=None):
    """Stationary resolvent forms plus the complete residual-Gram certificate.

    For source parity signs J, H=J F†(eta-delta)^-1 F is Hermitian. The returned
    Hhat obeys -E†E/eta <= H-Hhat <= E†E/eta. No residual component is dropped.
    Entry discs for the ordinary forms have the same quadratic error radii.
    """
    t, z, eta = kinematics(t, z)
    sources = [_vector(value) for value in sources]
    trials = [project(value, t) for value in right_trials]
    if len(sources) != len(trials):
        raise ValueError("One resolvent trial is required per source")
    signs = []
    for value in sources:
        assert inner(density(t), value) == Gaussian()
        values = {_word_parity(word) for part in (value.real, value.imag)
                  for word, coefficient in part.numerator.items() if coefficient}
        if len(values) != 1:
            raise ValueError("Each source must have definite nonzero Y parity")
        signs.append(values.pop())
    residuals = [combine((F(1), f), (-eta, x), (F(1), delta(x, t, removed)))
                 for f, x in zip(sources, trials)]
    adjoint_trials = [combine((F(sign), parity(x))) for sign, x in zip(signs, trials)]
    norm = [norm_squared(value) for value in residuals]
    size = len(sources)
    centers = [[inner(sources[i], trials[j])+inner(adjoint_trials[i], residuals[j])
                for j in range(size)] for i in range(size)]
    hermitian = [[signs[i]*centers[i][j] for j in range(size)] for i in range(size)]
    gram = [[inner(residuals[i], residuals[j]) for j in range(size)] for i in range(size)]
    for i in range(size):
        for j in range(size):
            assert hermitian[i][j] == hermitian[j][i].conjugate()
            assert gram[i][j] == gram[j][i].conjugate()
    radii = [[(norm[i] if i == j else _sqrt_upper(norm[i]*norm[j]))/eta
              for j in range(size)] for i in range(size)]
    return {
        "t": str(t), "z": str(z), "eta": str(eta), "removed": bool(removed),
        "labels": list(labels) if labels is not None else [f"f{i}" for i in range(size)],
        "source_parity": signs,
        "centers": [[encode_scalar(value) for value in row] for row in centers],
        "radii_upper_exact": [[str(value) for value in row] for row in radii],
        "hermitian_stationary": [[encode_scalar(value) for value in row] for row in hermitian],
        "residual_gram": [[encode_scalar(value) for value in row] for row in gram],
        "loewner_error_gram_over_eta": [[encode_scalar(value/eta) for value in row] for row in gram],
        "residual_norm_squared_exact": list(map(str, norm)),
        "source_gram": [[encode_scalar(inner(left, right)) for right in sources] for left in sources],
        "residual_span": [vector_span(value) for value in residuals],
        "scope": "Stationary full-space resolvent forms and one joint Hermitian Loewner enclosure; entry radii are rigorous rational upper bounds.",
    }


def check():
    t, z = F(1, 2), F(1)
    w = phase(t)
    assert norm_squared(density(t)) == density_norm_squared(t)
    assert norm_squared(combine((1, raw_delta(density(t), t)), (1-w.conjugate(), source(t)))) == 0
    assert norm_squared(removed_block(density(t), t)) == 0
    # Focused validation of the new unprojected boundary implementation at the
    # selected momentum, including contractions, extensions, and complex input.
    value = from_coefficients({1: Gaussian(F(1, 3), F(2, 7)),
                               7: Gaussian(F(-2, 5), F(1, 11)),
                               30: Gaussian(F(1, 13), F(-3, 17)),
                               49: Gaussian(F(2, 19), F(1, 23))})
    expected = {}
    for word in set(value.real.numerator) | set(value.imag.numerator):
        coefficient = value.coefficient(word)
        for target, raw, shift in transitions(word):
            multiplier = w if shift == 1 else w.conjugate() if shift == -1 else Gaussian(1)
            expected[target] = expected.get(target, Gaussian()) + F(raw, SCALE)*multiplier*coefficient
    assert norm_squared(combine((1, raw_delta(value, t)), (-1, from_coefficients(expected)))) == 0
    a, b = project(value, t), project(combine((Gaussian(F(2, 3), F(1, 5)), value), (F(1, 7), source(t))), t)
    for removed in (False, True):
        certify(t, z, a, b, removed)
        assert norm_squared(combine((1, delta(parity(a), t, removed)),
                                    (1, parity(delta(a, t, removed))))) == 0
        fs = local_sources(t)+[source(t)]
        certify_forms(t, z, fs, [combine((F(i+1, 7), a)) for i in range(5)], removed,
                      labels=["r1", "r2", "q1", "q2", "j"])
    return {"rational_gauge_continuity": True, "raw_boundary_action": True,
            "both_bath_gaps": True, "parity_hermitian_stationary_matrix": True,
            "density_norm_squared_exact": str(density_norm_squared(t))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check:
        parser.error("Use --check or import the exact certificate API")
    print(json.dumps(check(), indent=2))


if __name__ == "__main__":
    main()
