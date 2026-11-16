# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""No-solve Cayley refinement of the saved canonical-descendant goal row.

Reconstruct only the new goal residual, then contract its derivative into the
old trial support. No old source derivative or complete certificate is rerun.
All cross data needed for later scalar recomputation are retained.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gc
import gzip
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np

from curvature_resolvent import RationalVector, combine, dot, transitions
from current_moment import SCALE
from joint_descendant_certificate import decode_vector
from output_atom_certificate import solve_two, sqrt_bounds


SOURCES = (RationalVector({33: 1, 18: 1}), RationalVector({45: 1, 30: 1}))


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def derivative_contractions(vector, tests, support):
    """Compute <delta vector,test> using only target rows through support."""
    limit = 1 << (2*support)
    totals = [0 for _ in tests]
    lookups = [test.numerator for test in tests]
    for word, value in vector.numerator.items():
        for target, coefficient, _ in transitions(word):
            if target < limit:
                product = value*coefficient
                for i, lookup in enumerate(lookups):
                    entry = lookup.get(target, 0)
                    if entry:
                        totals[i] += product*entry
    return [F(value, vector.denominator*SCALE*test.denominator) for value, test in zip(totals, tests)]


def scalar_bound(data):
    epsilon = F(data["epsilon"])
    norm_goal = F(data["goal_w_norm_squared_exact"])
    gamma = F(data["saved_goal_Gamma_exact"])/4
    gap = [[F(value) for value in row] for row in data["saved_Delta_exact"]]
    row = list(map(F, data["Cayley_row_raw_exact"]))
    inverse, rank = solve_two(gap, [[value, F(0)] for value in row])
    direction = [inverse[i][0] for i in range(2)]
    pairing = sum((row[i]*direction[i] for i in range(2)), F(0))
    norm_direction = sum((value*value for value in direction), F(0))
    variance = sum((direction[i]*gap[i][j]*direction[j] for i in range(2) for j in range(2)), F(0))
    assert pairing == variance and variance >= 0
    signal_squared = pairing*pairing/(2*norm_direction) if norm_direction else F(0)
    error_squared = gamma*variance/norm_direction if norm_direction else F(0)
    lower = epsilon/norm_goal*max(F(0), sqrt_bounds(signal_squared)[0]-sqrt_bounds(error_squared)[1])**2
    coefficient = np.asarray([float(value) for value in direction])
    coefficient /= np.linalg.norm(coefficient) if np.linalg.norm(coefficient) else 1
    upper = F(data["retained_canonical_upper_exact"])
    assert lower <= upper
    data["Cayley_certificate"] = {
        "Gamma_effective_exact": str(gamma), "Mahalanobis_threshold_exact": str(pairing/2),
        "ellipsoid_excludes_zero": pairing/2 > gamma, "Delta_rank": rank,
        "source_direction_raw_exact": list(map(str, direction)), "source_direction_unit_approx": coefficient.tolist(),
        "direction_signal_squared_exact": str(signal_squared), "direction_error_squared_exact": str(error_squared),
        "canonical_chi_lower_exact": str(lower), "canonical_chi_upper_exact": str(upper),
        "canonical_chi_interval_display": [float(lower), float(upper)],
        "normalization": "Cayley raw row divided by sqrt(2); saved Delta already normalized for V",
        "identity": "ztilde=zhat-rf† P E_V/(2epsilon); (z-ztilde)†(z-ztilde)<=Gamma_f Delta/4",
    }
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--goal", type=Path, default=Path(__file__).with_name("output-descendant-selected.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("output-descendant-selected-cayley.json"))
    parser.add_argument("--recompute-bound", action="store_true")
    args = parser.parse_args()
    started = time.monotonic()
    if args.recompute_bound:
        data = scalar_bound(json.loads(args.output.read_text()))
        args.output.write_text(json.dumps(data, indent=2)+"\n")
        print(json.dumps({"interval": data["Cayley_certificate"]["canonical_chi_interval_display"],
                          "derivative_actions": 0, "solves": 0}), flush=True)
        return
    selected = json.loads(args.goal.read_text())
    certificate = selected["certificate"]
    epsilon = F(selected["epsilon"])
    goal_path = Path(selected["exact_archive"])
    with gzip.open(goal_path, "rt") as stream:
        goal = json.load(stream)
    right, source = decode_vector(goal["goal_right_trial"]), decode_vector(goal["goal_source"])
    original_path = Path(goal["original_trial_archive"])
    del goal
    print(json.dumps({"stage": "reconstruct_new_goal_residual", "old_trial_derivatives": 0}), flush=True)
    residual = combine((F(1), source), (-epsilon, right), (F(1), right.a()))
    direct_overlap = [dot(q, right) for q in SOURCES]
    del right, source
    gc.collect()
    with gzip.open(original_path, "rt") as stream:
        original = json.load(stream)
    tests = [combine((F(1), decode_vector(original["trial"][f"a{i+1}"])),
                     (F(1), decode_vector(original["trial"][f"b{i+1}"]))) for i in range(2)]
    del original
    gc.collect()
    residual_source = [dot(q, residual) for q in SOURCES]
    residual_test = [dot(test, residual) for test in tests]
    print(json.dumps({"stage": "new_residual_derivative_contraction", "target_support": 10,
                      "whole_old_certificates": 0}), flush=True)
    derivative_test = derivative_contractions(residual, tests, 10)
    cross = [-residual_source[i]+epsilon*residual_test[i]-derivative_test[i] for i in range(2)]
    old_row = list(map(F, certificate["stationary_row_raw_exact"]))
    shifted = [old_row[i]-cross[i]/(2*epsilon) for i in range(2)]
    # The following representation exposes the small projected new-goal
    # normal residual, but does not assume that it vanishes.
    normal_contraction = [epsilon*residual_test[i]+derivative_test[i] for i in range(2)]
    assert shifted == [direct_overlap[i]+residual_source[i]/(2*epsilon)+normal_contraction[i]/(2*epsilon) for i in range(2)]
    data = {"epsilon": str(epsilon), "goal_w_norm_squared_exact": selected["preflight"]["goal_w_norm_squared_exact"],
            "saved_goal_Gamma_exact": certificate["goal_gap_Gamma_exact"],
            "saved_Delta_exact": certificate["saved_Delta_exact"],
            "old_stationary_row_raw_exact": list(map(str, old_row)),
            "goal_trial_source_overlap_raw_exact": list(map(str, direct_overlap)),
            "new_residual_source_overlap_raw_exact": list(map(str, residual_source)),
            "new_residual_old_trial_sum_overlap_exact": list(map(str, residual_test)),
            "new_residual_derivative_old_trial_sum_overlap_exact": list(map(str, derivative_test)),
            "new_goal_projected_normal_residual_contraction_exact": list(map(str, normal_contraction)),
            "Cayley_cross_raw_exact": list(map(str, cross)), "Cayley_row_raw_exact": list(map(str, shifted)),
            "retained_canonical_upper_exact": selected["canonical_chi_upper_exact"],
            "cross_identity": "raw_cross_j=-<rf,q_j>+<(epsilon-delta)rf,A_j+B_j>",
            "goal_result": str(args.goal), "goal_result_sha256": fingerprint(args.goal),
            "goal_trial_archive": str(goal_path), "goal_trial_archive_sha256": fingerprint(goal_path),
            "original_trial_archive": str(original_path), "original_trial_archive_sha256": fingerprint(original_path),
            "old_trial_derivative_evaluations": 0, "old_certificate_reruns": 0, "numerical_solves": 0,
            "new_actions": "Reconstruct rf once from retained xf; compute delta rf only as its exact contractions into support10",
            "full_goal_residual_norm_reused": True,
            "scalar_refinement_reproducible_without_reconstruction": True,
            "scope": "New no-solve Cayley cross certificate for the same retained goal, support and frequency; no new trial selection."}
    scalar_bound(data)
    data["elapsed_seconds"] = round(time.monotonic()-started, 3)
    data["peak_resident_bytes"] = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform == "darwin" else 1024)
    args.output.write_text(json.dumps(data, indent=2)+"\n")
    c = data["Cayley_certificate"]
    print(json.dumps({"stage": "complete", "interval": c["canonical_chi_interval_display"],
                      "effective_Gamma": float(F(c["Gamma_effective_exact"])),
                      "shifted_threshold": float(F(c["Mahalanobis_threshold_exact"])),
                      "elapsed_seconds": data["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
