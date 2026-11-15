"""Certify physical E0 and B_eff using only the saved five-source enclosure.

No transport solve or trial-action recomputation is performed. Matrix centers
are combined with their full stationary Loewner error Gram; all resulting
endpoints are rational and square roots are bounded outward.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt, nextafter
from pathlib import Path


def sqrt_bounds(value):
    assert value >= 0
    scale = 1 << 100
    root = isqrt(value.numerator * scale * scale // value.denominator)
    lower = F(root, scale)
    upper = lower if lower * lower == value else F(root + 1, scale)
    return lower, upper


def transpose(a):
    return [list(row) for row in zip(*a)]


def add(a, b, multiplier=F(1)):
    return [[x + multiplier * y for x, y in zip(row, other)] for row, other in zip(a, b)]


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


def apply(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def quadratic(a, x):
    return dot(x, apply(a, x))


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inverse(a):
    determinant = det(a)
    assert determinant
    return [[a[1][1] / determinant, -a[0][1] / determinant],
            [-a[1][0] / determinant, a[0][0] / determinant]]


def extreme_bounds(a):
    """Eigenvalue bounds for symmetric 2x2 or a matrix similar to PSD."""
    trace = a[0][0] + a[1][1]
    discriminant = trace * trace - 4 * det(a)
    root_upper = sqrt_bounds(discriminant)[1]
    return (trace - root_upper) / 2, (trace + root_upper) / 2


def block(a, rows, columns):
    return [[a[i][j] for j in columns] for i in rows]


def realify(encoded):
    # Re(D^dagger H D), D=diag(1,1,1,1,i).
    result = []
    for i, row in enumerate(encoded):
        new = []
        for j, value in enumerate(row):
            re, im = F(value["real"]), F(value["imag"])
            if i == 4 and j != 4:
                re = im
            elif j == 4 and i != 4:
                re = -im
            new.append(re)
        result.append(new)
    assert result == transpose(result)
    return result


def direction_bound(source, source_error, other_inverse, penalty_upper,
                    transformation, error_metric_max, error_jj, gamma, direction):
    scalar_lower = max(F(0), abs(dot(direction, source))
                       - sqrt_bounds(error_jj * quadratic(source_error, direction))[1])
    transformed = apply(transformation, direction)
    denominator_upper = (
        sqrt_bounds(quadratic(other_inverse, transformed))[1]
        + gamma * sqrt_bounds(quadratic(source_error, direction) * error_metric_max)[1]
    ) ** 2 + gamma * gamma * quadratic(penalty_upper, direction)
    return {"direction": direction, "selected_source_lower": scalar_lower,
            "denominator_upper": denominator_upper,
            "cost_lower": gamma * gamma * scalar_lower * scalar_lower / denominator_upper}


def encode(value):
    if isinstance(value, F):
        return str(value)
    raise TypeError(type(value))


def main():
    work = Path(__file__).parent
    source_path = work / "dressed-local-vertex-span-eight.json"
    raw = source_path.read_bytes()
    archive = json.loads(raw)
    bath = archive["bath"]["removed"]
    forms = bath["forms"]
    assert forms["removed"] and forms["labels"] == ["r1", "r2", "q1", "q2", "j_k"]
    center = realify(forms["hermitian_stationary"])
    error = realify(forms["loewner_error_gram_over_eta"])
    r = block(center, range(2), range(2))
    q = [[-x for x in row] for row in block(center, range(2, 4), range(2, 4))]
    cross = block(center, range(2), range(2, 4))
    y = [-center[i][4] for i in range(2)]
    v = [center[i][4] for i in range(2, 4)]
    er = block(error, range(2), range(2))
    eq = block(error, range(2, 4), range(2, 4))
    ejj = error[4][4]
    rlo, rhi = add(r, er, F(-1)), add(r, er)
    qlo, qhi = add(q, eq, F(-1)), add(q, eq)
    rmin, rmax = extreme_bounds(rlo)[0], extreme_bounds(rhi)[1]
    qmin, qmax = extreme_bounds(qlo)[0], extreme_bounds(qhi)[1]
    assert rmin > 0 and qmin > 0
    rlo_inverse, qlo_inverse = inverse(rlo), inverse(qlo)
    ermax, eqmax = extreme_bounds(er)[1], extreme_bounds(eq)[1]
    rho_r = extreme_bounds(matmul(rlo_inverse, er))[1]
    rho_q = extreme_bounds(matmul(qlo_inverse, eq))[1]
    gamma = F(7, 10)
    identity = [[F(1), F(0)], [F(0), F(1)]]
    acenter = add(identity, cross, gamma)
    center_singular_lower = sqrt_bounds(extreme_bounds(matmul(transpose(acenter), acenter))[0])[0]
    perturbation_upper = gamma * sqrt_bounds(ermax * eqmax)[1]
    amin = center_singular_lower - perturbation_upper
    assert amin > 0
    ynorm_upper = sqrt_bounds(dot(y, y))[1] + sqrt_bounds(ejj * ermax)[1]
    vnorm_upper = sqrt_bounds(dot(v, v))[1] + sqrt_bounds(ejj * eqmax)[1]
    # K >= (sigma_min(A)^2/qmax + gamma^2*rmin) I, and similarly for H.
    e_inverse_upper = gamma * gamma * ynorm_upper ** 2 / (amin * amin / qmax + gamma * gamma * rmin)
    b_inverse_upper = gamma * gamma * vnorm_upper ** 2 / (amin * amin / rmax + gamma * gamma * qmin)
    # Selected trials cancel the center residual; retain full five-source correlations.
    x = apply(inverse(acenter), y)
    z = apply(inverse(transpose(acenter)), v)
    he = [F(0), F(0), gamma * x[0], gamma * x[1], F(1)]
    hb = [-gamma * z[0], -gamma * z[1], F(0), F(0), F(1)]
    e_trial_upper = quadratic(error, he) * rho_r + gamma * gamma * quadratic(qhi, x)
    b_trial_upper = quadratic(error, hb) * rho_q + gamma * gamma * quadratic(rhi, z)
    # Simple directions plus the error-ellipsoid separating directions.
    directions = [[F(1), F(0)], [F(0), F(1)], [F(1), F(1)], [F(1), F(-1)]]
    ey = apply(inverse(er), y)
    bv = apply(inverse(eq), v)
    e_lower = max((direction_bound(y, er, qlo_inverse, rhi, transpose(acenter), rho_q,
                                    ejj, gamma, d) for d in directions + [ey]),
                  key=lambda item: item["cost_lower"])
    b_lower = max((direction_bound(v, eq, rlo_inverse, qhi, acenter, rho_r,
                                    ejj, gamma, d) for d in directions + [bv]),
                  key=lambda item: item["cost_lower"])
    e_upper, b_upper = min(e_inverse_upper, e_trial_upper), min(b_inverse_upper, b_trial_upper)
    assert 0 < e_lower["cost_lower"] <= e_upper
    assert 0 < b_lower["cost_lower"] <= b_upper
    b_whitened_upper = (sqrt_bounds(quadratic(qlo_inverse, v))[1]
                         + sqrt_bounds(ejj * rho_q)[1]) ** 2
    result = {
        "source": source_path.name, "source_sha256": sha256(raw).hexdigest(),
        "t": archive["t"], "z": archive["z"], "eta": archive["eta"], "span": archive["span"],
        "bath": "Only physical C_b removed; moving density and cosine term retained",
        "normalization": "E0 and B_eff in physical current-response units, before division by density norm",
        "r_lower_eigenvalue_bound": rmin, "q_lower_eigenvalue_bound": qmin,
        "r_upper_eigenvalue_bound": rmax, "q_upper_eigenvalue_bound": qmax,
        "a_singular_lower_bound": amin,
        "error_ellipsoid_y_squared": quadratic(inverse(er), y),
        "error_ellipsoid_v_squared": quadratic(inverse(eq), v), "error_jj": ejj,
        "e0_lower_exact": e_lower["cost_lower"], "e0_upper_exact": e_upper,
        "beff_lower_exact": b_lower["cost_lower"], "beff_upper_exact": b_upper,
        "e0_lower_certificate": e_lower, "beff_lower_certificate": b_lower,
        "e0_inverse_upper": e_inverse_upper, "beff_inverse_upper": b_inverse_upper,
        "e0_selected_trial_upper": e_trial_upper, "beff_selected_trial_upper": b_trial_upper,
        "selected_trial_x": x, "selected_trial_z": z, "whitened_b_upper": b_whitened_upper,
        "e0_lower": nextafter(float(e_lower["cost_lower"]), -float("inf")),
        "e0_upper": nextafter(float(e_upper), float("inf")),
        "beff_lower": nextafter(float(b_lower["cost_lower"]), -float("inf")),
        "beff_upper": nextafter(float(b_upper), float("inf")),
        "scope": "One saved physical point; no new solve, asymptotic conclusion, or use of a matrix center as a bound.",
    }
    (work / "physical-selected-cost-certificate.json").write_text(json.dumps(result, default=encode, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("e0_lower", "e0_upper", "beff_lower", "beff_upper")}))
    print(json.dumps({key: float(result[key]) for key in
                      ("r_lower_eigenvalue_bound", "q_lower_eigenvalue_bound", "a_singular_lower_bound",
                       "e0_inverse_upper", "beff_inverse_upper", "e0_selected_trial_upper",
                       "beff_selected_trial_upper", "whitened_b_upper")}))


if __name__ == "__main__":
    main()
