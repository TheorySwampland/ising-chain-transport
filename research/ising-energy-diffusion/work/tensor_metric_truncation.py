# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
"""Repair a rank-truncated two-core proposal in the actual certificate metric.

The probe compares one shared merged CG proposal, its ordinary SVD, and a
fixed-rank alternating-factor repair. An optional single bidirectional sweep
uses the same procedure. All external cores and the full residual objective
are preserved; selected cores require independent exact certification.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

import numpy as np
import torch

from tensor_core_optimizer import (
    TimeBudget, center_zero, float_value, move_left, move_right,
    pack_core, solve_core, unpack_core,
)
from tensor_optimizer import Objective, tensor
from tensor_two_core_optimizer import embed_pair, split_pair


def merged_block(cores, site):
    merged = np.einsum("asc,ctb->astb", cores[site], cores[site + 1])
    return merged[:, 1:, :, :] if site == 0 else merged


def proposal_gradient(work, site, objective, role):
    start, shape = pack_core(work[site + 1], site + 1)
    parameters = torch.tensor(start, dtype=torch.float64, requires_grad=True)
    fixed = [tensor(core) for core in work]
    fixed[site + 1] = unpack_core(parameters, shape, site + 1)
    value = objective.value(fixed, role)
    gradient, = torch.autograd.grad(value, parameters)
    return float(value.detach()), gradient.numpy().copy()


def metric_error(candidate, site, proposal_work, proposal, proposal_cost,
                 proposal_grad, objective, role):
    """Separate graph error and the linear term from an imperfect CG target."""
    delta = merged_block(candidate, site) - proposal
    difference = list(proposal_work)
    difference[site + 1] = delta.reshape(proposal_work[site + 1].shape)
    with torch.no_grad():
        component = objective.components([tensor(core) for core in difference])
        projected = float(component["projected_norm"])
        derivative = float(component["derivative_norm"])
    packed, _ = pack_core(difference[site + 1], site + 1)
    graph_error = objective.eta * projected + derivative / objective.eta
    linear = float(np.dot(proposal_grad, packed))
    actual = float_value(candidate, objective, role)
    closure = abs(actual - proposal_cost - graph_error - linear)
    assert graph_error >= -1e-10 and closure < 2e-9
    return {"objective": actual, "frobenius_error_squared": float(np.vdot(delta, delta).real),
            "projected_error_squared": projected, "derivative_error_squared": derivative,
            "graph_error_squared": graph_error, "proposal_residual_linear_term": linear,
            "quadratic_closure_error": closure}


def repair_block(cores, site, direction, objective, role, args, deadline, check=False):
    before = float_value(cores, objective, role)
    work, original = embed_pair(cores, site)
    embedding_error = abs(float_value(work, objective, role) - before)
    assert embedding_error < 2e-10
    stages, timed_out = [], False
    try:
        coarse = solve_core(work, site + 1, objective, role,
                            cg_rtol=1e-8, cg_maxiter=min(160, args.proposal_maxiter),
                            ridge=args.ridge, deadline=deadline)
        stages.append({"stage": "legacy_budget", **coarse})
        if (args.proposal_maxiter > 160
                and (coarse["cg_status"] != 0 or coarse.get("gradient_predicted_after", 0) > 1e-9)):
            refined = solve_core(work, site + 1, objective, role,
                                 cg_rtol=1e-10, cg_maxiter=args.proposal_maxiter - 160,
                                 ridge=args.ridge, deadline=deadline)
            stages.append({"stage": "refine_same_quadratic", **refined})
    except TimeBudget:
        timed_out = True
    proposal = work[site + 1].reshape(original.shape).copy()
    proposal_cost, proposal_grad = proposal_gradient(work, site, objective, role)
    # The ordinary SVD and repair start from exactly this same CG proposal.
    first, second, split_info = split_pair(proposal, site, args.max_bond, "right")
    svd = list(cores)
    svd[site], svd[site + 1] = first, second
    svd_metric = metric_error(svd, site, work, proposal, proposal_cost, proposal_grad, objective, role)
    repaired = [core.copy() for core in svd]
    best_repair_cost, best_repair = svd_metric["objective"], merged_block(repaired, site).copy()
    factor_history = []
    for round_index in range(args.repair_rounds):
        if timed_out:
            break
        # The right factor initially carries the mixed-gauge center. QR moves
        # stay inside this pair, leaving the external coefficient embedding fixed.
        for active in (site + 1, site):
            if active == site:
                move_left(repaired, site + 1)
            try:
                row = solve_core(repaired, active, objective, role,
                                 cg_rtol=1e-9, cg_maxiter=args.factor_maxiter,
                                 ridge=args.ridge, deadline=deadline,
                                 check=check and round_index == 0 and active == site + 1)
            except TimeBudget:
                timed_out = True
                break
            row.update(round=round_index + 1, active_site=active)
            factor_history.append(row)
            if row["after"] < best_repair_cost:
                best_repair_cost = row["after"]
                best_repair = merged_block(repaired, site).copy()
        if timed_out:
            break
        move_right(repaired, site)
    first, second, repaired_split = split_pair(best_repair, site, args.max_bond, direction)
    repaired = list(cores)
    repaired[site], repaired[site + 1] = first, second
    repaired_metric = metric_error(repaired, site, work, proposal, proposal_cost, proposal_grad, objective, role)
    accepted = repaired_metric["objective"] < before - args.minimum_improvement
    if accepted:
        cores[site], cores[site + 1] = first, second
    elif direction == "right":
        move_right(cores, site)
    else:
        move_left(cores, site + 1)
    lost_gain = svd_metric["objective"] - proposal_cost
    repair_gain = svd_metric["objective"] - repaired_metric["objective"]
    return {"before": before, "after": repaired_metric["objective"] if accepted else before,
            "accepted": accepted, "timed_out": timed_out,
            "embedding_objective_error": embedding_error,
            "proposal_stages": stages, "untruncated_proposal_objective": proposal_cost,
            "untruncated_fresh_gradient_norm": float(np.linalg.norm(proposal_grad)),
            "svd": svd_metric, "svd_split": split_info,
            "repaired": repaired_metric, "repaired_split": repaired_split,
            "factor_history": factor_history,
            "repair_gain_over_svd": repair_gain,
            "graph_error_reduction": svd_metric["graph_error_squared"] - repaired_metric["graph_error_squared"],
            "residual_linear_term_reduction": svd_metric["proposal_residual_linear_term"] - repaired_metric["proposal_residual_linear_term"],
            "fraction_svd_lost_gain_recovered": repair_gain / lost_gain if lost_gain > 0 else None,
            "selected_gain_over_old": before - repaired_metric["objective"] if accepted else 0.}


def optimize_member(cores, objective, role, args, history, started):
    role_started = time.monotonic()
    deadline = role_started + args.seconds_per_role
    initial = float_value(cores, objective, role)
    best, selected = initial, [core.copy() for core in cores]
    cores = center_zero(cores)
    if args.mode == "probe":
        site = args.site if args.site is not None else objective.span // 2 - 1
        if site < 0 or site >= objective.span - 1:
            raise ValueError("probe site must start an adjacent pair")
        for previous in range(site):
            move_right(cores, previous)
        schedule = [("right", site)]
    else:
        schedule = [("right", site) for site in range(objective.span - 1)]
        schedule += [("left", site) for site in range(objective.span - 2, -1, -1)]
    completed, timed_out = 0, False
    for direction, site in schedule:
        if time.monotonic() >= deadline:
            timed_out = True
            break
        row = repair_block(cores, site, direction, objective, role, args, deadline,
                           check=args.check and completed == 0)
        completed += 1
        row.update(role=role, direction=direction, site=site,
                   elapsed_seconds=round(time.monotonic() - started, 3))
        history.append(row)
        if row["after"] < best - args.minimum_improvement:
            best, selected = row["after"], [core.copy() for core in cores]
        print(json.dumps({"role": role, "site": site, "direction": direction,
                          "before": row["before"], "proposal": row["untruncated_proposal_objective"],
                          "svd": row["svd"]["objective"], "repaired": row["repaired"]["objective"],
                          "selected": row["after"], "accepted": row["accepted"],
                          "timed_out": row["timed_out"], "elapsed_seconds": row["elapsed_seconds"]}), flush=True)
        if row["timed_out"]:
            timed_out = True
            break
    final = float_value(selected, objective, role)
    assert final <= initial + 2e-12
    return selected, {"initial_objective": initial, "final_objective": final,
                      "improvement": initial - final, "completed_blocks": completed,
                      "timed_out": timed_out, "elapsed_seconds": round(time.monotonic() - role_started, 3)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed-npz", type=Path, required=True)
    parser.add_argument("--metadata", type=Path)
    parser.add_argument("--mode", choices=("probe", "sweep"), default="probe")
    parser.add_argument("--site", type=int)
    parser.add_argument("--max-bond", type=int, default=32)
    parser.add_argument("--proposal-maxiter", type=int, default=640)
    parser.add_argument("--factor-maxiter", type=int, default=160)
    parser.add_argument("--repair-rounds", type=int, default=3)
    parser.add_argument("--ridge", type=float, default=1e-10)
    parser.add_argument("--seconds-per-role", type=float, default=120)
    parser.add_argument("--minimum-improvement", type=float, default=1e-12)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if min(args.max_bond, args.proposal_maxiter, args.factor_maxiter, args.repair_rounds, args.seconds_per_role) <= 0:
        parser.error("rank, iteration, and time budgets must be positive")
    if args.ridge < 0 or args.minimum_improvement < 0:
        parser.error("ridge and minimum improvement must be nonnegative")
    metadata_path = args.metadata or args.seed_npz.with_suffix(".json")
    metadata = json.loads(metadata_path.read_text())
    span = metadata["span"]
    with np.load(args.seed_npz) as archive:
        pair = {role: [archive[f"{role}_{site}"] for site in range(span)] for role in ("primal", "dual")}
    if max(core.shape[2] for cores in pair.values() for core in cores) > args.max_bond:
        parser.error("rank cap must preserve the seed")
    objective = Objective(span, metadata["t"], metadata["z"])
    started, history, result = time.monotonic(), [], {}
    for role in ("primal", "dual"):
        pair[role], result[role] = optimize_member(pair[role], objective, role, args, history, started)
    primal, dual = result["primal"]["final_objective"], -result["dual"]["final_objective"]
    npz_path = args.output.with_suffix(".npz")
    np.savez_compressed(npz_path, **{f"{role}_{site}": core for role, cores in pair.items() for site, core in enumerate(cores)})
    output = {"t": metadata["t"], "z": metadata["z"], "span": span,
              "bond": max(core.shape[2] for cores in pair.values() for core in cores),
              "max_bond": args.max_bond, "eta": objective.eta,
              "final_primal": primal, "final_dual": dual,
              "memory_lower_numeric": objective.prefactor * max(0, dual),
              "memory_upper_numeric": objective.prefactor * primal,
              "mode": args.mode, "probe_site": args.site if args.site is not None else span // 2 - 1,
              "proposal_maxiter": args.proposal_maxiter, "factor_maxiter": args.factor_maxiter,
              "repair_rounds": args.repair_rounds, "ridge": args.ridge,
              "seconds_per_role": args.seconds_per_role,
              "seed_npz": str(args.seed_npz), "seed_metadata": str(metadata_path),
              "floating_core_archive": str(npz_path), "optimization": result, "history": history,
              "elapsed_seconds": round(time.monotonic() - started, 3),
              "scope": "Fixed-parameter raw-rank-capped graph-metric truncation repair; actual full objective selects trials, exact certification required; no fixed-rank globality claim."}
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: output[key] for key in ("mode", "final_primal", "final_dual", "memory_lower_numeric", "memory_upper_numeric", "elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    main()
