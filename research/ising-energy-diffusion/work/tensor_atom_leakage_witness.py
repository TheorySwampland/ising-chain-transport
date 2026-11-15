# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
"""One cap-32 zip-up compression diagnostic for reflection-even leakage."""

import json
from pathlib import Path
import resource
import time

import numpy as np
import torch

from tensor_current_atom import AtomObjective
from tensor_optimizer import tensor
from tensor_atom_symmetry import exact_span, reverse, contraction


def zip_sum(terms, cap, deadline):
    span = len(terms[0][1])
    carries = [np.array([[factor]], complex) for factor, _ in terms]
    result = []
    largest = 0
    for site in range(span):
        if time.monotonic() > deadline:
            raise TimeoutError("Two-minute compression budget reached")
        blocks = [np.einsum("ab,bsc->asc", carry, cores[site]).reshape(carry.shape[0] * 4, -1)
                  for carry, (_, cores) in zip(carries, terms)]
        left = carries[0].shape[0]
        if site == span - 1:
            final = sum(block[:, 0] for block in blocks).reshape(left, 4, 1)
            result.append(final)
            break
        matrix = np.concatenate(blocks, axis=1)
        largest = max(largest, matrix.size)
        u, singular, vh = np.linalg.svd(matrix, full_matrices=False)
        rank = min(cap, len(singular))
        core = u[:, :rank].reshape(left, 4, rank)
        if site == 0:
            core[:, 0, :] = 0
        result.append(core)
        transfer = singular[:rank, None] * vh[:rank]
        carries = []
        offset = 0
        for block in blocks:
            width = block.shape[1]
            carries.append(transfer[:, offset:offset + width])
            offset += width
    return result, largest


def main():
    root = Path(__file__).parent
    source = root / "tensor-current-atom-span-twelve-cap-sixty-four.npz"
    output = root / "tensor-current-atom-leakage-witness-cap-thirty-two.json"
    if output.exists() or output.with_suffix(".npz").exists():
        raise FileExistsError("Refusing to overwrite witness diagnostic")
    with np.load(source, allow_pickle=False) as archive:
        cores = [archive[f"primitive_{site}"] for site in range(12)]
    objective = AtomObjective(12, "0")
    with torch.no_grad():
        raw = [(complex(factor), [core.numpy() for core in branch])
               for factor, branch in objective.raw_action([tensor(core) for core in cores])]
    started = time.monotonic()
    identity = np.array([1, 0, 0, 0], complex).reshape(1, 4, 1)
    span = 13
    sectors = [[exact_span(branch, length) for _, branch in raw] for length in range(1, span + 1)]
    terms = []
    for length, pieces in enumerate(sectors, 1):
        for i, piece in enumerate(pieces):
            if piece is None:
                continue
            padded = piece + [identity] * (span - length)
            reflected = reverse(piece) + [identity] * (span - length)
            terms.extend(((raw[i][0] / 2, padded), (raw[i][0] / 2, reflected)))
    witness, largest = zip_sum(terms, 32, started + 120)
    norm = contraction(witness, witness).real
    reflected_norm = 0.0
    direct_overlap = sum(factor * contraction(witness, branch) for factor, branch in raw)
    reflected_overlap = 0j
    for length, pieces in enumerate(sectors, 1):
        w = exact_span(witness, length)
        if w is None:
            continue
        reflected = reverse(w)
        reflected_norm += contraction(w, reflected).real
        for i, piece in enumerate(pieces):
            if piece is not None:
                reflected_overlap += raw[i][0] * contraction(reflected, piece)
    even_norm = (norm + reflected_norm) / 2
    overlap = (direct_overlap + reflected_overlap) / 2
    lower = abs(overlap)**2 / even_norm if even_norm > 0 else 0.0
    known_leakage = 0.009951985112164774
    assert lower <= known_leakage + 2e-9
    np.savez_compressed(output.with_suffix(".npz"), **{f"witness_{site}": core for site, core in enumerate(witness)})
    result = {"source": str(source), "raw_witness_bond_cap": 32,
              "raw_witness_bond": max(core.shape[2] for core in witness),
              "projected_witness_recipe": "psi_even=(psi_raw+canonical_reflection(psi_raw))/2",
              "lazy_target_terms": len(terms), "largest_zip_matrix_entries": largest,
              "raw_norm_squared": norm, "reflection_inner": reflected_norm,
              "even_norm_squared": even_norm,
              "even_derivative_overlap": [overlap.real, overlap.imag],
              "captured_leakage_numeric": lower, "total_leakage_numeric": known_leakage,
              "capture_fraction": lower / known_leakage,
              "required_leakage": 0.00572908,
              "sufficient_numeric": lower > 0.00572908,
              "elapsed_seconds": time.monotonic() - started,
              "peak_rss_platform_units": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "scope": "One floating compression witness, no optimizer and no exact certificate; no raw bond claim for its reflected lazy sum."}
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
