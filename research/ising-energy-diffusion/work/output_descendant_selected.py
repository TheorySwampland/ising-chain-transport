# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Preflight and focused goal certificate for the canonical output descendant.

The preflight reads saved original columns, uses only short endpoint actions,
and never reruns their commutator or previous matrix certificate.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path
import gc
import resource
import sys
import time

import numpy as np
from scipy.sparse.linalg import LinearOperator

from curvature_resolvent import RationalVector, combine, dot
from joint_descendant_certificate import decode_vector, encode_vector, vertex
from joint_descendant_solver import Basis, matrix, norm_diagonal, solve
from local_current_corrector import reverse
from output_atom_certificate import encoded, eigen_interval, solve_two, sqrt_bounds


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def short_column(value, span=3):
    return RationalVector({int(word): int(coefficient) for word, coefficient in value["numerator"]
                           if (int(word).bit_length()+1)//2 <= span}, int(value["denominator"])).clean()


def preflight(archive_path, output_path):
    with gzip.open(archive_path, "rt") as stream:
        archive = json.load(stream)
    epsilon = F(archive["eta"])
    selected = [short_column(archive["trial"][name]) for name in ("a1", "a2")]
    descendants = [vertex(value) for value in selected]
    basis = Basis(3, False, -1)
    goals = [RationalVector({word: 1, reverse(word): -1}) for word in basis.representative]
    overlaps = [[dot(goal, descendant)/2 for descendant in descendants] for goal in goals]
    gram = [[epsilon*sum((row[i]*row[j] for row in overlaps), F(0)) for j in range(2)] for i in range(2)]
    _, vectors = np.linalg.eigh(np.asarray([[float(value) for value in row] for row in gram]))
    direction = [F(round(float(value)*10**8), 10**8) for value in vectors[:, -1]]
    goal = combine(*zip(direction, descendants))
    unprojected = vertex(goal)
    goal_source = unprojected.project()
    raw_row = [dot(goal_source, column) for column in selected]
    delta = [[F(value) for value in row] for row in archive["certificate"]["abel_gap_matrix_exact"]]
    inverse_row, rank = solve_two(delta, [[raw_row[i], F(0)] for i in range(2)])
    threshold = sum((raw_row[i]*inverse_row[i][0] for i in range(2)), F(0))/2
    report = {"epsilon": str(epsilon), "goal_span": 3,
              "source_archive": str(archive_path), "source_archive_sha256": fingerprint(archive_path),
              "short_selected_cost_matrix_exact": encoded(gram),
              "short_selected_cost_eigenvalue": eigen_interval(gram),
              "goal_w": encode_vector(goal), "goal_source_Cw": encode_vector(unprojected),
              "goal_source_QCw": encode_vector(goal_source),
              "energy_projection": "Q0 Cw; canonical correctors of V are orthogonal to energy",
              "goal_w_norm_squared_exact": str(dot(goal, goal)),
              "goal_source_norm_squared_exact": str(dot(goal_source, goal_source)),
              "selected_source_combination_exact": list(map(str, direction)),
              "selected_goal_row_raw_exact": list(map(str, raw_row)),
              "selected_goal_row_normalization": "Divide raw row by sqrt(2) for source V",
              "saved_gap_matrix_exact": encoded(delta),
              "saved_gap_rank": rank,
              "preflight_goal_gap_threshold_exact": str(threshold),
              "preflight_goal_gap_threshold_display": float(threshold),
              "zero_goal_trial_gap_exact": str(dot(goal_source, goal_source)/epsilon),
              "commutator_evaluations": 0, "numerical_solves": 0,
              "scope": "Preflight only. The threshold uses the selected row, not a certified canonical row; any eventual lower bound must use its stationary corrected row and new goal residual."}
    output_path.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"output": str(output_path), "short_selected_cost_upper": report["short_selected_cost_eigenvalue"]["largest_upper"],
                      "goal_norm_squared": float(dot(goal, goal)), "goal_source_norm_squared": float(dot(goal_source, goal_source)),
                      "selected_threshold": float(threshold), "zero_trial_goal_gap": float(dot(goal_source, goal_source)/epsilon)}), flush=True)
    return report


SOURCES = (RationalVector({33: 1, 18: 1}), RationalVector({45: 1, 30: 1}))


