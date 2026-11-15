# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
"""Two-core quadratic updates with objective-checked rank truncation.

An identity tensor represents the merged left physical index, leaving one
linear variable tensor. This reuses the complete fixed-q Objective and its
Hessian/CG machinery without changing the physical residual support. A split
is accepted only after the capped-rank trial improves the full objective.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

import numpy as np

from tensor_core_optimizer import (
    TimeBudget, center_zero, float_value, move_left, move_right, solve_core,
)
from tensor_optimizer import Objective, archive_seed, scalar_optimize


def embed_pair(cores, site):
    """Return a linear one-core representation of the entire two-core block."""
    merged = np.einsum("asc,ctb->astb", cores[site], cores[site + 1])
    if site == 0:
        merged = merged[:, 1:, :, :]
    left, physical, _, right = merged.shape
    identity = np.eye(left * physical, dtype=complex).reshape(left, physical, left * physical)
    if site == 0:
        identity = np.concatenate((np.zeros((left, 1, left * physical), complex), identity), axis=1)
    variable = merged.reshape(left * physical, 4, right)
    work = list(cores)
    work[site], work[site + 1] = identity, variable
    return work, merged


def split_pair(merged, site, max_bond, direction):
    left, physical, _, right = merged.shape
    matrix = merged.reshape(left * physical, 4 * right)
    u, singular, vh = np.linalg.svd(matrix, full_matrices=False)
    retained = min(max_bond, len(singular))
    discarded = float(np.dot(singular[retained:], singular[retained:]))
    if direction == "right":
        first = u[:, :retained].reshape(left, physical, retained)
        second = (singular[:retained, None] * vh[:retained]).reshape(retained, 4, right)
    else:
        first = (u[:, :retained] * singular[:retained]).reshape(left, physical, retained)
        second = vh[:retained].reshape(retained, 4, right)
    if site == 0:
        first = np.concatenate((np.zeros((left, 1, retained), complex), first), axis=1)
    return first, second, {"retained_bond": retained,
                           "discarded_norm_squared": discarded,
                           "merged_norm_squared": float(np.dot(singular, singular))}


def optimize_block(cores, site, direction, objective, role, args, deadline, check):
    before = float_value(cores, objective, role)
    work, original = embed_pair(cores, site)
    embedding_error = abs(float_value(work, objective, role) - before)
    assert embedding_error < 2e-10
    result = solve_core(work, site + 1, objective, role,
                        cg_rtol=args.cg_rtol, cg_maxiter=args.cg_maxiter,
                        ridge=args.ridge, deadline=deadline, check=check)
    optimized = work[site + 1].reshape(original.shape)
    best_value, best_pair, best_info, best_alpha = before, None, None, 0.
    proposals = []
    if result["after"] < before:
        # Euclidean SVD error is not the certificate's graph-norm error.
        # Check the actual objective after every truncation, and backtrack
        # toward the old block if the full unconstrained update is too large.
        for attempt in range(args.truncation_backtracks + 1):
            if time.monotonic() >= deadline:
                break
            alpha = 2.**(-attempt)
            merged = original + alpha * (optimized - original)
            first, second, info = split_pair(merged, site, args.max_bond, direction)
            candidate = list(cores)
            candidate[site], candidate[site + 1] = first, second
            value = float_value(candidate, objective, role)
            proposals.append({"alpha": alpha, "objective": value, **info})
            if np.isfinite(value) and value < best_value - args.minimum_improvement:
                best_value, best_pair, best_info, best_alpha = value, (first, second), info, alpha
                break
    accepted = best_pair is not None
    if accepted:
        cores[site], cores[site + 1] = best_pair
    elif direction == "right":
        move_right(cores, site)
    else:
        move_left(cores, site + 1)
    return {"before": before, "untruncated_after": result["after"],
            "after": best_value, "accepted": accepted, "accepted_alpha": best_alpha,
            "embedding_objective_error": embedding_error,
            "linear_variable_complex_dimension": optimized.size,
            "cg_status": result["cg_status"], "cg_iterations": result["cg_iterations"],
            "hessian_products": result["hessian_products"],
            "gradient_before": result["gradient_before"],
            "predicted_untruncated_gradient_after": result.get("gradient_predicted_after"),
            "quadratic_check": result["check"],
            "selected_split": best_info, "truncation_proposal": proposals}


def optimize_member(cores, objective, role, args, history, started):
    initial = float_value(cores, objective, role)
    best_value, best_cores = initial, [core.copy() for core in cores]
    cores = center_zero(cores)
    deadline = time.monotonic() + args.seconds_per_role
    timed_out, completed = False, 0
    for sweep in range(args.sweeps):
        sweep_before = best_value
        schedule = [("right", site) for site in range(objective.span - 1)]
        schedule += [("left", site) for site in range(objective.span - 2, -1, -1)]
        for direction, site in schedule:
            try:
                row = optimize_block(cores, site, direction, objective, role, args, deadline,
                                     check=args.check and sweep == 0 and direction == "right" and site == objective.span // 2 - 1)
            except TimeBudget:
                timed_out = True
                break
            if row["after"] < best_value - args.minimum_improvement:
                best_value, best_cores = row["after"], [core.copy() for core in cores]
            row.update(role=role, sweep=sweep + 1, direction=direction, site=site,
                       elapsed_seconds=round(time.monotonic() - started, 3))
            history.append(row)
            print(json.dumps({key: row[key] for key in ("role", "sweep", "direction", "site", "after", "accepted", "accepted_alpha", "cg_iterations", "elapsed_seconds")}), flush=True)
        completed += not timed_out
        print(json.dumps({"role": role, "sweep_completed": sweep + 1,
                          "objective": best_value, "improvement": sweep_before - best_value,
                          "timed_out": timed_out, "elapsed_seconds": round(time.monotonic() - started, 3)}), flush=True)
        if timed_out or sweep_before - best_value < args.sweep_tolerance:
            break
    final = float_value(best_cores, objective, role)
    assert final <= initial + 2e-12
    return best_cores, {"initial_objective": initial, "final_objective": final,
                       "improvement": initial - final, "completed_sweeps": completed,
                       "timed_out": timed_out}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    seed = parser.add_mutually_exclusive_group(required=True)
    seed.add_argument("--seed-npz", type=Path)
    seed.add_argument("--archive", type=Path)
    parser.add_argument("--seed-metadata", type=Path)
    parser.add_argument("--initial-bond", type=int, default=16)
    parser.add_argument("--span", type=int, help="Extend a shorter seed by exact right identity padding")
    parser.add_argument("--t")
    parser.add_argument("--z")
    parser.add_argument("--max-bond", type=int, required=True)
    parser.add_argument("--sweeps", type=int, default=2)
    parser.add_argument("--cg-rtol", type=float, default=1e-8)
    parser.add_argument("--cg-maxiter", type=int, default=160)
    parser.add_argument("--ridge", type=float, default=1e-10)
    parser.add_argument("--seconds-per-role", type=float, default=300)
    parser.add_argument("--truncation-backtracks", type=int, default=7)
    parser.add_argument("--minimum-improvement", type=float, default=1e-12)
    parser.add_argument("--sweep-tolerance", type=float, default=1e-10)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if min(args.sweeps, args.cg_maxiter, args.max_bond, args.initial_bond) < 1 or args.seconds_per_role <= 0:
        parser.error("rank, sweep, iteration, and time budgets must be positive")
    if args.cg_rtol <= 0 or min(args.ridge, args.minimum_improvement, args.sweep_tolerance, args.truncation_backtracks) < 0:
        parser.error("invalid tolerance, ridge, or backtracking budget")
    reference, metadata_path = None, None
    if args.seed_npz:
        metadata_path = args.seed_metadata or args.seed_npz.with_suffix(".json")
        metadata = json.loads(metadata_path.read_text())
        t, z = args.t or metadata["t"], args.z or metadata["z"]
        with np.load(args.seed_npz) as archive:
            span = len([key for key in archive if key.startswith("primal_")])
            pair = {role: [archive[f"{role}_{site}"] for site in range(span)] for role in ("primal", "dual")}
    else:
        t, z = args.t or "1/2", args.z or "1"
        pair, reference = archive_seed(args.archive, t, z, args.initial_bond)
        span = len(pair["primal"])
        initial_objective = Objective(span, t, z)
        pair = {role: scalar_optimize(cores, initial_objective, role) for role, cores in pair.items()}
    seed_span = span
    if args.span is not None:
        if args.span < seed_span:
            parser.error("requested support cannot shorten the preserved seed")
        identity = np.array([1, 0, 0, 0], complex).reshape(1, 4, 1)
        pair = {role: cores + [identity.copy() for _ in range(args.span - seed_span)]
                for role, cores in pair.items()}
        span = args.span
    initial_actual_bond = max(core.shape[2] for cores in pair.values() for core in cores)
    if initial_actual_bond > args.max_bond:
        parser.error("the maximum bond must accommodate the complete preserved seed")
    objective = Objective(span, t, z)
    seed_path = args.output.with_name(args.output.stem + "-seed").with_suffix(".npz")
    np.savez_compressed(seed_path, **{f"{role}_{site}": core for role, cores in pair.items() for site, core in enumerate(cores)})
    started, history, result = time.monotonic(), [], {}
    for role in ("primal", "dual"):
        pair[role], result[role] = optimize_member(pair[role], objective, role, args, history, started)
    final_primal, final_dual = result["primal"]["final_objective"], -result["dual"]["final_objective"]
    npz_path = args.output.with_suffix(".npz")
    np.savez_compressed(npz_path, **{f"{role}_{site}": core for role, cores in pair.items() for site, core in enumerate(cores)})
    output = {"t": t, "z": z, "span": span, "seed_span": seed_span,
              "identity_padding_sites": span - seed_span,
              "bond": max(core.shape[2] for cores in pair.values() for core in cores),
              "max_bond": args.max_bond, "initial_actual_bond": initial_actual_bond,
              "eta": objective.eta, "final_primal": final_primal, "final_dual": final_dual,
              "memory_lower_numeric": objective.prefactor * max(0, final_dual),
              "memory_upper_numeric": objective.prefactor * final_primal,
              "seed_npz": str(args.seed_npz) if args.seed_npz else None,
              "seed_metadata": str(metadata_path) if metadata_path else None,
              "seed_archive": str(args.archive) if args.archive else None,
              "preserved_initial_core_archive": str(seed_path),
              "full_support_reference": reference, "floating_core_archive": str(npz_path),
              "sweeps_requested": args.sweeps, "cg_rtol": args.cg_rtol,
              "cg_maxiter": args.cg_maxiter, "ridge": args.ridge,
              "truncation_backtracks": args.truncation_backtracks,
              "minimum_improvement": args.minimum_improvement,
              "seconds_per_role": args.seconds_per_role,
              "optimization": result, "history": history,
              "elapsed_seconds": round(time.monotonic() - started, 3),
              "scope": "Floating two-core trial selection with post-truncation objective acceptance; exact full-residual certification required. No fixed-rank globality is claimed."}
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: output[key] for key in ("span", "bond", "max_bond", "final_primal", "final_dual", "memory_lower_numeric", "memory_upper_numeric", "elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    main()
