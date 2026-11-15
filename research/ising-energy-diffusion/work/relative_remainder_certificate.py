# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact response certificate for a fixed algebraic source supplied by an oracle.

The source norm and all finite-vector inner products belong to Q(sqrt(chi)).
Only the two finite trial vectors are differentiated. In particular, a source
with an exact infinite geometric tail is never truncated and delta(source) is
not needed. Source construction, provenance hashes, and archive reconstruction
are owned by the caller; encode_vector/decode_vector are reexported for it.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json

from curvature_resolvent import CHI, RationalVector, combine, dot
from joint_descendant_certificate import decode_vector, encode_vector, span
from relative_current_radical import QChi, pack_field, unpack_field


def certify_remainder(eta, rho, b: RationalVector, y: RationalVector,
                      source_norm_squared, source_inner, *, digits: int = 40) -> dict:
    """Certify eta*m_w(rho) from exact ||w||² and <w,v> queries.

    source_inner takes a real RationalVector and returns exact QChi (or a
    rational scalar). It must evaluate the full fixed source, including its
    tail. Trial vectors are real because all sources in this application and
    the zero-momentum generator have real Pauli coefficients.
    """
    eta, rho = F(eta), F(rho)
    if min(eta, rho) <= 0:
        raise ValueError("eta and rho must be positive")
    # Reuse the exact archive boundary validation without changing the trials.
    encode_vector(b)
    encode_vector(y)
    norm_w = QChi.coerce(source_norm_squared)
    if norm_w < 0:
        raise ValueError("Source norm squared cannot be negative")
    db, dy = b.a(), y.a()
    b2, y2, db2, dy2 = dot(b, b), dot(y, y), dot(db, db), dot(dy, dy)
    w_db, w_y = QChi.coerce(source_inner(db)), QChi.coerce(source_inner(y))
    residual_norm = norm_w + db2 - 2 * w_db
    primal = rho * b2 + residual_norm / rho
    dual = 2 * w_y - rho * y2 - dy2 / rho

    # The first defect is not a finite vector. Its full norm is evaluated
    # against the oracle, retaining all omitted-from-trial source components.
    finite_part = combine((F(1), db), (rho, y))
    w_finite = QChi.coerce(source_inner(finite_part))
    assert w_finite == w_db + rho * w_y
    first_norm = norm_w + dot(finite_part, finite_part) - 2 * w_finite
    second = combine((F(1), dy), (rho, b))
    second_norm = QChi(dot(second, second))
    first_contribution, second_contribution = first_norm / rho, second_norm / rho
    gap = first_contribution + second_contribution
    assert dot(db, y) == -dot(b, dy)
    assert primal - dual == gap
    assert residual_norm >= 0 and first_norm >= 0 and second_norm >= 0 and primal >= 0
    lower = max(QChi(), dual)
    weighted_lower = pack_field(eta * lower, digits, nonnegative=True)
    weighted_upper = pack_field(eta * primal, digits, nonnegative=True)
    return {
        "observable": "eta*m_w(rho) for one fixed projected remainder source",
        "eta": str(eta), "rho": str(rho), "chi_exact": str(CHI),
        "source_norm_squared": pack_field(norm_w, digits, nonnegative=True),
        "primal_cost": pack_field(primal, digits, nonnegative=True),
        "dual_value": pack_field(dual, digits),
        "gap": pack_field(gap, digits, nonnegative=True),
        "weighted_primal_cost": weighted_upper,
        "weighted_dual_value": pack_field(eta * dual, digits),
        "weighted_gap": pack_field(eta * gap, digits, nonnegative=True),
        "weighted_lower_bound": weighted_lower,
        "weighted_upper_bound": weighted_upper,
        "weighted_lower_rational": weighted_lower["lower_rational"],
        "weighted_upper_rational": weighted_upper["upper_rational"],
        "weighted_lower": weighted_lower["lower"], "weighted_upper": weighted_upper["upper"],
        "primal_source_residual_norm_squared": pack_field(residual_norm, digits, nonnegative=True),
        "defect_norm_squared": {"first": pack_field(first_norm, digits, nonnegative=True),
                                "second": pack_field(second_norm, digits, nonnegative=True)},
        "gap_contribution": {"first": pack_field(first_contribution, digits, nonnegative=True),
                             "second": pack_field(second_contribution, digits, nonnegative=True)},
        "source_inner_derivative_trial": pack_field(w_db, digits),
        "source_inner_dual_trial": pack_field(w_y, digits),
        "finite_trial_norm_squared_exact": {"b": str(b2), "y": str(y2)},
        "finite_derivative_norm_squared_exact": {"delta_b": str(db2), "delta_y": str(dy2)},
        "finite_trial_terms": {"b": sum(bool(v) for v in b.numerator.values()),
                               "y": sum(bool(v) for v in y.numerator.values())},
        "finite_trial_span": {"b": span(b), "y": span(y)},
        "finite_query_span": max(span(db), span(y), span(finite_part)),
        "second_defect_span": span(second),
        "full_source_norm_used": True, "source_derivative_used": False,
        "first_defect_has_no_finite_source_cutoff": True,
        "gap_identity": True,
        "scope": "Fixed-source Abel response enclosure; no memory or canonical-descendant identification. Source provenance and exact oracle are supplied by the caller.",
    }


def check() -> dict:
    """Focused checks of the new oracle formula; no old archive is rerun."""
    from current_moment import G
    from regularized_current_pair import certify as current_certificate
    current = RationalVector({14: 1, 11: -1})
    first = RationalVector({13: -7, 7: 7, 5: 1}, 25)
    dual = RationalVector({14: 2, 11: -2}, 17)
    eta, rho = F(3, 5), F(1, 3)
    b, y = combine((G, first)), combine((G, dual))
    source = combine((G, current))
    row = certify_remainder(eta, rho, b, y, dot(source, source), lambda v: dot(source, v))
    reference = current_certificate(rho, first, dual)
    expected_primal = CHI * F(reference["upper_exact"])
    expected_dual = CHI * (F(reference["upper_exact"]) - F(reference["gap_exact"]))
    assert unpack_field(row["primal_cost"]) == expected_primal
    assert unpack_field(row["dual_value"]) == expected_dual

    # A genuinely algebraic source tests exact radical cross terms while both
    # selected trials remain rational. Its source norm is known analytically.
    radical = QChi(0, 1)
    algebraic = certify_remainder(eta, rho, first, dual, CHI * dot(current, current),
                                   lambda v: radical * dot(current, v))
    assert algebraic["gap_identity"] and algebraic["finite_query_span"] == 3
    return {"physical_source_reference": True, "algebraic_source_gap": True,
            "first_commutators_only": True, "finite_query_span": 3}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check:
        parser.error("Use --check or import certify_remainder with the exact source oracle")
    print(json.dumps(check(), indent=2))


if __name__ == "__main__":
    main()
