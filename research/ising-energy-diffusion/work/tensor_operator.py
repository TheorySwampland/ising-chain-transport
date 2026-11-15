# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact matrix-product action on translation-anchored Pauli words.

Production operations never enumerate the 3*4**(R-1) word basis.  Cores hold
Gaussian integers with a rational denominator, and sums remain lazy.  The
optional command-line check compares the action with the existing sparse map.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import json
from pathlib import Path
import time

import numpy as np

from current_moment import G, H, PHASE, SCALE


CHI = 1 + G * G + H * H
PREF = 4 * G * G / CHI


@dataclass(frozen=True)
class Gaussian:
    real: F = F(0)
    imag: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "real", F(self.real))
        object.__setattr__(self, "imag", F(self.imag))

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Gaussian) else Gaussian(F(value))

    def __add__(self, other):
        other = self.coerce(other)
        return Gaussian(self.real + other.real, self.imag + other.imag)

    __radd__ = __add__

    def __neg__(self):
        return Gaussian(-self.real, -self.imag)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        other = self.coerce(other)
        return Gaussian(self.real * other.real - self.imag * other.imag,
                        self.real * other.imag + self.imag * other.real)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        denominator = other.real * other.real + other.imag * other.imag
        if not denominator:
            raise ZeroDivisionError
        numerator = self * other.conjugate()
        return Gaussian(numerator.real / denominator, numerator.imag / denominator)

    def conjugate(self):
        return Gaussian(self.real, -self.imag)

    def __bool__(self):
        return bool(self.real or self.imag)

    def __complex__(self):
        return complex(float(self.real), float(self.imag))


@dataclass(eq=False)
class Core:
    real: np.ndarray
    imag: np.ndarray
    denominator: int = 1

    def __post_init__(self):
        self.real = np.asarray(self.real, dtype=object)
        self.imag = np.asarray(self.imag, dtype=object)
        if (self.real.shape != self.imag.shape or self.real.ndim != 3
                or self.real.shape[1] != 4):
            raise ValueError("Core arrays must have common shape (left,4,right)")
        if not isinstance(self.denominator, (int, np.integer)):
            raise TypeError("Core denominator must be an integer")
        self.denominator = int(self.denominator)
        if self.denominator <= 0:
            raise ValueError("Core denominator must be positive")
        # Check Python integer arithmetic once at the API boundary.  In
        # particular, silently accepting float-valued cores would be unsound.
        for array in (self.real, self.imag):
            if any(not isinstance(x, (int, np.integer)) for x in array.flat):
                raise TypeError("Exact cores require integer entries")
            # Object arrays can themselves contain np.int64 scalars. Convert
            # those too, so contraction uses arbitrary-precision Python ints.
            for i, value in enumerate(array.flat):
                if not isinstance(value, int):
                    array.flat[i] = int(value)

    @classmethod
    def real_core(cls, array, denominator=1):
        array = np.asarray(array, dtype=object)
        return cls(array, np.zeros(array.shape, dtype=object), denominator)


