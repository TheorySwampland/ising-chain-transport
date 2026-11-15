# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
"""Floating symmetry diagnostic for one retained current-atom tensor trial.

No optimizer and no complete-support coefficient basis is used. Reflection
contractions split the full derivative into exact-span sectors. A separate
bounded short-word probe selects disjoint reflection orbits for cheap exact
certification by tensor_atom_symmetry_probe.py.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

import numpy as np
import torch

from tensor_current_atom import AtomObjective
from tensor_optimizer import tensor, tt_inner


def trim(cores):
    """Remove bond states with no exactly nonzero boundary-to-boundary path."""
    edges = [np.any(core != 0, axis=1) for core in cores]
    forward = [np.ones(1, dtype=bool)]
    for edge in edges:
        forward.append(np.any(edge[forward[-1]], axis=0))
    backward = [None] * (len(cores) + 1)
    backward[-1] = np.ones(1, dtype=bool)
    for site in range(len(cores) - 1, -1, -1):
        backward[site] = np.any(edges[site][:, backward[site + 1]], axis=1)
    keep = [a & b for a, b in zip(forward, backward)]
    if any(not np.any(mask) for mask in keep):
        return None
    return [core[keep[site]][:, :, keep[site + 1]] for site, core in enumerate(cores)]


def exact_span(cores, span):
    tail = np.ones(1, complex)
    for core in reversed(cores[span:]):
        tail = core[:, 0, :] @ tail
    last = np.einsum("asb,b->as", cores[span - 1], tail)[:, :, None]
    last[:, 0, :] = 0
    return trim([*cores[:span - 1], last])


def reverse(cores):
    return [core.transpose(2, 1, 0) for core in reversed(cores)]


def parity(cores):
    signs = np.array([1, 1, -1, 1]).reshape(1, 4, 1)
    return [core * signs for core in cores]


def contraction(left, right):
    with torch.no_grad():
        return complex(tt_inner([tensor(core) for core in left], [tensor(core) for core in right]))


def work_estimate(left, right):
    return sum(4 * (a.shape[0] * b.shape[0] * b.shape[2]
                    + a.shape[0] * a.shape[2] * b.shape[2])
               for a, b in zip(left, right))


def reverse_word(word):
    result = 0
    while word:
        result = 4 * result + (word & 3)
        word >>= 2
    return result


def short_coefficients(cores, span):
    """Only the chosen short-word probe, not the full physical support."""
    tail = np.ones(1, complex)
    for core in reversed(cores[span:]):
        tail = core[:, 0, :] @ tail
    last = np.einsum("asb,b->as", cores[span - 1], tail)[:, :, None]
    prefix = [*cores[:span - 1], last]
    value = prefix[0][0]
    for core in prefix[1:]:
        value = np.tensordot(value, core, axes=([-1], [0]))
    return value[..., 0].reshape(-1, order="F")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-npz", type=Path, required=True)
    parser.add_argument("--metadata", type=Path)
    parser.add_argument("--short-span", type=int, default=8)
    parser.add_argument("--max-probe-orbits", type=int, default=256)
    parser.add_argument("--reference", type=float, default=0.2655927718460583)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--orbit-output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists() or args.orbit_output.exists():
        parser.error("Refusing to overwrite a retained symmetry diagnostic")
    metadata = json.loads((args.metadata or args.from_npz.with_suffix(".json")).read_text())
    span = metadata["span"]
    if not 2 <= args.short_span <= span:
        parser.error("short probe span must be between two and the primitive span")
    with np.load(args.from_npz, allow_pickle=False) as archive:
        cores = [archive[f"primitive_{site}"] for site in range(span)]
    objective = AtomObjective(span, "0")
    with torch.no_grad():
        values = objective.components([tensor(core) for core in cores])
        raw = [(complex(factor), [core.numpy() for core in branch])
               for factor, branch in objective.raw_action([tensor(core) for core in cores])]
    d = float(values["derivative_norm_squared"])
    source = float(values["derivative_source"].real)
    raw_bound = (2 - 2 * source + d) / 2
    started = time.monotonic()
    sectors = [[exact_span(branch, length) for _, branch in raw] for length in range(1, span + 2)]
    candidates = [(work_estimate(branch, reverse(branch)), length, i)
                  for length, pieces in enumerate(sectors, 1)
                  for i, branch in enumerate(pieces) if branch is not None]
    _, profile_length, profile_i = max(candidates)
    test = sectors[profile_length - 1][profile_i]
    clock = time.monotonic()
    profile_value = contraction(test, reverse(test))
    profile_seconds = time.monotonic() - clock
    print(json.dumps({"stage": "profile", "span": profile_length, "branch": profile_i,
                      "seconds": profile_seconds,
                      "maximum_trimmed_bond": max(core.shape[2] for core in test)}), flush=True)
    totals = {"norm": 0.0, "reflection": 0.0, "parity_reflection": 0.0}
    sector_record = []
    for length, pieces in enumerate(sectors, 1):
        row = {"span": length, "norm": 0.0, "reflection": 0.0, "parity_reflection": 0.0}
        for i, left in enumerate(pieces):
            if left is None:
                continue
            for j in range(i, len(pieces)):
                if pieces[j] is None:
                    continue
                right = reverse(pieces[j])
                weight = raw[i][0].conjugate() * raw[j][0]
                factor = 1 if i == j else 2
                row["norm"] += factor * (weight * contraction(left, pieces[j])).real
                for name, transformed in (("reflection", right), ("parity_reflection", parity(right))):
                    val = profile_value if name == "reflection" and i == j == profile_i and length == profile_length else contraction(left, transformed)
                    row[name] += factor * (weight * val).real
        for name in totals:
            totals[name] += row[name]
        row["reflection_leakage"] = (row["norm"] + row["reflection"]) / 2
        sector_record.append(row)
    assert abs(totals["norm"] - d) < 2e-10
    y = 0.0
    for i, (ci, left) in enumerate(raw):
        for j in range(i, len(raw)):
            cj, right = raw[j]
            y += (1 if i == j else 2) * (ci.conjugate() * cj * contraction(left, parity(right))).real
    projected_d = (d - y - totals["reflection"] + totals["parity_reflection"]) / 4
    reflection_d = (d - totals["reflection"]) / 2
    even_y_d = (d - y) / 2
    projected_bound = (2 - 2 * source + projected_d) / 2
    coefficient = sum(factor * short_coefficients(branch, args.short_span) for factor, branch in raw)
    direct_short_reflection = sum((coefficient[word].conjugate() * coefficient[reverse_word(word)]).real
                                  for word in range(1, len(coefficient)) if word & 3)
    sector_short_reflection = sum(row["reflection"] for row in sector_record[:args.short_span])
    assert abs(direct_short_reflection - sector_short_reflection) < 2e-10
    probes = []
    for word in range(1, len(coefficient)):
        if not word & 3:
            continue
        reflected = reverse_word(word)
        if word > reflected:
            continue
        leakage = abs(coefficient[word])**2 if word == reflected else abs(coefficient[word] + coefficient[reflected])**2 / 2
        if leakage > 1e-24:
            probes.append((float(leakage), word, reflected))
    probes.sort(reverse=True)
    selected = probes[:args.max_probe_orbits]
    leakage = sum(row[0] for row in selected)
    upper_d = d - leakage
    result = {
        "source_numpy_archive": str(args.from_npz), "primitive_span": span,
        "full_derivative_span": span + 1,
        "raw_atom_bound": raw_bound, "raw_derivative_norm_squared": d,
        "source_derivative_overlap": source,
        "parity_inner": y, "reflection_inner": totals["reflection"],
        "parity_reflection_inner": totals["parity_reflection"],
        "even_y_atom_bound": (2 - 2 * source + even_y_d) / 2,
        "reflection_odd_atom_bound": (2 - 2 * source + reflection_d) / 2,
        "joint_projected_atom_bound": projected_bound,
        "joint_projected_rescaling_atom_bound": 1 - source**2 / (2 * projected_d),
        "total_reflection_leakage": (d + totals["reflection"]) / 2,
        "short_probe_span": args.short_span, "short_probe_orbit_count": len(probes),
        "selected_probe_orbit_count": len(selected), "selected_probe_leakage": leakage,
        "selected_probe_atom_bound": raw_bound - leakage / 2,
        "selected_probe_rescaling_atom_bound": 1 - source**2 / (2 * upper_d),
        "reference_bound": args.reference,
        "profile": {"span": profile_length, "branch": profile_i, "seconds": profile_seconds,
                    "maximum_trimmed_bond": max(core.shape[2] for core in test)},
        "span_partition_norm_error": abs(totals["norm"] - d),
        "short_reflection_permutation_error": abs(direct_short_reflection - sector_short_reflection),
        "sector": sector_record, "selected_probe": [
            {"word": w, "reverse": r, "leakage": loss} for loss, w, r in selected],
        "elapsed_seconds": time.monotonic() - started,
        "scope": "Floating post-projection diagnostic only; exact selected-orbit certificate is separate. No optimizer or full-support dense basis."}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    args.orbit_output.write_text(json.dumps([[w, r] for _, w, r in selected]) + "\n")
    print(json.dumps({key: result[key] for key in ("raw_atom_bound", "joint_projected_atom_bound",
                     "joint_projected_rescaling_atom_bound", "total_reflection_leakage",
                     "selected_probe_leakage", "selected_probe_rescaling_atom_bound", "elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    main()
