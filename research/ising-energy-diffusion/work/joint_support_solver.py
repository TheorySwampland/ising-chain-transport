# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""One complete span-ten continuation of the saved joint curve corrector.

Only joint primal and independent dual systems are solved.  All exterior rows
and all four exact trials are retained; old trial archives are never changed.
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

from curvature_resolvent import RationalVector, combine, dot
from joint_descendant_certificate import SOURCE, certify, decode_vector, encode_vector, vertex, verify_archive
from joint_descendant_solver import SECTOR, build, check_sector, norm_diagonal, solve
from relative_remainder_solver import pauli_weight


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def span_word(word):
    return (word.bit_length()+1)//2


def progress(stage, **extra):
    print(json.dumps({"stage": stage, **extra}), flush=True)


def numerical_joint(domain, output, operators, eta, rho, seed, tolerance, deadline):
    eta, rho = float(eta), float(rho)
    na, nb, nx, ny = (len(domain[key]) for key in ("a", "b", "x", "y"))
    A, B = operators["A"]/eta, operators["B"]/rho
    X, Y = operators["X"]/eta, operators["Y"]/rho
    Ca, Cy = operators["Ca"]/np.sqrt(rho), operators["Cy"]/np.sqrt(rho)
    source_out = output["x"].coordinates(SOURCE)/np.sqrt(eta)
    source_in = domain["x"].coordinates(SOURCE)/np.sqrt(eta)
    def primal_matvec(vector):
        u, v = vector[:na], vector[na:]
        residual = Ca@u-B@v
        return np.concatenate((u+A.T@(A@u)+Ca.T@residual, v-B.T@residual))
    primal_operator = LinearOperator((na+nb, na+nb), matvec=primal_matvec, dtype=float)
    initial = np.concatenate((np.sqrt(eta)*seed["a"], np.sqrt(eta*rho)*seed["b"]))
    selected, primal_report = solve(primal_operator, np.concatenate((A.T@source_out, np.zeros(nb))),
                                    np.concatenate((1+norm_diagonal(A)+norm_diagonal(Ca), 1+norm_diagonal(B))),
                                    seed=initial, tolerance=tolerance, deadline=deadline,
                                    label="complete span10 joint primal a,b")
    numerical = {"a": selected[:na]/np.sqrt(eta), "b": selected[na:]/np.sqrt(eta*rho)}
    def dual_matvec(vector):
        x, y = vector[:nx], vector[nx:]
        combined = X@x+Cy@y
        return np.concatenate((x+X.T@combined, y+Cy.T@combined+Y.T@(Y@y)))
    dual_operator = LinearOperator((nx+ny, nx+ny), matvec=dual_matvec, dtype=float)
    initial = np.concatenate((np.sqrt(eta)*seed["x"], np.sqrt(rho/eta)*seed["y"]))
    selected, dual_report = solve(dual_operator, np.concatenate((source_in, np.zeros(ny))),
                                  np.concatenate((1+norm_diagonal(X), 1+norm_diagonal(Cy)+norm_diagonal(Y))),
                                  seed=initial, tolerance=tolerance, deadline=deadline,
                                  label="complete span10 independent dual x,y")
    numerical.update({"x": selected[:nx]/np.sqrt(eta), "y": selected[nx:]*np.sqrt(eta/rho)})
    return numerical, {"joint_primal": primal_report, "independent_dual": dual_report}


def coefficient_profile(vector):
    buckets = {}
    for word, coefficient in vector.numerator.items():
        key = (span_word(word), pauli_weight(word))
        buckets[key] = buckets.get(key, 0)+coefficient*coefficient
    denominator = vector.denominator**2
    by_span = {}
    by_weight = {}
    for (span, weight), numerator in buckets.items():
        by_span[span] = by_span.get(span, 0)+numerator
        by_weight[weight] = by_weight.get(weight, 0)+numerator
    added = sum(value for (span, _), value in buckets.items() if span > 8)
    added_high = sum(value for (span, weight), value in buckets.items() if span > 8 and weight >= 5)
    return {"norm_squared_by_span_exact": {str(key): str(F(value, denominator)) for key, value in sorted(by_span.items())},
            "norm_squared_by_weight_exact": {str(key): str(F(value, denominator)) for key, value in sorted(by_weight.items())},
            "new_span_nine_ten_norm_squared_exact": str(F(added, denominator)),
            "new_span_nine_ten_weight_at_least_five_norm_squared_exact": str(F(added_high, denominator))}