@dataclass(eq=False)
class TT:
    cores: tuple[Core, ...]

    def __post_init__(self):
        self.cores = tuple(self.cores)
        if not self.cores or self.cores[0].real.shape[0] != 1 or self.cores[-1].real.shape[2] != 1:
            raise ValueError("TT must have nonempty open boundary cores")
        if any(a.real.shape[2] != b.real.shape[0] for a, b in zip(self.cores, self.cores[1:])):
            raise ValueError("Adjacent TT bond dimensions do not agree")

    @property
    def span(self):
        return len(self.cores)

    @property
    def ranks(self):
        return tuple(core.real.shape[2] for core in self.cores[:-1])

    @property
    def stored_entries(self):
        return sum(2 * core.real.size for core in self.cores)

    @classmethod
    def word(cls, word, span):
        if span < 1 or word < 0 or word >= 4 ** span:
            raise ValueError("Word does not fit requested span")
        cores = []
        for site in range(span):
            core = np.zeros((1, 4, 1), dtype=object)
            core[0, (word >> (2 * site)) & 3, 0] = 1
            cores.append(Core.real_core(core))
        return cls(tuple(cores))

    def pad(self, span):
        if span < self.span:
            raise ValueError("Padding cannot shorten a TT")
        if span == self.span:
            return self
        identity = TT.word(0, 1).cores[0]
        return TT(self.cores + (identity,) * (span - self.span))

    def scale(self, scalar):
        scalar = Gaussian.coerce(scalar)
        if not scalar:
            zero = np.zeros((1, 4, 1), dtype=object)
            return TTSum(((Gaussian(1), TT((Core.real_core(zero),)).pad(self.span)),))
        return TTSum(((scalar, self),))

    def word_coefficient(self, word):
        if word < 0 or word >= 4 ** self.span:
            return Gaussian()
        real, imag, denominator = np.ones(1, dtype=object), np.zeros(1, dtype=object), 1
        for site, core in enumerate(self.cores):
            p = (word >> (2 * site)) & 3
            cr, ci = core.real[:, p, :], core.imag[:, p, :]
            real, imag = real @ cr - imag @ ci, real @ ci + imag @ cr
            denominator *= core.denominator
        return Gaussian(F(int(real[0]), denominator), F(int(imag[0]), denominator))


@dataclass(eq=False)
class TTSum:
    terms: tuple[tuple[Gaussian, TT], ...]

    def __post_init__(self):
        self.terms = tuple((Gaussian.coerce(c), v) for c, v in self.terms if Gaussian.coerce(c))
        if not self.terms:
            raise ValueError("Use a zero TT term to retain the support of a zero sum")
        if len({v.span for _, v in self.terms}) != 1:
            raise ValueError("All summands must have the same padded span")

    @property
    def span(self):
        return self.terms[0][1].span

    @property
    def stored_entries(self):
        return sum(v.stored_entries for _, v in self.terms)

    def pad(self, span):
        return TTSum(tuple((c, v.pad(span)) for c, v in self.terms))

    def scale(self, scalar):
        return combine((scalar, self))

    def word_coefficient(self, word):
        return sum((c * v.word_coefficient(word) for c, v in self.terms), Gaussian())


def as_sum(vector):
    return vector if isinstance(vector, TTSum) else vector.scale(1)


def combine(*terms):
    """Form an exact lazy linear combination, padding all terms to one span."""
    if not terms:
        raise ValueError("At least one term is required to determine support")
    span = max(vector.span for _, vector in terms)
    result = []
    for scalar, vector in terms:
        scalar = Gaussian.coerce(scalar)
        for coefficient, summand in as_sum(vector).terms:
            if scalar * coefficient:
                result.append((scalar * coefficient, summand.pad(span)))
    if not result:
        zero = np.zeros((1, 4, 1), dtype=object)
        result = [(Gaussian(1), TT((Core.real_core(zero),)).pad(span))]
    return TTSum(tuple(result))


def project_anchor(vector):
    """Remove the forbidden site-zero identity component before quotienting."""
    terms = []
    for coefficient, summand in as_sum(vector).terms:
        first = summand.cores[0]
        real, imag = first.real.copy(), first.imag.copy()
        real[:, 0, :], imag[:, 0, :] = 0, 0
        terms.append((coefficient, TT((Core(real, imag, first.denominator),) + summand.cores[1:])))
    return TTSum(tuple(terms))


def density(span):
    if span < 2:
        raise ValueError("The fixed density needs support at least two")
    return combine((1, TT.word(15, span)), (G, TT.word(1, span)), (H, TT.word(3, span)))


def source(span):
    return TT.word(11, span)


def project_q(vector):
    """Fixed q projection, including projection to canonical padded words."""
    vector = project_anchor(vector.pad(max(2, vector.span)))
    overlap = vector.word_coefficient(15) + G * vector.word_coefficient(1) + H * vector.word_coefficient(3)
    return combine((1, vector), (-overlap / CHI, density(vector.span)))


def rational_phase(t):
    t = F(t)
    return Gaussian((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))


