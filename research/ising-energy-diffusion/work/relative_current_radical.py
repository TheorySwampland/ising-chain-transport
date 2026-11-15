# /// script
# dependencies = []
# ///
"""Exact half-line relative-current projection in Q(sqrt(chi)).

Input overlaps d_i=<D_(i+4),z> must contain their entire finite support.
The explicit Dirichlet Green kernel is used, not an inverse of a finite Gram
section. Every coefficient beyond the input support is retained by its exact
alternating geometric tail. All inputs in the selected archives are real.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache, total_ordering
import json
from math import isqrt, nextafter

from current_moment import G, H


CHI = 1 + G * G + H * H


@lru_cache(maxsize=None)
def sqrt_chi_interval(digits: int = 40) -> tuple[F, F]:
    if not isinstance(digits, int) or digits < 1:
        raise ValueError("digits must be a positive integer")
    scale = 10**digits
    target = CHI.numerator * scale * scale
    root = isqrt(target // CHI.denominator)
    lower = F(root, scale)
    upper = lower if root * root * CHI.denominator == target else F(root + 1, scale)
    assert lower * lower <= CHI <= upper * upper
    return lower, upper


@total_ordering
@dataclass(frozen=True, eq=False)
class QChi:
    """The real algebraic number a+b*sqrt(CHI), with exact ordering."""

    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    @staticmethod
    def coerce(value):
        return value if isinstance(value, QChi) else QChi(F(value))

    def __add__(self, other):
        other = self.coerce(other)
        return QChi(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return QChi(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        other = self.coerce(other)
        return QChi(self.a * other.a + CHI * self.b * other.b,
                    self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        norm = other.a * other.a - CHI * other.b * other.b
        if not norm:
            raise ZeroDivisionError
        return self * QChi(other.a / norm, -other.b / norm)

    def __rtruediv__(self, other):
        return self.coerce(other) / self

    def __pow__(self, power: int):
        if not isinstance(power, int):
            raise TypeError("Only integer powers are supported")
        if power < 0:
            return (1 / self) ** (-power)
        result, base = QChi(1), self
        while power:
            if power & 1:
                result *= base
            base *= base
            power >>= 1
        return result

    def sign(self):
        sign_a = (self.a > 0) - (self.a < 0)
        sign_b = (self.b > 0) - (self.b < 0)
        if not sign_b:
            return sign_a
        if not sign_a:
            return sign_b
        if sign_a == sign_b:
            return sign_a
        difference = self.a * self.a - CHI * self.b * self.b
        return sign_a * ((difference > 0) - (difference < 0))

    def __bool__(self):
        return bool(self.a or self.b)

    def __eq__(self, other):
        try:
            other = self.coerce(other)
        except (TypeError, ValueError):
            return NotImplemented
        return self.a == other.a and self.b == other.b

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def interval(self, digits: int = 40):
        lower, upper = sqrt_chi_interval(digits)
        if self.b >= 0:
            return self.a + self.b * lower, self.a + self.b * upper
        return self.a + self.b * upper, self.a + self.b * lower


SQRT_CHI = QChi(0, 1)
Q = (SQRT_CHI - 1) / (SQRT_CHI + 1)
assert 0 < Q < 1


def _float_outward(value: F, upward: bool):
    if not value:
        return 0.0
    try:
        return nextafter(float(value), float("inf") if upward else -float("inf"))
    except OverflowError:
        return None


def pack_field(value, digits: int = 40, *, nonnegative=False) -> dict:
    value = QChi.coerce(value)
    lower, upper = value.interval(digits)
    if nonnegative:
        assert value >= 0
        lower = max(F(0), lower)
    return {"exact": {"a": str(value.a), "b": str(value.b)},
            "lower_rational": str(lower), "upper_rational": str(upper),
            "lower": _float_outward(lower, False), "upper": _float_outward(upper, True)}


def unpack_field(packed: dict) -> QChi:
    exact = packed.get("exact", packed)
    return QChi(F(exact["a"]), F(exact["b"]))


def _rational_sqrt_interval(value: F, digits: int) -> tuple[F, F]:
    if value < 0:
        raise ValueError("Cannot take the square root of a negative scalar")
    scale = 10**digits
    target = value.numerator * scale * scale
    root = isqrt(target // value.denominator)
    lower = F(root, scale)
    upper = lower if root * root * value.denominator == target else F(root + 1, scale)
    return lower, upper


def sqrt_interval(value, digits: int = 40) -> tuple[F, F]:
    value = QChi.coerce(value)
    if value < 0:
        raise ValueError("Cannot take the square root of a negative algebraic scalar")
    lower, upper = value.interval(digits)
    return (_rational_sqrt_interval(max(F(0), lower), digits)[0],
            _rational_sqrt_interval(max(F(0), upper), digits)[1])


def _sum_sqrt_square_interval(values, digits=40):
    bounds = [sqrt_interval(value, digits) for value in values]
    return sum((a for a, _ in bounds), F(0))**2, sum((b for _, b in bounds), F(0))**2


def pack_interval(lower: F, upper: F) -> dict:
    assert lower <= upper
    return {"lower_rational": str(lower), "upper_rational": str(upper),
            "lower": _float_outward(lower, False), "upper": _float_outward(upper, True)}


def channel_coefficients(overlaps):
    """Return the exact finite prefix; all later entries follow its tail."""
    d = [QChi.coerce(value) for value in overlaps]
    while d and d[-1] == 0:
        d.pop()
    m = len(d)-1
    coefficient = [sum((value * ((-Q)**abs(i-j) - (-Q)**(i+j+2))
                        for j, value in enumerate(d)), QChi()) / (4*G*G*SQRT_CHI)
                   for i in range(m+1)]
    return d, coefficient


def channel_inner(left, right):
    """Exact left^T G_tail^-1 right, including unequal finite supports."""
    left = [QChi.coerce(value) for value in left]
    _, coefficient = channel_coefficients(right)
    if not coefficient:
        return QChi()
    m = len(coefficient)-1
    return sum((value * (coefficient[i] if i <= m else (-Q)**(i-m)*coefficient[-1])
                for i, value in enumerate(left)), QChi())


def solve_linear(matrix, rhs):
    """Exact range test and one solution over Q(sqrt(chi)); free entries zero."""
    rows = [[QChi.coerce(value) for value in row] for row in matrix]
    right = [QChi.coerce(value) for value in rhs]
    nrow, ncol = len(rows), len(rows[0]) if rows else 0
    if len(right) != nrow or any(len(row) != ncol for row in rows):
        raise ValueError("Inconsistent matrix dimensions")
    augmented = [row + [value] for row, value in zip(rows, right)]
    pivots, active = [], 0
    for column in range(ncol):
        pivot = next((i for i in range(active, nrow) if augmented[i][column]), None)
        if pivot is None:
            continue
        augmented[active], augmented[pivot] = augmented[pivot], augmented[active]
        divisor = augmented[active][column]
        augmented[active] = [value/divisor for value in augmented[active]]
        for i in range(nrow):
            if i != active and augmented[i][column]:
                coefficient = augmented[i][column]
                augmented[i] = [a-coefficient*b for a, b in zip(augmented[i], augmented[active])]
        pivots.append(column)
        active += 1
        if active == nrow:
            break
    if any(not any(row[:-1]) and row[-1] for row in augmented):
        raise ValueError("Right-hand side lies outside the exact matrix range")
    solution = [QChi()] * ncol
    for i, column in enumerate(pivots):
        solution[column] = augmented[i][-1]
    for row, value in zip(rows, right):
        assert sum((a*b for a, b in zip(row, solution)), QChi()) == value
    free = [j for j in range(ncol) if j not in pivots]
    nullspace = []
    for column in free:
        vector = [QChi()] * ncol
        vector[column] = QChi(1)
        for i, pivot in enumerate(pivots):
            vector[pivot] = -augmented[i][column]
        nullspace.append(vector)
    return solution, {"rank": len(pivots), "nullity": len(free),
                      "pivot_column": pivots, "free_column": free, "nullspace": nullspace}


def project_channel(overlaps, *, digits: int = 40) -> dict:
    """Project onto the closed infinite channel using its exact Green kernel.

    The zero extension of the supplied rational overlap list is part of the
    input assertion (in the application it follows from the source's support).
    Coefficients f and cumulative F retain their entire geometric tails.
    """
    overlaps = list(overlaps)
    supplied_length = len(overlaps)
    d, coefficient = channel_coefficients(overlaps)
    m = len(d) - 1
    last = coefficient[-1] if coefficient else QChi()
    tail_l1 = abs(last) * Q / (1 - Q)
    l1 = sum((abs(value) for value in coefficient), QChi()) + tail_l1
    cumulative = [QChi()] * len(coefficient)
    if coefficient:
        cumulative[-1] = last / (1 + Q)
        for i in range(m - 1, -1, -1):
            cumulative[i] = coefficient[i] + cumulative[i+1]
    sigma = cumulative[0] if cumulative else QChi()
    tail_cumulative_l2 = ((last / (1 + Q))**2 * Q*Q / (1 - Q*Q))
    cumulative_l2 = sum((value * value for value in cumulative), QChi()) + tail_cumulative_l2
    norm = sum((value * coefficient[i] for i, value in enumerate(d)), QChi())
    assert norm >= 0 and l1 >= 0 and cumulative_l2 >= 0
    assert norm <= sum((value*value for value in d), F(0)) / (4 * G * G)

    # Exact boundary and homogeneous-tail residuals prove this is the half-line
    # inverse, with f_-1=0. G>=4g² makes that ell² solution unique.
    diagonal, off_diagonal = 2 * G*G * (CHI+1), G*G * (CHI-1)
    def value_at(i):
        if i < 0 or not coefficient:
            return QChi()
        return coefficient[i] if i <= m else (-Q)**(i-m) * last
    for i in range(m + 2):
        rhs = d[i] if i <= m else QChi()
        assert off_diagonal * value_at(i-1) + diagonal * value_at(i) + off_diagonal * value_at(i+1) == rhs
    if cumulative:
        for i in range(m):
            assert cumulative[i] - cumulative[i+1] == coefficient[i]
        assert cumulative[-1] - (-Q) * cumulative[-1] == coefficient[-1]

    return {
        "field": "a + b*sqrt(chi)", "chi_exact": str(CHI), "g_exact": str(G),
        "sqrt_chi_interval": pack_interval(*sqrt_chi_interval(digits)),
        "physical_first_separation": 4, "supplied_overlap_count": supplied_length,
        "last_nonzero_overlap_index": m,
        "overlaps_exact": [str(value.a) for value in d] if all(not value.b for value in d) else None,
        "overlaps_qchi_exact": [{"a": str(value.a), "b": str(value.b)} for value in d],
        "q": pack_field(Q, digits, nonnegative=True),
        "projection_norm_squared": pack_field(norm, digits, nonnegative=True),
        "coefficient_l1_norm": pack_field(l1, digits, nonnegative=True),
        "coefficient_sum": pack_field(sigma, digits),
        "cumulative_l2_norm_squared": pack_field(cumulative_l2, digits, nonnegative=True),
        "coefficient_prefix": [pack_field(value, digits) for value in coefficient],
        "cumulative_prefix": [pack_field(value, digits) for value in cumulative],
        "tail": {
            "start_index": m+1 if m >= 0 else 0,
            "ratio": pack_field(-Q, digits),
            "coefficient_at_start": pack_field(-Q * last, digits),
            "coefficient_l1_after_prefix": pack_field(tail_l1, digits, nonnegative=True),
            "cumulative_at_start": pack_field(-Q * last / (1+Q), digits),
            "cumulative_l2_after_prefix": pack_field(tail_cumulative_l2, digits, nonnegative=True),
        },
        "exact_half_line_recurrence": True,
        "scope": "Infinite half-line projection; intervals enclose algebraic scalars, not Abel responses.",
    }


def project_completed_channel(d_contact, d_tail, gram_contact, contact_tail, *, digits: int = 40):
    """Four contact directions plus the infinite tail, with an exact Schur solve.

    gram_contact is the physical D0..D3 Gram matrix. contact_tail[i][j] is
    <D_i,D_(j+4)> and must include its full finite support. A singular Schur
    complement is handled by an exact range test and free-coordinate choice;
    no numerical tolerance or finite tail inverse is used.
    """
    dc = [QChi.coerce(value) for value in d_contact]
    dt = [QChi.coerce(value) for value in d_tail]
    gcc = [[QChi.coerce(value) for value in row] for row in gram_contact]
    coupling = [[QChi.coerce(value) for value in row] for row in contact_tail]
    size = len(dc)
    if size != 4 or len(gcc) != size or any(len(row) != size for row in gcc) or len(coupling) != size:
        raise ValueError("The completed channel requires four contact directions")
    assert all(gcc[i][j] == gcc[j][i] for i in range(size) for j in range(size))
    schur = [[gcc[i][j]-channel_inner(coupling[i], coupling[j]) for j in range(size)]
             for i in range(size)]
    effective = [dc[i]-channel_inner(coupling[i], dt) for i in range(size)]
    contact, info = solve_linear(schur, effective)
    tail_size = max([len(dt)] + [len(row) for row in coupling])
    forcing = [(dt[j] if j < len(dt) else QChi())
               - sum((row[j]*contact[i] for i, row in enumerate(coupling) if j < len(row)), QChi())
               for j in range(tail_size)]
    tail = project_channel(forcing, digits=digits)
    separate_norm = channel_inner(dt, dt)
    increase = sum((a*b for a, b in zip(effective, contact)), QChi())
    norm = separate_norm + increase
    assert increase >= 0 and norm >= 0
    # Contact block equations and the alternative d^T coefficient expression.
    for i in range(size):
        assert sum((gcc[i][j]*contact[j] for j in range(size)), QChi()) + channel_inner(coupling[i], forcing) == dc[i]
    assert norm == sum((a*b for a, b in zip(dc, contact)), QChi()) + channel_inner(dt, forcing)
    return {
        "chi_exact": str(CHI), "projection_norm_squared": pack_field(norm, digits, nonnegative=True),
        "separated_projection_norm_squared": pack_field(separate_norm, digits, nonnegative=True),
        "contact_projection_increase": pack_field(increase, digits, nonnegative=True),
        "contact_coefficient": [pack_field(value, digits) for value in contact],
        "schur_matrix": [[pack_field(value, digits) for value in row] for row in schur],
        "schur_rhs": [pack_field(value, digits) for value in effective],
        "schur_rank": info["rank"], "schur_nullity": info["nullity"],
        "schur_pivot_column": info["pivot_column"], "schur_free_column": info["free_column"],
        "schur_nullspace": [[pack_field(value, digits) for value in row] for row in info["nullspace"]],
        "tail": tail,
        "scope": "Projection onto D_r for every r>=0; exact four-contact Schur correction to the infinite tail.",
    }


def decompose_source(overlaps, source_norm_squared, contact_overlap, eta, rho, *,
                     a3_norm_squared=None, digits: int = 40) -> dict:
    """Certify contact/channel/remainder norms and weighted Abel upper bounds.

    v=XY+YX has norm²=2 and is orthogonal to every D_r. Dynamic cross terms are
    retained through the Abel triangle. The channel versus its full orthogonal
    complement also supplies a tighter valid two-part triangle.
    """
    source_norm_squared, contact_overlap = F(source_norm_squared), F(contact_overlap)
    eta, rho = F(eta), F(rho)
    if source_norm_squared < 0 or min(eta, rho) <= 0:
        raise ValueError("Require a nonnegative norm² and positive frequencies")
    channel = project_channel(overlaps, digits=digits)
    projection = unpack_field(channel["projection_norm_squared"])
    l1 = unpack_field(channel["coefficient_l1_norm"])
    sigma = unpack_field(channel["coefficient_sum"])
    cumulative_l2 = unpack_field(channel["cumulative_l2_norm_squared"])
    contact_norm = contact_overlap * contact_overlap / 2
    remainder = QChi(source_norm_squared - contact_norm) - projection
    assert remainder >= 0, "Static data are inconsistent with orthogonal projection"
    complement = QChi(source_norm_squared) - projection
    uniform_channel = eta * (2 * abs(G) * CHI * SQRT_CHI) * l1*l1
    contact_bound, remainder_bound = QChi(eta * contact_norm / rho), eta * remainder / rho
    complement_bound = eta * complement / rho
    channel_upper = uniform_channel.interval(digits)[1]
    primitive = None
    if a3_norm_squared is not None:
        a3_norm_squared = F(a3_norm_squared)
        if a3_norm_squared < 0:
            raise ValueError("A3 norm² must be nonnegative")
        lo, hi = _sum_sqrt_square_interval((sigma*sigma*a3_norm_squared,
                                          CHI*CHI*cumulative_l2), digits)
        primitive = {"a3_norm_squared_exact": str(a3_norm_squared),
                     "primitive_norm_squared_bound": pack_interval(lo, hi),
                     "eta_channel_abel_bound": pack_interval(eta*rho*lo, eta*rho*hi)}
        channel_upper = min(channel_upper, eta * rho * hi)
    channel_upper = max(F(0), channel_upper)
    two_upper = _sum_sqrt_square_interval((QChi(channel_upper), complement_bound), digits)[1]
    three_upper = _sum_sqrt_square_interval((QChi(channel_upper), contact_bound, remainder_bound), digits)[1]
    # The two-part Hilbert complement avoids adding an unnecessary triangle
    # between contact and remainder, which have the same trivial Abel bound.
    total_upper = min(two_upper, three_upper, eta * source_norm_squared / rho)
    return {
        "channel": channel,
        "eta": str(eta), "rho": str(rho), "source_norm_squared_exact": str(source_norm_squared),
        "contact_overlap_exact": str(contact_overlap), "contact_coefficient_exact": str(contact_overlap/2),
        "contact_norm_squared_exact": str(contact_norm),
        "orthogonal_remainder_norm_squared": pack_field(remainder, digits, nonnegative=True),
        "channel_complement_norm_squared": pack_field(complement, digits, nonnegative=True),
        "eta_channel_uniform_abel_bound": pack_field(uniform_channel, digits, nonnegative=True),
        "channel_primitive_bound": primitive,
        "eta_channel_abel_upper_rational": str(channel_upper),
        "eta_contact_abel_bound_exact": str(eta * contact_norm / rho),
        "eta_remainder_abel_bound": pack_field(remainder_bound, digits, nonnegative=True),
        "eta_complement_abel_bound": pack_field(complement_bound, digits, nonnegative=True),
        "eta_total_two_part_triangle_upper_rational": str(two_upper),
        "eta_total_three_part_triangle_upper_rational": str(three_upper),
        "eta_total_trivial_upper_exact": str(eta * source_norm_squared / rho),
        "eta_total_abel_upper_rational": str(total_upper),
        "eta_total_abel_upper": _float_outward(total_upper, True),
        "scope": "Static orthogonal decomposition and rigorous Abel upper bounds for the selected source; no dynamic orthogonality is assumed.",
    }


def check() -> dict:
    # A finite one-coordinate coefficient f=(1,0,...) has d=Gf supported in
    # two coordinates. Its infinite inverse, norm, l1, and cumulative norm
    # are therefore known exactly, including zero tail.
    diagonal, off_diagonal = 2 * G*G * (CHI+1), G*G * (CHI-1)
    row = project_channel([diagonal, off_diagonal])
    assert unpack_field(row["projection_norm_squared"]) == diagonal
    assert unpack_field(row["coefficient_l1_norm"]) == 1
    assert unpack_field(row["coefficient_sum"]) == 1
    assert unpack_field(row["cumulative_l2_norm_squared"]) == 1
    assert not unpack_field(row["tail"]["coefficient_at_start"])
    # A one-coordinate overlap excites the actual infinite geometric tail.
    impulse = project_channel([F(1)])
    f0 = unpack_field(impulse["coefficient_prefix"][0])
    assert unpack_field(impulse["coefficient_sum"]) == f0/(1+Q)
    assert unpack_field(impulse["coefficient_l1_norm"]) == abs(f0)/(1-Q)
    assert unpack_field(impulse["cumulative_l2_norm_squared"]) == (f0/(1+Q))**2/(1-Q*Q)
    assert unpack_field(project_channel([])["projection_norm_squared"]) == 0
    # Exact ordering on either side of sqrt(chi), with an outward square root.
    lo, hi = sqrt_chi_interval()
    assert QChi(lo) <= SQRT_CHI <= QChi(hi)
    root_lo, root_hi = sqrt_interval(SQRT_CHI+1)
    assert QChi(root_lo*root_lo) <= SQRT_CHI+1 <= QChi(root_hi*root_hi)
    decomposition = decompose_source([diagonal, off_diagonal], diagonal+F(2), F(2), F(1), F(1),
                                     a3_norm_squared=F(5415184313482581,128000000000000))
    assert unpack_field(decomposition["orthogonal_remainder_norm_squared"]) == 0
    # A dependent contact plus an independent one tests exact rank/range handling.
    solution, info = solve_linear([[1, 1], [1, 1]], [2, 2])
    assert info["rank"] == 1 and info["nullity"] == 1 and solution == [QChi(2), QChi(0)]
    rejected = False
    try:
        solve_linear([[1, 1], [1, 1]], [2, 3])
    except ValueError:
        rejected = True
    assert rejected
    completed = project_completed_channel([1, 1, 0, 0], [diagonal, off_diagonal],
                                           [[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
                                           [[], [], [], []])
    assert completed["schur_rank"] == 3
    assert unpack_field(completed["projection_norm_squared"]) == diagonal + 1
    return {"finite_packet_inverse": True, "infinite_geometric_tail": True,
            "cumulative_tail": True, "exact_order_and_outward_root": True,
            "contact_decomposition": True, "singular_schur_range": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check:
        parser.error("Use --check, or import project_channel/decompose_source")
    print(json.dumps(check(), indent=2))


if __name__ == "__main__":
    main()