def goal_certificate(epsilon, goal, source, right, original, gap):
    """Only the NEW goal trial is differentiated; old residuals use saved Gram."""
    derivative = right.a()
    residual = combine((F(1), source), (-epsilon, right), (F(1), derivative))
    residual_squared = dot(residual, residual)
    gamma = residual_squared/epsilon
    # zhat_raw = <xf,F> - <P rf,B-A> = <xf,F> + <rf,A+B>.
    # Old A is parity even and old B is parity odd, so no old action is needed.
    row = [dot(f, right)+dot(original[f"a{i+1}"], residual)+dot(original[f"b{i+1}"], residual)
           for i, f in enumerate(SOURCES)]
    inverse, rank = solve_two(gap, [[row[i], F(0)] for i in range(2)])
    direction = [inverse[i][0] for i in range(2)]
    direction_squared = sum((value*value for value in direction), F(0))
    pairing = sum((row[i]*direction[i] for i in range(2)), F(0))
    variance = sum((direction[i]*gap[i][j]*direction[j] for i in range(2) for j in range(2)), F(0))
    assert variance == pairing and variance >= 0
    signal_squared = pairing*pairing/(2*direction_squared) if direction_squared else F(0)
    error_squared = gamma*variance/direction_squared if direction_squared else F(0)
    difference = max(F(0), sqrt_bounds(signal_squared)[0]-sqrt_bounds(error_squared)[1])
    lower = epsilon*difference*difference/dot(goal, goal)
    threshold = pairing/2
    vector = np.asarray([float(value) for value in direction])
    vector /= np.linalg.norm(vector) if np.linalg.norm(vector) else 1
    # A second scalar lower bound uses the whole row norm; neither involves a
    # new solve or a search in the trial space.
    norm_signal_squared = sum((value*value for value in row), F(0))/2
    gap_max = F(eigen_interval(gap)["largest_upper_rational"])
    norm_difference = max(F(0), sqrt_bounds(norm_signal_squared)[0]-sqrt_bounds(gamma*gap_max)[1])
    norm_lower = epsilon*norm_difference*norm_difference/dot(goal, goal)
    return {"epsilon": str(epsilon), "stationary_row_raw_exact": list(map(str, row)),
            "row_normalization": "zhat=row_raw/sqrt(2) for V=(q1,q2)/sqrt(2)",
            "goal_residual_norm_squared_exact": str(residual_squared), "goal_gap_Gamma_exact": str(gamma),
            "saved_Delta_exact": encoded(gap), "saved_Delta_rank": rank,
            "row_error_ellipsoid": "(z-zhat)^dagger(z-zhat) <= Gamma*Delta",
            "Mahalanobis_threshold_exact": str(threshold), "ellipsoid_excludes_zero": threshold > gamma,
            "source_direction_raw_exact": list(map(str, direction)),
            "source_direction_unit_approx": vector.tolist(),
            "direction_signal_squared_exact": str(signal_squared), "direction_error_squared_upper_exact": str(error_squared),
            "directional_canonical_chi_lower_exact": str(lower),
            "row_norm_canonical_chi_lower_exact": str(norm_lower),
            "best_canonical_chi_lower_exact": str(max(lower, norm_lower)),
            "full_new_residual_span": max((word.bit_length()+1)//2 for word in residual.numerator),
            "old_commutator_evaluations": 0,
            "scope": "Canonical epsilon||C a_epsilon^V||op² lower bound from one new goal residual and the previously certified normalized pair-gap matrix; no old residual vector is recomputed."}


def run_goal(args, chosen):
    started = time.monotonic()
    epsilon = F(chosen["epsilon"])
    goal, source = decode_vector(chosen["goal_w"]), decode_vector(chosen["goal_source_QCw"])
    with gzip.open(args.archive, "rt") as stream:
        archive = json.load(stream)
    original = {name: decode_vector(archive["trial"][name]) for name in ("a1", "a2", "b1", "b2")}
    saved = archive["certificate"]
    parse = lambda values: [[F(value) for value in row] for row in values]
    gap, ga, gd, dual = (parse(saved[key]) if key != "original" else parse(saved[key]["GA_exact"])
                         for key in ("abel_gap_matrix_exact", "original", "GD_exact", "abel_dual_matrix_exact"))
    del archive, saved
    # Warm-start coefficients are a four-dimensional least-squares fit using
    # stored old Grams and one new, short source derivative only.
    derivative_source = source.a()
    h_even = [[2*(epsilon*epsilon*ga[i][j]+gd[i][j]) for j in range(2)] for i in range(2)]
    f_b = [[dot(SOURCES[i], original[f"b{j+1}"]) for j in range(2)] for i in range(2)]
    h_odd = [[epsilon*(f_b[i][j]+f_b[j][i]-2*dual[i][j]) for j in range(2)] for i in range(2)]
    rhs_even = [[epsilon*dot(source, original[f"a{i+1}"]), F(0)] for i in range(2)]
    rhs_odd = [[dot(derivative_source, original[f"b{i+1}"]), F(0)] for i in range(2)]
    coefficient_even, _ = solve_two(h_even, rhs_even)
    coefficient_odd, _ = solve_two(h_odd, rhs_odd)
    warm = {"even": combine(*[(coefficient_even[i][0], original[f"a{i+1}"]) for i in range(2)]),
            "odd": combine(*[(coefficient_odd[i][0], original[f"b{i+1}"]) for i in range(2)])}
    print(json.dumps({"stage": "build_one_goal", "epsilon": str(epsilon), "span": 10}), flush=True)
    domain = {"even": Basis(10, True, 1), "odd": Basis(10, False, 1)}
    output = {"even": Basis(11, True, 1), "odd": Basis(11, False, 1)}
    operators = {"even": matrix(domain["even"], output["odd"], "delta"),
                 "odd": matrix(domain["odd"], output["even"], "delta")}
    source_out = output["even"].coordinates(source)
    numerical, solver, trial = {}, {}, {}
    for role in ("even", "odd"):
        action = operators[role]/float(epsilon)
        size = len(domain[role])
        normal = LinearOperator((size, size), matvec=lambda v, op=action: v+op.T@(op@v), dtype=float)
        rhs = (source_out[:size]/np.sqrt(float(epsilon)) if role == "even"
               else -action.T@(source_out/np.sqrt(float(epsilon))))
        initial = np.sqrt(float(epsilon))*domain[role].coordinates(warm[role])
        selected, solver[role] = solve(normal, rhs, 1+norm_diagonal(action), seed=initial,
                                       tolerance=2e-10, deadline=started+240, label=f"single goal resolvent {role}")
        numerical[role] = selected/np.sqrt(float(epsilon))
        trial[role] = domain[role].quantize(numerical[role], 44).project()
    npz = args.goal_output.with_suffix(".npz")
    np.savez_compressed(npz, **numerical)
    right = combine((F(1), trial["even"]), (F(1), trial["odd"]))
    del trial, domain, output, operators, action, normal, warm, source_out, numerical
    gc.collect()
    certificate = goal_certificate(epsilon, goal, source, right, original, gap)
    old_bound_path = Path(__file__).with_name("output-descendant-cost.json")
    old_bound = json.loads(old_bound_path.read_text())
    upper = F(old_bound["canonical_cost_bound"]["best_canonical_cost_upper_exact"])
    lower = F(certificate["best_canonical_chi_lower_exact"])
    assert lower <= upper
    exact_path = args.goal_output.with_suffix(".trial.json.gz")
    exact = {"epsilon": str(epsilon), "goal_w": encode_vector(goal), "goal_source": encode_vector(source),
             "goal_right_trial": encode_vector(right), "original_trial_archive": str(args.archive),
             "original_trial_archive_sha256": fingerprint(args.archive), "certificate": certificate}
    with gzip.open(exact_path, "wt") as stream:
        json.dump(exact, stream, separators=(",", ":")); stream.write("\n")
    del right, exact
    gc.collect()
    with gzip.open(exact_path, "rt") as stream:
        reloaded = json.load(stream)
    assert goal_certificate(epsilon, decode_vector(reloaded["goal_w"]), decode_vector(reloaded["goal_source"]),
                            decode_vector(reloaded["goal_right_trial"]), original, gap) == reloaded["certificate"]
    result = {"epsilon": str(epsilon), "span": 10, "goal_span": 3, "dyadic_bits": 44,
              "preflight": chosen, "solver": solver, "certificate": certificate,
              "canonical_chi_lower_exact": str(lower), "canonical_chi_upper_exact": str(upper),
              "canonical_chi_interval_display": [float(lower), float(upper)],
              "positive_canonical_lower_certified": lower > 0,
              "old_upper_bound_source": str(old_bound_path), "old_upper_bound_source_sha256": fingerprint(old_bound_path),
              "exact_archive": str(exact_path), "exact_archive_sha256": fingerprint(exact_path),
              "numerical_archive": str(npz), "new_goal_archive_readback": True,
              "old_commutator_evaluations": 0, "old_certificate_reruns": 0,
              "new_commutator_evaluations": "one short goal-source derivative for warm start and the new goal-trial derivative during certificate/readback only",
              "warm_start": "Exact least-squares mixing of the four original saved columns from stored Grams; old derivatives were not reevaluated",
              "peak_resident_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform == "darwin" else 1024),
              "elapsed_seconds": round(time.monotonic()-started, 3),
              "scope": "One goal source and one fixed epsilon/support. The exact stationary row, rather than the preflight selected row, determines the positive lower result. No asymptotic conclusion."}
    args.goal_output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"stage": "complete", "result": str(args.goal_output),
                      "canonical_chi_interval_display": result["canonical_chi_interval_display"],
                      "goal_Gamma": float(F(certificate["goal_gap_Gamma_exact"])),
                      "corrected_Mahalanobis_threshold": float(F(certificate["Mahalanobis_threshold_exact"])),
                      "elapsed_seconds": result["elapsed_seconds"], "exact_readback": True}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=Path(__file__).with_name("output-atom-span-ten.trial.json.gz"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("output-descendant-selected-preflight.json"))
    parser.add_argument("--solve", action="store_true")
    parser.add_argument("--goal-output", type=Path, default=Path(__file__).with_name("output-descendant-selected.json"))
    args = parser.parse_args()
    chosen = preflight(args.archive, args.output)
    if args.solve:
        run_goal(args, chosen)


if __name__ == "__main__":
    main()