def commutator_matrix(pauli):
    """Real matrix for i[Pauli, .] in the I,X,Y,Z basis."""
    result = np.zeros((4, 4), dtype=object)
    for source_index in range(4):
        phase = PHASE[pauli][source_index]
        if phase & 1:
            result[pauli ^ source_index, source_index] = -2 if phase == 1 else 2
    return result


def anticommutator_z():
    result = np.zeros((4, 4), dtype=object)
    result[0, 3] = result[3, 0] = 2
    return result


def local_action(core, matrix):
    def apply(array):
        result = np.zeros(array.shape, dtype=object)
        for output in range(4):
            for input_index in range(4):
                if matrix[output, input_index]:
                    result[:, output, :] += matrix[output, input_index] * array[:, input_index, :]
        return result
    return Core(apply(core.real), apply(core.imag), core.denominator)


def open_commutator(vector):
    """Rank-four real MPO for i[H_open,.], with the padded right exterior."""
    identity = np.eye(4, dtype=object)
    cz, az = commutator_matrix(3), anticommutator_z()
    local = 2800 * commutator_matrix(1) + 1809 * cz
    # Finite-state paths idle -> done (onsite) or idle -> C/A -> done
    # (nearest neighbor). The bond identity is (Cz Az + Az Cz)/2.
    transitions = ((0, 0, identity), (0, 1, cz), (0, 2, az),
                   (0, 3, local), (1, 3, 1000 * az),
                   (2, 3, 1000 * cz), (3, 3, identity))
    padded = vector.pad(vector.span + 1)
    cores = []
    for site, core in enumerate(padded.cores):
        left_states = (0,) if site == 0 else (0, 1, 2, 3)
        right_states = (3,) if site == padded.span - 1 else (0, 1, 2, 3)
        rl, _, rr = core.real.shape
        shape = (len(left_states) * rl, 4, len(right_states) * rr)
        real, imag = np.zeros(shape, dtype=object), np.zeros(shape, dtype=object)
        for left, right, matrix in transitions:
            if left not in left_states or right not in right_states:
                continue
            out = local_action(core, matrix)
            li, ri = left_states.index(left) * rl, right_states.index(right) * rr
            real[li:li + rl, :, ri:ri + rr] += out.real
            imag[li:li + rl, :, ri:ri + rr] += out.imag
        denominator = core.denominator * (SCALE if site == 0 else 1)
        cores.append(Core(real, imag, denominator))
    return TT(tuple(cores))


def shift_leading_identity(vector):
    """Take output site zero = I, drop it, and append I on the right."""
    if vector.span < 2:
        raise ValueError("A canonical shift needs at least two sites")
    first, second = vector.cores[:2]
    fr, fi = first.real[:, 0, :], first.imag[:, 0, :]
    real = np.stack([fr @ second.real[:, p, :] - fi @ second.imag[:, p, :] for p in range(4)], axis=1)
    imag = np.stack([fr @ second.imag[:, p, :] + fi @ second.real[:, p, :] for p in range(4)], axis=1)
    core = Core(real, imag, first.denominator * second.denominator)
    return TT((core,) + vector.cores[2:] + TT.word(0, 1).cores)


def raw_delta(vector, t):
    """Exact anchored i[H,.]_k; output support is exactly R+1 as a space.

    Input site-zero identities are removed. The open MPO has only an anchor
    displacement +1 branch; the left exterior bond has displacement -1.
    Both are retained with the exact Gaussian-rational phase.
    """
    vector = project_anchor(vector)
    phase = rational_phase(t)
    result = []
    for coefficient, summand in vector.terms:
        opened = open_commutator(summand)
        unchanged = project_anchor(opened)
        result.extend((coefficient * c, v) for c, v in unchanged.terms)
        result.append((coefficient * phase, shift_leading_identity(opened)))
        left_core = local_action(summand.cores[0], commutator_matrix(3))
        exterior = TT(TT.word(3, 1).cores + (left_core,) + summand.cores[1:])
        result.append((coefficient * phase.conjugate(), exterior))
    return TTSum(tuple(result))


