# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact two-output invariant/window certificates at zero momentum.

Raw q1,q2 have Gram 2I. Every reported Gram is divided by two, corresponding
to V=(q1,q2)/sqrt(2), without irrational trial coefficients. The atom matrix
obeys 0<=V*P0V<=GE and <=I. Matrices are never clipped eigenvaluewise.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from math import isqrt, nextafter, sqrt

from curvature_resolvent import RationalVector, combine, dot
from joint_descendant_certificate import _validate, encode_vector, decode_vector, span


SOURCES = [RationalVector({33: 1, 18: 1}), RationalVector({45: 1, 30: 1})]
IDENTITY = [[F(1), F(0)], [F(0), F(1)]]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def add(*matrices):
    return [[sum((matrix[i][j] for matrix in matrices), F(0)) for j in range(2)] for i in range(2)]


def scale(value, matrix):
    return [[value*entry for entry in row] for row in matrix]


def multiply(left, right):
    return [[sum((left[i][k]*right[k][j] for k in range(2)), F(0)) for j in range(2)] for i in range(2)]


def gram(left, right):
    return [[dot(a, b)/2 for b in right] for a in left]


def encoded(matrix):
    return [[str(value) for value in row] for row in matrix]


def psd(matrix):
    assert matrix == transpose(matrix)
    return (matrix[0][0] >= 0 and matrix[1][1] >= 0
            and matrix[0][0]*matrix[1][1] >= matrix[0][1]**2)


