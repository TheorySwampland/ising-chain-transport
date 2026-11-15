# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
"""Tensor correctors for the zero-momentum current atom, with full residuals.

The source is j=YZ-ZY, with norm squared two. The objective is
||j-delta_0 Qv||^2 + lambda ||Qv||^2. Momentum is zero throughout;
there is no memory prefactor and no eta=4t^2 z/(1+t^2) substitution.
Only initialization may read a dense support-ten vector. Optimization uses
TT cores and the complete support-R+1 action from tensor_optimizer.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import time

PROCESS_STARTED = time.monotonic()

import numpy as np
import torch

from current_moment import G, H
from tensor_optimizer import Objective, canonicalize, coefficient, tensor, tt_inner, tt_svd
from tensor_core_optimizer import float_value
from tensor_two_core_optimizer import optimize_member


class AtomObjective(Objective):
    def __init__(self, span, regularizer):
        super().__init__(span, "0", "1")
        self.regularizer_exact = F(regularizer)
        self.regularizer = float(self.regularizer_exact)

    def components(self, cores):
        raw = self.raw_action(cores)
        raw_norm = torch.zeros((), dtype=torch.float64)
        for i, (factor, left) in enumerate(raw):
            raw_norm = raw_norm + abs(factor)**2 * tt_inner(left, left).real
            for other, right in raw[i + 1:]:
                raw_norm = raw_norm + 2 * (complex(factor).conjugate() * other * tt_inner(left, right)).real
        derivative_source = sum(factor * (coefficient(value, 14) - coefficient(value, 11))
                                for factor, value in raw)
        energy = coefficient(cores, 15) + float(G) * coefficient(cores, 1) + float(H) * coefficient(cores, 3)
        norm = tt_inner(cores, cores).real - abs(energy)**2 / self.chi
        residual = 2 - 2 * derivative_source.real + raw_norm
        value = residual + self.regularizer * norm
        return {"objective": value, "residual_norm_squared": residual,
                "projected_norm_squared": norm, "derivative_norm_squared": raw_norm,
                "derivative_source": derivative_source,
                "energy_overlap": energy}

    def value(self, cores, role="primal"):
        return self.components(cores)["objective"]


def statistics(cores, objective):
    with torch.no_grad():
        values = objective.components([tensor(core) for core in cores])
    result = {name: float(values[name].real) for name in
              ("objective", "residual_norm_squared", "projected_norm_squared", "derivative_norm_squared")}
    result["normalized_atom_upper_numeric"] = result["residual_norm_squared"] / 2
    result["derivative_source"] = [float(values["derivative_source"].real), float(values["derivative_source"].imag)]
    result["energy_overlap_absolute"] = abs(complex(values["energy_overlap"]))
    return result


def scalar_rescale(cores, objective):
    with torch.no_grad():
        values = objective.components([tensor(core) for core in cores])
        denominator = values["derivative_norm_squared"] + objective.regularizer * values["projected_norm_squared"]
        scale = complex(values["derivative_source"].conj() / denominator)
    result = [np.array(core, copy=True) for core in cores]
    result[-1] *= scale
    result = canonicalize(result)
    if float_value(result, objective, "primal") >= float_value(cores, objective, "primal"):
        return [np.array(core, copy=True) for core in cores], complex(1)
    return result, scale


def primitive_seed(path, bond):
    with np.load(path, allow_pickle=False) as archive:
        words = archive["word"]
        span = max((int(word).bit_length() + 1) // 2 for word in words)
        dense = np.zeros(3 * 4**(span - 1))
        indices = 3 * (words >> 2) + (words & 3) - 1
        dense[indices] = np.asarray(archive["numerator"], dtype=float) / int(archive["denominator"])
    original_norm_squared = float(np.vdot(dense, dense).real)
    cores = tt_svd(dense, span, bond)
    return cores, {"source_primitive": str(path), "source_span": span,
                   "source_terms": len(words), "source_norm_squared_numeric": original_norm_squared,
                   "initialization_dense_dimension": len(dense), "compression_bond": bond}


def source_check():
    objective = AtomObjective(2, "0")
    scale = -float(H / (2 * (G * G + H * H)))
    dense = np.zeros(12)
    dense[3 * (13 >> 2) + (13 & 3) - 1] = scale
    dense[3 * (7 >> 2) + (7 & 3) - 1] = -scale
    cores = tt_svd(dense, 2, 2)
    actual = statistics(cores, objective)["normalized_atom_upper_numeric"]
    expected = float(G * G / (G * G + H * H))
    assert abs(actual - expected) < 2e-14
    return {"analytic_span_two_atom_bound": expected, "tt_value": actual,
            "absolute_error": abs(actual - expected)}


def save_cores(path, cores):
    np.savez_compressed(path, **{f"primitive_{site}": core for site, core in enumerate(cores)})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    seed = parser.add_mutually_exclusive_group(required=True)
    seed.add_argument("--primitive", type=Path)
    seed.add_argument("--seed-npz", type=Path)
    parser.add_argument("--span", type=int)
    parser.add_argument("--initial-bond", type=int, default=64)
    parser.add_argument("--max-bond", type=int, default=64)
    parser.add_argument("--regularizer", default="1e-8")
    parser.add_argument("--sweeps", type=int, default=2)
    parser.add_argument("--cg-rtol", type=float, default=1e-8)
    parser.add_argument("--cg-maxiter", type=int, default=120)
    parser.add_argument("--ridge", type=float, default=1e-10)
    parser.add_argument("--seconds-per-role", type=float, default=300)
    parser.add_argument("--truncation-backtracks", type=int, default=5)
    parser.add_argument("--minimum-improvement", type=float, default=1e-12)
    parser.add_argument("--sweep-tolerance", type=float, default=1e-9)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    seed_output = args.output.with_name(args.output.stem + "-seed").with_suffix(".npz")
    if any(path.exists() for path in (args.output, args.output.with_suffix(".npz"), seed_output)):
        parser.error("Refusing to replace a retained result, selected core archive, or seed archive")
    if min(args.initial_bond, args.max_bond, args.sweeps, args.cg_maxiter) < 1 or args.seconds_per_role <= 0:
        parser.error("positive rank, sweep, iteration, and time budgets required")
    if F(args.regularizer) < 0:
        parser.error("regularizer must be nonnegative")
    check = source_check()
    started = PROCESS_STARTED
    if args.primitive:
        cores, seed_metadata = primitive_seed(args.primitive, args.initial_bond)
    else:
        with np.load(args.seed_npz, allow_pickle=False) as archive:
            span = len([name for name in archive if name.startswith("primitive_")])
            cores = [archive[f"primitive_{site}"] for site in range(span)]
        seed_metadata = {"source_core_archive": str(args.seed_npz), "source_span": len(cores),
                         "initialization_dense_dimension": 0}
    seed_span = len(cores)
    if args.span is not None:
        if args.span < seed_span:
            parser.error("support continuation may not shorten a saved seed")
        identity = np.array([1, 0, 0, 0], complex).reshape(1, 4, 1)
        cores += [identity.copy() for _ in range(args.span - seed_span)]
    span = len(cores)
    if max(core.shape[2] for core in cores) > args.max_bond:
        parser.error("max bond must accommodate the preserved initial cores")
    objective = AtomObjective(span, args.regularizer)
    compressed = statistics(cores, objective)
    cores, scale = scalar_rescale(cores, objective)
    initial = statistics(cores, objective)
    initial_cores = [core.copy() for core in cores]
    seed_path = args.output.with_name(args.output.stem + "-seed").with_suffix(".npz")
    save_cores(seed_path, cores)
    print(json.dumps({"stage": "seed", "span": span, "max_bond": args.max_bond,
                      "compressed": compressed, "rescaled": initial,
                      "initialization_seconds": time.monotonic() - started}), flush=True)
    history = []
    requested_seconds = args.seconds_per_role
    # Reserve a small amount for the final full objective and checkpoint.
    args.seconds_per_role = max(0.001, requested_seconds - (time.monotonic() - started) - 2)
    selected, optimization = optimize_member(cores, objective, "primal", args, history, started)
    final = statistics(selected, objective)
    # The actual atom bound is the unregularized residual. Keep the seed if
    # regularizer tradeoffs make that quantity worse despite a lower cost.
    selected_from = "optimized"
    if final["residual_norm_squared"] > initial["residual_norm_squared"]:
        selected, final, selected_from = initial_cores, initial, "preserved_seed"
    npz_path = args.output.with_suffix(".npz")
    save_cores(npz_path, selected)
    output = {"source": "j=YZ-ZY", "momentum": "0", "span": span,
              "seed_span": seed_span, "identity_padding_sites": span - seed_span,
              "lambda": str(F(args.regularizer)), "max_bond": args.max_bond,
              "bond": max(core.shape[2] for core in selected),
              "seed": seed_metadata, "compressed_before_rescaling": compressed,
              "initial_rescaling": [scale.real, scale.imag], "initial": initial,
              "optimization": optimization, "selected_from": selected_from,
              "final_residual_norm_squared": final["residual_norm_squared"],
              "final_projected_norm_squared": final["projected_norm_squared"],
              "final_objective": final["objective"],
              "normalized_atom_upper_numeric": final["normalized_atom_upper_numeric"],
              "final_components": final, "source_check": check,
              "full_residual_span_bound": span + 1,
              "source_npz": str(npz_path), "preserved_seed_npz": str(seed_path),
              "history": history, "sweeps_requested": args.sweeps,
              "cg_maxiter": args.cg_maxiter, "cg_rtol": args.cg_rtol,
              "ridge": args.ridge, "seconds_per_role": requested_seconds,
              "optimization_budget_seconds": args.seconds_per_role,
              "elapsed_seconds": time.monotonic() - started,
              "scope": "Numeric tensor trial selection for zero-frequency atom; independent dyadic full-residual certificate required. No zero-atom or diffusion theorem."}
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: output[key] for key in
                     ("span", "bond", "selected_from", "normalized_atom_upper_numeric", "elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    main()