def projected_delta(vector, t):
    """Return the full Q i[H,.]_k Q action with fixed density q."""
    return project_q(raw_delta(project_q(vector), t))


def dense_coefficients(vector, *, max_span=8):
    """Test helper only: expand in the established anchored-word index order."""
    if vector.span > max_span:
        raise ValueError("Dense expansion is disabled above the test support")
    return np.array([complex(vector.word_coefficient(4 * (i // 3) + i % 3 + 1))
                     for i in range(3 * 4 ** (vector.span - 1))])


def random_tt(span, rank, seed, *, denominator=8):
    """Exact reproducible Gaussian-integer trial with rational core entries."""
    rng = np.random.default_rng(seed)
    bonds = [1] + [rank] * (span - 1) + [1]
    cores = []
    for site in range(span):
        shape = (bonds[site], 4, bonds[site + 1])
        real = rng.integers(-2, 3, size=shape).astype(object)
        imag = rng.integers(-2, 3, size=shape).astype(object)
        if site == 0:
            real[:, 0, :], imag[:, 0, :] = 0, 0
        cores.append(Core(real, imag, denominator))
    return TT(tuple(cores))


def run_check(max_span=6):
    from joint_memory_certificate import build_full_operator, rational_kinematics
    from curvature_resolvent import transitions, word_at, index

    started, records = time.monotonic(), []
    for span in range(2, max_span + 1):
        trial = random_tt(span, 2, 1729 + span)
        for t in (F(1, 2), F(1, 7), F(-2, 5)):
            sine, cosine, _ = rational_kinematics(t, F(1))
            raw = raw_delta(trial, t)
            expected = np.zeros(3 * 4 ** span, dtype=complex)
            input_dense = dense_coefficients(trial)
            for column, value in enumerate(input_dense):
                for target, coupling, shift in transitions(word_at(column)):
                    phase = complex(float(cosine), shift * float(sine)) if shift else 1
                    expected[index(target)] += coupling * phase * value / SCALE
            raw_error = float(np.max(np.abs(dense_coefficients(raw) - expected)))
            projected = projected_delta(trial, t)
            operator = build_full_operator(span, sine, cosine)
            projected_error = float(np.max(np.abs(dense_coefficients(projected) - operator @ input_dense)))
            assert raw_error < 2e-12 and projected_error < 2e-12
            assert not (projected.word_coefficient(15) + G * projected.word_coefficient(1)
                        + H * projected.word_coefficient(3))
            records.append({"span": span, "t": str(t), "raw_max_error": raw_error,
                            "projected_max_error": projected_error,
                            "output_span": projected.span,
                            "terms": len(projected.terms), "stored_entries": projected.stored_entries})
    # A large-support action verifies that production never needs word-space
    # allocation. Nonzero endpoint probes exercise both exterior directions.
    large = random_tt(64, 3, 2718)
    large_output = projected_delta(large, F(1, 17))
    assert large_output.span == 65
    all_x = sum(1 << (2 * site) for site in range(64))
    left_word = 3 | ((all_x ^ 3) << 2)
    right_word = (all_x ^ (3 << (2 * 63))) | (3 << (2 * 64))
    input_probe = large.word_coefficient(all_x)
    assert input_probe
    assert large_output.word_coefficient(left_word) == -2 * rational_phase(F(1, 17)).conjugate() * input_probe
    assert large_output.word_coefficient(right_word) == -2 * input_probe
    return {"check": records, "large_support": {"input_span": 64, "output_span": 65,
            "input_rank": 3, "maximum_output_rank": max(max(v.ranks, default=1) for _, v in large_output.terms),
            "terms": len(large_output.terms), "stored_entries": large_output.stored_entries,
            "exact_nonzero_exterior_probe": "both left and right passed",
            "dense_basis_size_avoided": str(3 * 4 ** 64)},
            "elapsed_seconds": round(time.monotonic() - started, 3),
            "scope": "Exact finite-support tensor action; no compression or diffusion limit claim."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--max-span", type=int, default=6)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.check:
        parser.error("Use --check to run the sparse-reference comparison")
    output = run_check(args.max_span)
    if args.output:
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
