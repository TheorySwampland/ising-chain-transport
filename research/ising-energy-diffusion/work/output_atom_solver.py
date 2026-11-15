# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""One complete two-output-source atom/window/Abel matrix calculation.

The raw sources have norm squared two; the exact certificate normalizes the
whole source matrix by sqrt(2), including every off-diagonal Gram entry.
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
from scipy.sparse.linalg import LinearOperator

from curvature_resolvent import RationalVector
from joint_descendant_certificate import encode_vector, decode_vector
from joint_descendant_solver import Basis, check_sector, matrix, norm_diagonal, solve


SOURCES = (RationalVector({33: 1, 18: 1}), RationalVector({45: 1, 30: 1}))
ETA = F(1, 10)
SPAN = 10


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def progress(stage, **values):
    print(json.dumps({"stage": stage, **values}), flush=True)


def summarize_existing(path):
    from output_atom_certificate import eigen_interval
    data = json.loads(path.read_text())
    cert = data["certificate"]
    matrix = lambda key: [[F(value) for value in row] for row in cert[key]]
    result = {"eta": data["eta"], "span": data["span"], "source": data["source"],
              "normalization": data["normalization"],
              "atom_original_upper": cert["original"]["atom_operator_norm_upper"],
              "atom_retuned_upper_exact": cert["retuned"]["atom_operator_norm_upper_rational"],
              "atom_retuned_upper": cert["retuned"]["atom_operator_norm_upper"],
              "worst_residual_direction": cert["retuned"]["worst_residual_direction_approx"],
              "atom_residual_gram_exact": cert["retuned"]["GE_exact"],
              "primitive_gram_exact": cert["retuned"]["GA_exact"],
              "window": cert["retuned"]["window"],
              "abel_lower_matrix_exact": cert["abel_dual_matrix_exact"],
              "abel_upper_matrix_exact": cert["abel_primal_matrix_exact"],
              "abel_lower_matrix_eigenvalue": eigen_interval(matrix("abel_dual_matrix_exact")),
              "abel_upper_matrix_eigenvalue": eigen_interval(matrix("abel_primal_matrix_exact")),
              "result": str(path), "result_sha256": fingerprint(path),
              "exact_archive": data["exact_archive"], "exact_archive_sha256": data["exact_archive_sha256"],
              "verification": data["verification"],
              "scope": "Actual two-output atom and window upper matrices; worst direction belongs to the residual bound. No atom lower bound or zero-atom conclusion."}
    output = path.with_name("output-atom-summary.json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    progress("summary_complete", result=str(output), new_solve=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, default=44)
    parser.add_argument("--seconds", type=float, default=300)
    parser.add_argument("--rtol", type=float, default=2e-10)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("output-atom-span-ten.json"))
    parser.add_argument("--summarize-existing", action="store_true")
    args = parser.parse_args()
    if args.summarize_existing:
        summarize_existing(args.output)
        return
    started = time.monotonic()
    progress("building", span=SPAN, full_derivative_span=SPAN+1, eta=str(ETA))
    domain = {"a": Basis(SPAN, True, 1), "b": Basis(SPAN, False, 1)}
    output = {"a": Basis(SPAN+1, True, 1), "b": Basis(SPAN+1, False, 1)}
    operators = {"a": matrix(domain["a"], output["b"], "delta"),
                 "b": matrix(domain["b"], output["a"], "delta")}
    for key in domain:
        assert output[key].representative[:len(domain[key])] == domain[key].representative
    matrix_bytes = sum(op.data.nbytes+op.indices.nbytes+op.indptr.nbytes for op in operators.values())
    build_seconds = time.monotonic()-started
    dimensions = {key: len(basis) for key, basis in domain.items()}
    output_dimensions = {key: len(basis) for key, basis in output.items()}
    progress("built", seconds=round(build_seconds, 3), sparse_matrix_bytes=matrix_bytes)
    numerical, solver, trials = {}, {}, {}
    eta_float = float(ETA)
    for role in ("a", "b"):
        action = operators[role]/eta_float
        size = len(domain[role])
        normal = LinearOperator((size, size), matvec=lambda v, op=action: v+op.T@(op@v), dtype=float)
        diagonal = 1+norm_diagonal(action)
        for column, source in enumerate(SOURCES):
            source_out = output["b"].coordinates(source)
            rhs = action.T@(source_out/np.sqrt(eta_float)) if role == "a" else source_out[:size]/np.sqrt(eta_float)
            value, report = solve(normal, rhs, diagonal, seed=None, tolerance=args.rtol,
                                   deadline=started+args.seconds, label=f"q{column+1} {'primitive' if role == 'a' else 'dual'}")
            selected = value/np.sqrt(eta_float)
            name = f"{role}{column+1}"
            numerical[name], solver[name] = selected, report
            trials[name] = domain[role].quantize(selected, args.bits)
    numerical_seconds = time.monotonic()-started
    arrays = dict(numerical)
    arrays.update({f"{role}_representative": np.asarray(basis.representative, dtype=np.uint64) for role, basis in domain.items()})
    npz = args.output.with_suffix(".npz")
    np.savez_compressed(npz, **arrays)
    del arrays, numerical, operators, domain, output, action, normal, diagonal
    gc.collect()
    progress("exact_matrix_certificate", numerical_seconds=round(numerical_seconds, 3))
    helper = Path(__file__).with_name("output_atom_certificate.py")
    if not helper.exists():
        progress("waiting_for_exact_helper", selected_numerical_archive=str(npz))
        deadline = time.monotonic()+180
        while not helper.exists() and time.monotonic() < deadline:
            time.sleep(1)
    from output_atom_certificate import certify
    certificate = certify(ETA, [trials["a1"], trials["a2"]], [trials["b1"], trials["b2"]])
    exact_path = args.output.with_suffix(".trial.json.gz")
    archive = {"eta": str(ETA), "span": SPAN, "full_derivative_span": SPAN+1,
               "dyadic_bits": args.bits, "raw_source": [encode_vector(source) for source in SOURCES],
               "normalization": "V=(q1,q2)/sqrt(2); each saved trial column is for the unnormalized raw source",
               "trial": {name: encode_vector(vector) for name, vector in trials.items()},
               "certificate": certificate}
    with gzip.open(exact_path, "wt") as stream:
        json.dump(archive, stream, separators=(",", ":"))
        stream.write("\n")
    del archive, trials
    gc.collect()
    progress("exact_archive_readback")
    with gzip.open(exact_path, "rt") as stream:
        reloaded = json.load(stream)
    assert [encode_vector(decode_vector(value)) for value in reloaded["raw_source"]] == [encode_vector(source) for source in SOURCES]
    selected = {name: decode_vector(value) for name, value in reloaded["trial"].items()}
    for name, value in selected.items():
        check_sector(value, name.startswith("a"), 1)
    check = certify(ETA, [selected["a1"], selected["a2"]], [selected["b1"], selected["b2"]])
    assert check == reloaded["certificate"]
    result = {"eta": str(ETA), "span": SPAN, "full_derivative_span": SPAN+1,
              "objective": "One fixed-eta Tikhonov approximate-primitive block and independent dual block",
              "source": ["XIY+YIX", "XZY+YZX"], "normalization": archive_normalization(),
              "domain_dimension": dimensions, "output_dimension": output_dimensions,
              "sparse_matrix_bytes": matrix_bytes, "build_seconds": round(build_seconds, 3),
              "numerical_seconds": round(numerical_seconds, 3), "solver": solver,
              "dyadic_bits": args.bits, "certificate": certificate,
              "exact_archive": str(exact_path), "exact_archive_sha256": fingerprint(exact_path),
              "numerical_archive": str(npz), "verification": {
                  "all_four_trial_columns_reloaded": True, "raw_sources_reloaded": True,
                  "all_matrix_certificates_reproduced": True, "full_exterior_support_retained": True},
              "peak_resident_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform == "darwin" else 1024),
              "elapsed_seconds": round(time.monotonic()-started, 3)}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    progress("complete", result=str(args.output), elapsed_seconds=result["elapsed_seconds"],
             peak_resident_bytes=result["peak_resident_bytes"], exact_archive_readback=True)


def archive_normalization():
    return "Atom W=V†P0V and Abel m_V for V=(q1,q2)/sqrt(2), with exact cross Grams divided by2"


if __name__ == "__main__":
    main()
