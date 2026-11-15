# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
"""Fresh final-pair core gradients in the projected local Gram metric.

This performs no optimization. The reported local-gain estimates evaluate a
mathematical upper-bound formula in binary64; they are not new exact response
certificates. Near-null Gram modes are reported as unresolved, never discarded
by a pseudoinverse threshold.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

import numpy as np
import torch

from tensor_core_optimizer import center_zero, move_right, pack_core, unpack_core
from tensor_optimizer import CHI, G, H, Objective, coefficient, tensor


def energy_embedding(cores, site):
    """f=V_j^dagger q, so <q,V_j x>=f^dagger x."""
    f = np.zeros_like(cores[site])
    for word, weight in ((15, 1.), (1, float(G)), (3, float(H))):
        left, right = np.ones((1, 1), complex), np.ones((1, 1), complex)
        for i in range(site):
            left = left @ cores[i][:, (word >> (2 * i)) & 3, :]
        for i in range(len(cores) - 1, site, -1):
            right = cores[i][:, (word >> (2 * i)) & 3, :] @ right
        f[:, (word >> (2 * site)) & 3, :] += weight * np.outer(left.ravel(), right.ravel()).conj()
    return (f[:, 1:, :] if site == 0 else f).ravel()


def isometry_error(cores, site):
    left, right = np.ones((1, 1), complex), np.ones((1, 1), complex)
    for core in cores[:site]:
        left = np.einsum("asx,ab,bsy->xy", core.conj(), left, core, optimize=True)
    for core in reversed(cores[site + 1:]):
        right = np.einsum("asx,xy,bsy->ab", core.conj(), right, core, optimize=True)
    dl = np.linalg.norm(left - np.eye(left.shape[0]), ord=2)
    dr = np.linalg.norm(right - np.eye(right.shape[0]), ord=2)
    # ||L tensor I tensor R-I|| <= dl+dr+dl*dr.
    return float(dl + dr + dl * dr)


def diagnose(cores, objective, role):
    cores, rows = center_zero(cores), []
    for site in range(len(cores)):
        start, shape = pack_core(cores[site], site)
        parameters = torch.tensor(start, dtype=torch.float64, requires_grad=True)
        fixed = [tensor(core) for core in cores]
        fixed[site] = unpack_core(parameters, shape, site)
        value = objective.value(fixed, role)
        real_gradient, = torch.autograd.grad(value, parameters)
        size = start.size // 2
        gradient = real_gradient[:size].numpy() + 1j * real_gradient[size:].numpy()
        f = energy_embedding(cores, site)
        active = (cores[site][:, 1:, :] if site == 0 else cores[site]).ravel()
        overlap = sum(weight * complex(coefficient(fixed, word).detach())
                      for word, weight in ((15, 1.), (1, float(G)), (3, float(H))))
        overlap_error = abs(overlap - np.vdot(f, active))
        assert overlap_error < 1e-11
        f_squared = float(np.vdot(f, f).real)
        lam = 1 - f_squared / float(CHI)
        iso_error = isometry_error(cores, site)
        row = {"site": site, "complex_core_dimension": size,
               "gram_nontrivial_eigenvalue": lam,
               "isometry_error_estimate": iso_error,
               "energy_embedding_error": overlap_error,
               "fresh_gradient_norm": float(np.linalg.norm(gradient))}
        # A small positive eigenvalue is never silently set to zero. This
        # diagnostic cannot establish an exact null using floating QR alone.
        if lam <= max(100 * iso_error, 100 * np.finfo(float).eps):
            row.update(status="Gram positivity or exact-null status unresolved",
                       gram_nonzero_minimum=None, whitened_gradient_norm_squared=None,
                       local_gain_upper_estimate=None)
        else:
            if f_squared:
                direction = f / np.sqrt(f_squared)
                parallel = np.vdot(direction, gradient)
                perpendicular = gradient - direction * parallel
                whitened_squared = float(np.vdot(perpendicular, perpendicular).real
                                         + abs(parallel)**2 / lam)
            else:
                parallel = 0.
                whitened_squared = float(np.vdot(gradient, gradient).real)
            row.update(status="positive Gram mode numerically resolved",
                       gram_nonzero_minimum=lam, exact_null_mode_used=False,
                       gradient_energy_parallel_norm=float(abs(parallel)),
                       whitened_gradient_norm_squared=whitened_squared,
                       whitened_gradient_norm=float(np.sqrt(whitened_squared)),
                       local_gain_upper_estimate=whitened_squared / (4 * objective.eta),
                       physical_local_gain_upper_estimate=objective.prefactor * whitened_squared / (4 * objective.eta))
        rows.append(row)
        if site < len(cores) - 1:
            move_right(cores, site)
    resolved = all(row["local_gain_upper_estimate"] is not None for row in rows)
    return {"core": rows, "all_gram_modes_resolved": resolved,
            "minimum_positive_gram_eigenvalue": min(row["gram_nontrivial_eigenvalue"] for row in rows),
            "max_fresh_gradient_norm": max(row["fresh_gradient_norm"] for row in rows),
            "max_local_gain_upper_estimate": max(row["local_gain_upper_estimate"] for row in rows) if resolved else None,
            "sum_local_gain_upper_estimate": sum(row["local_gain_upper_estimate"] for row in rows) if resolved else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed-npz", type=Path, required=True)
    parser.add_argument("--metadata", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    metadata = json.loads((args.metadata or args.seed_npz.with_suffix(".json")).read_text())
    span = metadata["span"]
    objective = Objective(span, metadata["t"], metadata["z"])
    started = time.monotonic()
    with np.load(args.seed_npz) as archive:
        pair = {role: [archive[f"{role}_{site}"] for site in range(span)] for role in ("primal", "dual")}
    result = {role: diagnose(cores, objective, role) for role, cores in pair.items()}
    resolved = all(row["all_gram_modes_resolved"] for row in result.values())
    width = metadata["memory_upper_numeric"] - metadata["memory_lower_numeric"]
    max_pair_gain = objective.prefactor * sum(row["max_local_gain_upper_estimate"] for row in result.values()) if resolved else None
    sum_pair_gain = objective.prefactor * sum(row["sum_local_gain_upper_estimate"] for row in result.values()) if resolved else None
    output = {"input_archive": str(args.seed_npz), "t": metadata["t"], "z": metadata["z"],
              "span": span, "bond": metadata["bond"], "eta": objective.eta,
              "local_gain_formula": "||G^(+1/2) gradient||^2/(4 eta)",
              "real_complex_convention": "packed real gradient equals [Re complex_gradient, Im complex_gradient]; no extra factor two",
              "null_policy": "Only an algebraically established exact null may be removed, with zero gradient along it. This floating diagnostic marks unresolved near-null cases instead of thresholding them.",
              "trial": result, "physical_interval_width": width,
              "max_one_core_per_trial_physical_gain_upper_estimate": max_pair_gain,
              "sum_snapshot_physical_local_gain_upper_estimate": sum_pair_gain,
              "max_pair_gain_over_width": max_pair_gain / width if resolved else None,
              "sum_snapshot_gain_over_width": sum_pair_gain / width if resolved else None,
              "elapsed_seconds": round(time.monotonic() - started, 3),
              "scope": "Floating evaluation of rigorous local-gap formula at one fixed final pair; no new optimization or exact interval. The sum is a diagnostic over one snapshot, not a bound on coupled or successive updates."}
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: output[key] for key in ("physical_interval_width", "max_one_core_per_trial_physical_gain_upper_estimate", "sum_snapshot_physical_local_gain_upper_estimate", "max_pair_gain_over_width", "sum_snapshot_gain_over_width", "elapsed_seconds")}, indent=2))


if __name__ == "__main__":
    main()