def selected_primal_cost(eta, rho, a, b):
    initial_residual = combine((F(1), SOURCE), (F(-1), a.a()))
    descendant_residual = combine((F(1), vertex(a)), (F(-1), b.a()))
    initial = eta*dot(a, a)+dot(initial_residual, initial_residual)/eta
    descendant = eta*(rho*dot(b, b)+dot(descendant_residual, descendant_residual)/rho)
    return {"initial_exact": str(initial), "weighted_descendant_exact": str(descendant),
            "joint_exact": str(initial+descendant)}


def summarize_existing(path):
    data = json.loads(path.read_text())
    old, new = data["prior_span_eight_certificate"], data["certificate"]["joint"]
    scalar = lambda value: {"exact": str(value), "display": float(value)}
    upper_gain = F(old["joint_primal_exact"])-F(new["joint_primal_exact"])
    lower_gain = F(new["joint_dual_exact"])-F(old["joint_dual_exact"])
    total_gain = F(old["joint_gap_exact"])-F(new["joint_gap_exact"])
    assert total_gain == upper_gain+lower_gain
    groups = {}
    for label, row in (("span_eight", old), ("span_ten", new)):
        first = F(row["defect_contribution_exact"]["a_stationarity"])+F(row["defect_contribution_exact"]["initial_source"])
        descendant = F(row["defect_contribution_exact"]["b_stationarity"])+F(row["defect_contribution_exact"]["descendant_source"])
        groups[label] = {"coupled_first_equation": scalar(first), "selected_descendant": scalar(descendant),
                         "coupled_first_equation_fraction": scalar(first/(first+descendant)),
                         "initial_primal": scalar(F(row["initial_primal_exact"])),
                         "weighted_descendant_primal": scalar(F(row["weighted_descendant_contribution_exact"]))}
    first_gain = F(groups["span_eight"]["coupled_first_equation"]["exact"])-F(groups["span_ten"]["coupled_first_equation"]["exact"])
    report = {"eta": data["eta"], "rho": data["rho"], "weight": data["weight"],
              "fixed_target": "Physical full-space J_min at eta8/27,rho4/9,weight1",
              "span_eight_interval": [old["joint_lower"], old["joint_upper"]],
              "span_ten_interval": [new["joint_lower"], new["joint_upper"]],
              "upper_endpoint_improvement": scalar(upper_gain), "lower_endpoint_improvement": scalar(lower_gain),
              "width_reduction": scalar(total_gain), "width_reduction_fraction": scalar(total_gain/F(old["joint_gap_exact"])),
              "gap_and_cost_decomposition": groups,
              "first_equation_fraction_of_gap_reduction": scalar(first_gain/total_gain),
              "selected_new_high_weight_ablation": data["selected_high_weight_ablation"],
              "result": str(path), "result_sha256": fingerprint(path),
              "exact_archive": data["exact_archive"], "exact_archive_sha256": data["exact_archive_sha256"],
              "verification": data["verification"],
              "scope": "Tighter global enclosure from selected complete-support trials, not global optimality. The descendant source Ca changes between supports; coefficient ablation holds all remaining selected coefficients fixed."}
    target = path.with_name("joint-support-summary.json")
    target.write_text(json.dumps(report, indent=2)+"\n")
    progress("summary_complete", result=str(target), new_solve=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=Path, default=Path(__file__).with_name("joint-descendant-span-eight-curve-trial.json.gz"))
    parser.add_argument("--bits", type=int, default=44)
    parser.add_argument("--rtol", type=float, default=2e-11)
    parser.add_argument("--seconds", type=float, default=300)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--summarize-existing", type=Path)
    args = parser.parse_args()
    if args.summarize_existing:
        summarize_existing(args.summarize_existing)
        return
    if args.output is None:
        parser.error("a solve requires --output")
    started = time.monotonic()
    eta, rho, span = F(8, 27), F(4, 9), 10
    with gzip.open(args.seed, "rt") as stream:
        old_archive = json.load(stream)
    assert F(old_archive["eta"]) == eta and F(old_archive["rho"]) == rho and F(old_archive["weight"]) == 1
    old = old_archive["certificate"]["joint"]
    exact_seed = {name: decode_vector(old_archive["trials"][name]) for name in ("a", "b", "x", "y")}
    del old_archive
    progress("building", span=span, residual_span=span+1)
    domain, output, operators = build(span)
    build_seconds = time.monotonic()-started
    matrix_bytes = sum(op.data.nbytes+op.indices.nbytes+op.indptr.nbytes for op in operators.values())
    progress("build_complete", seconds=round(build_seconds, 3), sparse_matrix_bytes=matrix_bytes)
    dimensions = {key: len(value) for key, value in domain.items()}
    output_dimensions = {key: len(value) for key, value in output.items()}
    nonzero = {key: value.nnz for key, value in operators.items()}
    seed = {key: domain[key].coordinates(value) for key, value in exact_seed.items()}
    numerical, solver = numerical_joint(domain, output, operators, eta, rho, seed,
                                        args.rtol, started+args.seconds)
    numerical_seconds = time.monotonic()-started
    trials = {key: domain[key].quantize(value, args.bits) for key, value in numerical.items()}
    arrays = dict(numerical)
    arrays.update({f"{key}_representative": np.asarray(domain[key].representative, dtype=np.uint64) for key in numerical})
    npz_path = args.output.with_suffix(".npz")
    np.savez_compressed(npz_path, **arrays)
    del arrays, numerical, seed, operators, output, domain, exact_seed
    gc.collect()
    progress("exact_certificate", numerical_seconds=round(numerical_seconds, 3))
    certificate = certify(eta, rho, F(1), *(trials[key] for key in ("a", "b", "x", "y")))
    assert F(certificate["joint_primal_exact"]) <= F(old["joint_primal_exact"])
    assert F(certificate["joint_dual_exact"]) >= F(old["joint_dual_exact"])
    profiles = {name: coefficient_profile(vector) for name, vector in trials.items()}
    profiles["Ca"] = coefficient_profile(vertex(trials["a"]))
    # One selected-coefficient ablation, without solving a restricted problem:
    # remove only new-span, high-Pauli-weight primal coefficients.
    ablated = {key: RationalVector({word: value for word, value in trials[key].numerator.items()
                                   if not (span_word(word) > 8 and pauli_weight(word) >= 5)}, trials[key].denominator)
               for key in ("a", "b")}
    ablation = selected_primal_cost(eta, rho, ablated["a"], ablated["b"])
    ablation["joint_cost_increase_exact"] = str(F(ablation["joint_exact"])-F(certificate["joint_primal_exact"]))
    ablation["scope"] = "Delete new-span>=9, weight>=5 coefficients of selected a,b, holding every other coefficient fixed; no restricted reoptimization or optimal-rank conclusion."
    del ablated
    gc.collect()
    archive_path = args.output.with_name(args.output.stem+"-trial.json.gz")
    archive = {"eta": str(eta), "rho": str(rho), "weight": "1", "span": span,
               "trials": {name: encode_vector(vector) for name, vector in trials.items()},
               "certificate": {"joint": certificate}}
    with gzip.open(archive_path, "wt") as stream:
        json.dump(archive, stream, separators=(",", ":"))
        stream.write("\n")
    del archive, trials
    gc.collect()
    progress("exact_archive_readback", joint_interval=[certificate["joint_lower"], certificate["joint_upper"]])
    verification = verify_archive(archive_path)
    initial_gap = F(certificate["defect_contribution_exact"]["a_stationarity"])+F(certificate["defect_contribution_exact"]["initial_source"])
    descendant_gap = F(certificate["defect_contribution_exact"]["b_stationarity"])+F(certificate["defect_contribution_exact"]["descendant_source"])
    assert initial_gap+descendant_gap == F(certificate["joint_gap_exact"])
    result = {"eta": str(eta), "rho": str(rho), "weight": "1", "span": span,
              "source": "physical j=(7/5)(YZ-ZY)", "vertex": "C=(T_L-T_R)/2",
              "normalization": "Joint J_min, no susceptibility division or finite-momentum prefactor",
              "domain_dimension": dimensions, "output_dimension": output_dimensions,
              "matrix_nonzero": nonzero, "sparse_matrix_bytes": matrix_bytes,
              "dyadic_bits": args.bits, "solver": solver, "build_seconds": round(build_seconds, 3),
              "numerical_seconds": round(numerical_seconds, 3),
              "certificate": {"joint": certificate}, "prior_span_eight_certificate": old,
              "gap_grouping": {"initial_block_exact": str(initial_gap), "descendant_block_exact": str(descendant_gap),
                               "scope": "Algebraic grouping of the four positive defects; the initial stationarity defect still contains Cy, so these are not independent minima."},
              "coefficient_profile": profiles, "selected_high_weight_ablation": ablation,
              "seed_exact_archive": str(args.seed), "seed_exact_archive_sha256": fingerprint(args.seed),
              "exact_archive": str(archive_path), "exact_archive_sha256": fingerprint(archive_path),
              "numerical_archive": str(npz_path), "verification": verification,
              "peak_resident_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform == "darwin" else 1024),
              "elapsed_seconds": round(time.monotonic()-started, 3)}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    progress("complete", result=str(args.output), joint_interval=[certificate["joint_lower"], certificate["joint_upper"]],
             elapsed_seconds=result["elapsed_seconds"], peak_resident_bytes=result["peak_resident_bytes"], all_four_trials_reloaded=True)


if __name__ == "__main__":
    main()