def sqrt_bounds(value, digits=30):
    value = F(value)
    assert value >= 0
    denominator = 10**digits
    numerator = value.numerator*denominator*denominator
    root = isqrt(numerator//value.denominator)
    lower = F(root, denominator)
    upper = lower if root*root*value.denominator == numerator else F(root+1, denominator)
    return lower, upper


def outward(value, up):
    return 0.0 if value == 0 else nextafter(float(value), float("inf") if up else -float("inf"))


def eigen_interval(matrix):
    assert matrix == transpose(matrix)
    trace = matrix[0][0]+matrix[1][1]
    discriminant = (matrix[0][0]-matrix[1][1])**2+4*matrix[0][1]**2
    root_lower, root_upper = sqrt_bounds(discriminant)
    lower, upper = (trace+root_lower)/2, (trace+root_upper)/2
    low_lower, low_upper = (trace-root_upper)/2, (trace-root_lower)/2
    return {"trace_exact": str(trace), "discriminant_exact": str(discriminant),
            "largest_lower_rational": str(lower), "largest_upper_rational": str(upper),
            "largest_lower": outward(lower, False), "largest_upper": outward(upper, True),
            "smallest_lower_rational": str(low_lower), "smallest_upper_rational": str(low_upper)}


def worst_direction(matrix):
    """Display only: eigenvector of the residual bound, not of the unknown atom."""
    a, b, d = float(matrix[0][0]), float(matrix[0][1]), float(matrix[1][1])
    eigenvalue = (a+d+sqrt((a-d)**2+4*b*b))/2
    candidates = [(b, eigenvalue-a), (eigenvalue-d, b)]
    vector = max(candidates, key=lambda v: v[0]*v[0]+v[1]*v[1])
    norm = sqrt(vector[0]*vector[0]+vector[1]*vector[1])
    return [value/norm for value in vector] if norm else [1.0, 0.0]


def solve_two(matrix, rhs):
    """Exact range solve for both right sides; free coordinates are zero."""
    work = [matrix[i][:]+rhs[i][:] for i in range(2)]
    pivot, active = [], 0
    for column in range(2):
        row = next((i for i in range(active, 2) if work[i][column]), None)
        if row is None:
            continue
        work[active], work[row] = work[row], work[active]
        divisor = work[active][column]
        work[active] = [value/divisor for value in work[active]]
        for i in range(2):
            if i != active:
                multiplier = work[i][column]
                work[i] = [x-multiplier*y for x, y in zip(work[i], work[active])]
        pivot.append(column)
        active += 1
        if active == 2:
            break
    assert all(any(row[:2]) or not any(row[2:]) for row in work)
    result = [[F(0), F(0)], [F(0), F(0)]]
    for i, column in enumerate(pivot):
        result[column] = work[i][2:]
    assert multiply(matrix, result) == rhs
    return result, len(pivot)


def window_bound(ga, ge, radius):
    """One matrix-Young witness, chosen by a fixed trace-balancing formula."""
    radius = F(radius)
    assert radius >= 0 and psd(ga) and psd(ge)
    ta, te = ga[0][0]+ga[1][1], ge[0][0]+ge[1][1]
    if radius == 0 or ta == 0:
        theta, matrix = F(0), ge
        theta_kind = "zero limit; radius or primitive Gram vanishes"
    elif te == 0:
        theta, matrix = None, scale(radius*radius, ga)
        theta_kind = "infinite limit; residual Gram vanishes"
    else:
        # This chooses one exact positive rational certificate parameter. It
        # neither scans frequencies nor claims optimality of that parameter.
        theta = radius*sqrt_bounds(ta/te)[1]
        matrix = add(scale(1+theta, ge), scale((1+1/theta)*radius*radius, ga))
        theta_kind = "r*upward_sqrt(trace(GA)/trace(GE)); no parameter optimization"
    eigen = eigen_interval(matrix)
    matrix_norm_upper = F(eigen["largest_upper_rational"])
    ga_upper = F(eigen_interval(ga)["largest_upper_rational"])
    ge_upper = F(eigen_interval(ge)["largest_upper_rational"])
    scalar = (sqrt_bounds(ge_upper)[1]+radius*sqrt_bounds(ga_upper)[1])**2
    upper = min(F(1), matrix_norm_upper, scalar)
    return {"radius_exact": str(radius), "theta_exact": str(theta) if theta is not None else "infinity",
            "theta_selection": theta_kind, "matrix_upper_exact": encoded(matrix),
            "matrix_largest_eigenvalue": eigen,
            "scalar_gram_envelope_upper_exact": str(scalar),
            "operator_norm_upper_rational": str(upper), "operator_norm_upper": outward(upper, True),
            "all_radius_formula": "mu([-r,r]) <= (1+theta) GE + (1+1/theta) r^2 GA for every r>=0, theta>0",
            "matrix_not_clipped": True}


def atom_bound(ga, ge, gae, radius):
    eigen = eigen_interval(ge)
    upper = min(F(1), F(eigen["largest_upper_rational"]))
    return {"GA_exact": encoded(ga), "GE_exact": encoded(ge), "GAE_exact": encoded(gae),
            "residual_gram_largest_eigenvalue": eigen,
            "atom_operator_norm_upper_rational": str(upper), "atom_operator_norm_upper": outward(upper, True),
            "worst_residual_direction_approx": worst_direction(ge),
            "direction_scope": "Coefficients in normalized q1,q2 basis; residual-bound direction, not a claimed atom eigenvector",
            "window": window_bound(ga, ge, radius)}


def certify(eta, primal_columns, dual_columns, window_radius=None):
    eta = F(eta)
    if eta <= 0 or len(primal_columns) != 2 or len(dual_columns) != 2:
        raise ValueError("Positive eta and exactly two columns per trial are required")
    radius = eta/10 if window_radius is None else F(window_radius)
    a, b = list(primal_columns), list(dual_columns)
    for value in a+b:
        _validate(value)
    da, db = [value.a() for value in a], [value.a() for value in b]
    residual = [combine((F(1), f), (F(-1), d)) for f, d in zip(SOURCES, da)]
    ga, ge, gae = gram(a, a), gram(residual, residual), gram(a, residual)
    gd, k = gram(da, da), gram(da, SOURCES)
    gaf, gad = gram(a, SOURCES), gram(a, da)
    gf, gb, gdb, fb = gram(SOURCES, SOURCES), gram(b, b), gram(db, db), gram(SOURCES, b)
    assert gf == IDENTITY and ge == add(IDENTITY, scale(-1, k), scale(-1, transpose(k)), gd)
    primal = add(scale(eta, ga), scale(1/eta, ge))
    dual = add(fb, transpose(fb), scale(-eta, gb), scale(-1/eta, gdb))
    first = [combine((F(1), e), (-eta, y)) for e, y in zip(residual, b)]
    second = [combine((F(1), dy), (eta, x)) for dy, x in zip(db, a)]
    first_gram, second_gram = gram(first, first), gram(second, second)
    gap = scale(1/eta, add(first_gram, second_gram))
    assert add(primal, scale(-1, dual)) == gap
    assert psd(ga) and psd(ge) and psd(gd) and psd(gap)
    for i in range(2):
        for j in range(2):
            assert dot(da[i], b[j]) == -dot(a[i], db[j])
    full_span = max(span(value) for value in first+second)
    del first, second

    # Retune only within the two selected primitive columns. No new derivative
    # or source solve is needed; exact GD*T=K gives the residual projection.
    retune, rank = solve_two(gd, k)
    ga_star = multiply(transpose(retune), multiply(ga, retune))
    ge_star = add(IDENTITY, scale(-1, multiply(transpose(k), retune)))
    gae_star = multiply(transpose(retune), add(gaf, scale(-1, multiply(gad, retune))))
    improvement = add(ge, scale(-1, ge_star))
    change = add(IDENTITY, scale(-1, retune))
    assert improvement == multiply(transpose(change), multiply(gd, change))
    assert psd(ga_star) and psd(ge_star) and psd(improvement)
    original, retuned = atom_bound(ga, ge, gae, radius), atom_bound(ga_star, ge_star, gae_star, radius)
    best_atom = min(F(original["atom_operator_norm_upper_rational"]), F(retuned["atom_operator_norm_upper_rational"]))
    best_window = min(F(original["window"]["operator_norm_upper_rational"]), F(retuned["window"]["operator_norm_upper_rational"]))
    block_gram = [ga[i]+gae[i] for i in range(2)] + [transpose(gae)[i]+ge[i] for i in range(2)]
    return {
        "eta": str(eta), "source": ["q1=XIY+YIX", "q2=XZY+YZX"],
        "normalization": "Every Gram is raw-source Gram/2; V=(q1,q2)/sqrt(2) has V*V=I",
        "source_gram_exact": encoded(gf),
        "original": original, "retuned": retuned,
        "GD_exact": encoded(gd), "K_exact": encoded(k), "retune_T_exact": encoded(retune),
        "retune_rank": rank, "retune_free_coordinates_zero": True,
        "retune_residual_improvement_exact": encoded(improvement),
        "retune_improvement_positive_semidefinite": True,
        "primitive_source_cross_exact": encoded(gaf), "primitive_derivative_cross_exact": encoded(gad),
        "primitive_residual_block_gram_exact": encoded(block_gram),
        "abel_primal_matrix_exact": encoded(primal), "abel_dual_matrix_exact": encoded(dual),
        "abel_gap_matrix_exact": encoded(gap),
        "first_defect_gram_exact": encoded(first_gram), "second_defect_gram_exact": encoded(second_gram),
        "matrix_gap_identity": True,
        "full_residual_span": full_span,
        "best_atom_operator_norm_upper_rational": str(best_atom),
        "best_atom_operator_norm_upper": outward(best_atom, True),
        "best_window_operator_norm_upper_rational": str(best_window),
        "best_window_operator_norm_upper": outward(best_window, True),
        "scope": "Upper bounds for the actual zero-momentum output atom and symmetric spectral window; no positive atom lower bound, memory, or diffusion inference.",
    }


def check():
    # New two-source matrix/normalization fixture; no archived trial is used.
    a = [RationalVector({49: 1, 19: 1}, 17), RationalVector({61: 2, 31: 2}, 23)]
    b = [RationalVector({33: 1, 18: 1}, 11), RationalVector({45: 1, 30: 1}, 13)]
    row = certify(F(1, 10), a, b)
    assert row["source_gram_exact"] == [["1", "0"], ["0", "1"]]
    assert row["matrix_gap_identity"] and row["retune_improvement_positive_semidefinite"]
    # Exact rank-one range solve, without a floating singularity threshold.
    t, rank = solve_two([[F(1), F(1)], [F(1), F(1)]], [[F(2), F(3)], [F(2), F(3)]])
    assert rank == 1 and t == [[F(2), F(3)], [F(0), F(0)]]
    return {"normalized_source_gram": True, "matrix_gap": True, "retune_psd": True,
            "singular_retune_range": True, "window_radius": row["original"]["window"]["radius_exact"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check:
        parser.error("Use --check or import certify")
    print(json.dumps(check(), indent=2))


if __name__ == "__main__":
    main()
