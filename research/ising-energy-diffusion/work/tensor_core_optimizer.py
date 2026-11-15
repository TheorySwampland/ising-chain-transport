# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
"""Corewise convex quadratic refinement of physical tensor certificate trials.

The objective and complete exterior action are reused from tensor_optimizer.
Each local solve varies one complex core in a mixed canonical gauge, using
matrix-free Hessian products and CG. Global objective checks reject worsening
steps, and the best selected pair is saved for independent exact certification.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import time

import numpy as np
from scipy.sparse.linalg import LinearOperator, cg
import torch

from tensor_optimizer import DTYPE, Objective, tensor, tt_inner


class TimeBudget(Exception):
    pass


def move_right(cores, site):
    core = cores[site][:, 1:, :] if site == 0 else cores[site]
    left, physical, right = core.shape
    q, r = np.linalg.qr(core.reshape(left * physical, right))
    core = q.reshape(left, physical, q.shape[1])
    if site == 0:
        core = np.concatenate((np.zeros((1, 1, core.shape[2]), dtype=complex), core), axis=1)
    cores[site] = core
    cores[site + 1] = np.einsum("ab,bsc->asc", r, cores[site + 1])


def move_left(cores, site):
    left, physical, right = cores[site].shape
    matrix = cores[site].reshape(left, physical * right)
    q, r = np.linalg.qr(matrix.conj().T)
    cores[site] = q.conj().T.reshape(q.shape[1], physical, right)
    cores[site - 1] = np.einsum("asb,bc->asc", cores[site - 1], r.conj().T)


def center_zero(cores):
    result = [np.array(core, dtype=np.complex128, copy=True) for core in cores]
    for site in range(len(result) - 1, 0, -1):
        move_left(result, site)
    return result


def pack_core(core, site):
    active = core[:, 1:, :] if site == 0 else core
    return np.concatenate((active.real.ravel(), active.imag.ravel())), active.shape


def unpack_core(parameters, shape, site):
    size = int(np.prod(shape))
    core = torch.complex(parameters[:size].reshape(shape), parameters[size:].reshape(shape))
    if site == 0:
        core = torch.cat((torch.zeros((1, 1, shape[2]), dtype=DTYPE), core), dim=1)
    return core


def float_value(cores, objective, role):
    with torch.no_grad():
        return float(objective.value([tensor(core) for core in cores], role))


def solve_core(cores, site, objective, role, *, cg_rtol, cg_maxiter,
               ridge, deadline, check=False):
    """Minimize one quadratic block with no explicit effective matrix."""
    if time.monotonic() >= deadline:
        raise TimeBudget
    start, shape = pack_core(cores[site], site)
    parameters = torch.tensor(start, dtype=torch.float64, requires_grad=True)
    fixed = [tensor(core) for core in cores]
    fixed[site] = unpack_core(parameters, shape, site)
    value = objective.value(fixed, role)
    gradient_graph, = torch.autograd.grad(value, parameters, create_graph=True)
    gradient = gradient_graph.detach().numpy().copy()
    before = float(value.detach())
    products = 0

    def hessian(vector, damped=False):
        nonlocal products
        if time.monotonic() >= deadline:
            raise TimeBudget
        direction = torch.as_tensor(np.asarray(vector), dtype=torch.float64)
        result, = torch.autograd.grad(gradient_graph, parameters,
                                      grad_outputs=direction, retain_graph=True)
        products += 1
        result = result.detach().numpy().copy()
        if damped:
            result += ridge * vector
        return result

    check_record = None
    if check:
        rng = np.random.default_rng(711 + site)
        p, q = rng.normal(size=start.shape), rng.normal(size=start.shape)
        p /= np.linalg.norm(p)
        q /= np.linalg.norm(q)
        hp, hq = hessian(p), hessian(q)
        symmetry_error = abs(np.dot(p, hq) - np.dot(q, hp))
        shift = 1e-3 * p
        changed = list(fixed)
        changed[site] = unpack_core(torch.tensor(start + shift), shape, site)
        actual = float(objective.value(changed, role).detach())
        predicted = before + np.dot(gradient, shift) + .5e-6 * np.dot(p, hp)
        quadratic_error = abs(actual - predicted)
        norm = float(tt_inner(fixed, fixed).real.detach())
        gauge_error = abs(norm - float(np.vdot(cores[site], cores[site]).real))
        assert symmetry_error < 1e-8 and quadratic_error < 2e-10 and gauge_error < 2e-10
        check_record = {"hessian_symmetry_error": symmetry_error,
                        "quadratic_model_error": quadratic_error,
                        "mixed_gauge_norm_error": gauge_error}

    if np.linalg.norm(gradient) < 1e-10:
        return {"before": before, "after": before, "accepted": False,
                "cg_status": 0, "cg_iterations": 0, "hessian_products": products,
                "gradient_before": float(np.linalg.norm(gradient)), "check": check_record}

    iterations = 0
    def callback(_):
        nonlocal iterations
        iterations += 1
    operator = LinearOperator((start.size, start.size), matvec=lambda v: hessian(v, True), dtype=float)
    step, status = cg(operator, -gradient, rtol=cg_rtol, atol=1e-12,
                      maxiter=min(cg_maxiter, start.size), callback=callback)
    hstep = hessian(step)
    linear, curvature = float(np.dot(gradient, step)), float(np.dot(step, hstep))
    alpha = min(1., -linear / curvature) if linear < 0 and curvature > 0 else 0.
    best_value, selected = before, None
    # Local solves can be incomplete or numerically singular. Evaluate the
    # actual complete objective and preserve the existing physical trial.
    for _ in range(10):
        if not alpha:
            break
        candidate = unpack_core(torch.tensor(start + alpha * step), shape, site).numpy()
        trial = list(cores)
        trial[site] = candidate
        trial_value = float_value(trial, objective, role)
        if np.isfinite(trial_value) and trial_value < best_value:
            best_value, selected = trial_value, candidate
            break
        alpha *= .5
    if selected is not None:
        cores[site] = selected
    return {"before": before, "after": best_value, "accepted": selected is not None,
            "cg_status": int(status), "cg_iterations": iterations,
            "hessian_products": products, "gradient_before": float(np.linalg.norm(gradient)),
            "gradient_predicted_after": float(np.linalg.norm(gradient + alpha * hstep)) if selected is not None else float(np.linalg.norm(gradient)),
            "step_scale": alpha if selected is not None else 0., "check": check_record}


def optimize_pair_member(cores, objective, role, args, history, started):
    initial = float_value(cores, objective, role)
    best_value, best_cores = initial, [core.copy() for core in cores]
    cores = center_zero(cores)
    deadline = time.monotonic() + args.seconds_per_role
    timed_out, completed = False, 0
    for sweep in range(args.sweeps):
        sweep_before = best_value
        schedule = [("right", site) for site in range(objective.span)]
        schedule += [("left", site) for site in range(objective.span - 2, -1, -1)]
        for direction, site in schedule:
            if direction == "left":
                move_left(cores, site + 1)
            try:
                result = solve_core(cores, site, objective, role,
                                    cg_rtol=args.cg_rtol, cg_maxiter=args.cg_maxiter,
                                    ridge=args.ridge, deadline=deadline,
                                    check=args.check and sweep == 0 and direction == "right" and site == objective.span // 2)
            except TimeBudget:
                timed_out = True
                break
            value = result["after"]
            if value < best_value:
                best_value, best_cores = value, [core.copy() for core in cores]
            row = {"role": role, "sweep": sweep + 1, "direction": direction, "site": site,
                   **result, "elapsed_seconds": round(time.monotonic() - started, 3)}
            history.append(row)
            if direction == "right" and site < objective.span - 1:
                move_right(cores, site)
        completed += not timed_out
        print(json.dumps({"role": role, "sweep": sweep + 1, "objective": best_value,
                          "improvement": sweep_before - best_value, "timed_out": timed_out,
                          "elapsed_seconds": round(time.monotonic() - started, 3)}), flush=True)
        if timed_out or sweep_before - best_value < args.sweep_tolerance:
            break
    final = float_value(best_cores, objective, role)
    assert final <= initial + 2e-12
    return best_cores, {"initial_objective": initial, "final_objective": final,
                       "improvement": initial - final, "completed_sweeps": completed,
                       "timed_out": timed_out}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed-npz", type=Path, required=True)
    parser.add_argument("--seed-metadata", type=Path)
    parser.add_argument("--t")
    parser.add_argument("--z")
    parser.add_argument("--sweeps", type=int, default=3)
    parser.add_argument("--cg-rtol", type=float, default=1e-8)
    parser.add_argument("--cg-maxiter", type=int, default=160)
    parser.add_argument("--ridge", type=float, default=1e-10)
    parser.add_argument("--sweep-tolerance", type=float, default=1e-10)
    parser.add_argument("--seconds-per-role", type=float, default=90)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    metadata_path = args.seed_metadata or args.seed_npz.with_suffix(".json")
    metadata = json.loads(metadata_path.read_text())
    t, z = args.t or metadata["t"], args.z or metadata["z"]
    with np.load(args.seed_npz) as archive:
        span = len([key for key in archive if key.startswith("primal_")])
        pair = {role: [archive[f"{role}_{site}"] for site in range(span)] for role in ("primal", "dual")}
    if args.sweeps < 1 or args.cg_maxiter < 1 or args.seconds_per_role <= 0:
        parser.error("sweep, iteration, and time budgets must be positive")
    if args.cg_rtol <= 0 or args.ridge < 0 or args.sweep_tolerance < 0:
        parser.error("require positive CG tolerance and nonnegative ridge/sweep tolerance")
    if not F(t) or F(z) <= 0:
        parser.error("require nonzero t and positive z")
    objective = Objective(span, t, z)
    started, history, result = time.monotonic(), [], {}
    for role in ("primal", "dual"):
        pair[role], result[role] = optimize_pair_member(pair[role], objective, role, args, history, started)
    final_primal, final_dual = result["primal"]["final_objective"], -result["dual"]["final_objective"]
    npz_path = args.output.with_suffix(".npz")
    np.savez_compressed(npz_path, **{f"{role}_{site}": core for role, cores in pair.items() for site, core in enumerate(cores)})
    output = {"t": t, "z": z, "span": span,
              "bond": max(core.shape[2] for cores in pair.values() for core in cores),
              "eta": objective.eta, "final_primal": final_primal, "final_dual": final_dual,
              "memory_lower_numeric": objective.prefactor * max(0, final_dual),
              "memory_upper_numeric": objective.prefactor * final_primal,
              "seed_npz": str(args.seed_npz), "seed_metadata": str(metadata_path),
              "floating_core_archive": str(npz_path),
              "sweeps_requested": args.sweeps, "cg_rtol": args.cg_rtol,
              "cg_maxiter": args.cg_maxiter, "ridge": args.ridge,
              "seconds_per_role": args.seconds_per_role,
              "optimization": result, "history": history,
              "elapsed_seconds": round(time.monotonic() - started, 3),
              "scope": "Monotone floating corewise trial selection; exact full-residual certification required."}
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: output[key] for key in ("span", "bond", "final_primal", "final_dual", "memory_lower_numeric", "memory_upper_numeric", "elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    main()
