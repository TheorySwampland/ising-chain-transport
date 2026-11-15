# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Joint infinite-channel plus five-local-source projection and Abel response.

Only two fixed saved first sources are considered. The projection is a single
finite Schur extension of the exact infinite tail, not sequential subtraction.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gzip
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np
from scipy.sparse.linalg import LinearOperator

from curvature_resolvent import RationalVector, dot
from joint_descendant_certificate import decode_vector, encode_vector
from joint_descendant_solver import Basis, matrix, norm_diagonal, solve
from local_remainder_projection import project_extended_channel
from relative_current_projection import CONTACT, word_span
from relative_current_radical import QChi, pack_field, unpack_field
from relative_remainder_certificate import certify_remainder
from relative_remainder_solver import (
    SourceOracle, check_oracle, fingerprint, make_record, verify_saved, weight_report,
)


LOCAL = (RationalVector({2: 1}), RationalVector({14: 1, 11: 1}),
         CONTACT, RationalVector({59: 1}), RationalVector({42: 1}))
LOCAL_LABEL = ("Y", "YZ+ZY", "XY+YX", "ZYZ", "YYY")


def extend_record(case, projection_path, contact_path):
    base_record = make_record(case, projection_path, contact_path, True)
    old = SourceOracle(base_record)
    vectors = old.contacts + list(LOCAL)
    maximum = max(word_span(word) for vector in vectors for word in vector.numerator)
    coupling = [[dot(vector, old.current(r)) for r in range(4, maximum)] for vector in vectors]
    assert all(dot(vector, old.current(r)) == 0 for vector in vectors for r in (maximum, maximum+1))
    assert all(not any(row) for row in coupling[4:])
    gram = [[dot(left, right) for right in vectors] for left in vectors]
    overlaps = [dot(vector, old.source) for vector in vectors]
    tail = [F(value) for value in case["overlap_exact"]]
    extended = project_extended_channel(overlaps, tail, gram, coupling)
    projection = unpack_field(extended["projection_norm_squared"])
    norm = QChi(dot(old.source, old.source))-projection
    assert 0 <= norm <= old.norm_squared
    record = dict(base_record)
    record.update({
        "definition": "w_F=(I-Pi_(D_all+F))Ca, F=span{Y,YZ+ZY,XY+YX,ZYZ,YYY}",
        "contact_vector": [encode_vector(vector) for vector in vectors],
        "finite_block_label": ["D0", "D1", "D2", "D3"]+list(LOCAL_LABEL),
        "contact_coefficient": extended["contact_coefficient"],
        "tail_coefficient_prefix": extended["tail"]["coefficient_prefix"],
        "removed_v_coefficient_exact": "0",
        "projection_norm_squared": pack_field(projection),
        "source_norm_squared": pack_field(norm, nonnegative=True),
        "static_schur_rank": extended["schur_rank"],
        "static_schur_nullity": extended["schur_nullity"],
        "projection_method": "One joint nine-vector Schur extension of the exact infinite separated-tail Gram inverse",
        "finite_block_gram_exact": [[str(value) for value in row] for row in gram],
        "finite_tail_gram_exact": [[str(value) for value in row] for row in coupling],
        "finite_block_source_overlap_exact": list(map(str, overlaps)),
        "extended_projection": extended,
    })
    comparison = {
        "old_source_definition": base_record["definition"],
        "old_remainder_norm_squared": base_record["source_norm_squared"],
        "new_remainder_norm_squared": record["source_norm_squared"],
        "additional_captured_norm_squared": pack_field(old.norm_squared-norm, nonnegative=True),
        "additional_captured_fraction_of_old_remainder": pack_field((old.norm_squared-norm)/old.norm_squared, nonnegative=True),
        "finite_block_gram_has_cross_terms": any(gram[i][j] != 0 for i in range(4) for j in range(4, len(vectors))),
        "finite_local_block_is_not_subtracted_sequentially": True,
    }
    return record, comparison


def solve_warm(oracle, rho, domain, output, operators, seed, tolerance, deadline):
    frequency = float(rho)
    source_out = oracle.coordinates(output["y"])
    source_in = source_out[:len(domain["y"])]
    numerical, report = {}, {}
    for key, source in (("b", source_out), ("y", source_in)):
        action = operators[key]/frequency
        size = len(domain[key])
        operator = LinearOperator((size, size), matvec=lambda v, op=action: v+op.T@(op@v), dtype=float)
        rhs = action.T@(source/np.sqrt(frequency)) if key == "b" else source/np.sqrt(frequency)
        initial = np.sqrt(frequency)*domain[key].coordinates(seed[key])
        selected, report[key] = solve(operator, rhs, 1+norm_diagonal(action), seed=initial,
                                      tolerance=tolerance, deadline=deadline, label=f"local-extended remainder {key}")
        numerical[key] = selected/np.sqrt(frequency)
    return numerical, report


def summarize_existing(directory):
    rows = []
    for name in ("unit", "curve"):
        path = directory/f"local-remainder-{name}.json"
        data = json.loads(path.read_text())
        new, old = data["certificate"], data["prior_w_response_certificate"]
        rows.append({"case": name, "eta": data["eta"], "rho": data["rho"],
                     "result": str(path), "result_sha256": fingerprint(path),
                     "exact_archive": data["exact_archive"], "exact_archive_sha256": data["exact_archive_sha256"],
                     "schur_rank": data["schur_rank"], "schur_nullity": data["schur_nullity"],
                     "new_weighted_lower_bound": new["weighted_lower_bound"],
                     "new_weighted_upper_bound": new["weighted_upper_bound"],
                     "old_weighted_lower_bound": old["weighted_lower_bound"],
                     "old_weighted_upper_bound": old["weighted_upper_bound"],
                     "new_response_provably_smaller_than_old": unpack_field(new["weighted_upper_bound"]) < unpack_field(old["weighted_lower_bound"]),
                     "static_projection_comparison": data["static_projection_comparison"],
                     "weight_decomposition": data["weight_decomposition"], "verification": data["verification"]})
    target = directory/"local-remainder-summary.json"
    target.write_text(json.dumps({"source_definition": "w_F=(I-Pi_(D_all+F))Ca; F=span{Y,YZ+ZY,XY+YX,ZYZ,YYY}",
                                  "scope": "Two fixed saved first trials; exact joint infinite projection and independent response pairs. Static norm removal is not additive Abel response removal.",
                                  "case": rows}, indent=2)+"\n")
    print(json.dumps({"summary": str(target), "new_solve": False}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("unit", "curve"))
    parser.add_argument("--summarize-existing", action="store_true")
    parser.add_argument("--projection-data", type=Path, default=Path(__file__).with_name("relative-current-projection-data.json"))
    parser.add_argument("--contact-data", type=Path, default=Path(__file__).with_name("relative-contact-check.json"))
    parser.add_argument("--bits", type=int, default=44)
    parser.add_argument("--rtol", type=float, default=2e-11)
    parser.add_argument("--seconds", type=float, default=300)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.summarize_existing:
        summarize_existing(Path(__file__).parent)
        return
    if args.case is None or args.output is None:
        parser.error("a solve requires --case and --output")
    started = time.monotonic()
    data = json.loads(args.projection_data.read_text())
    eta = F(1) if args.case == "unit" else F(8, 27)
    case = next(row for row in data["case"] if row["trial_span"] == 8
                and row["selection"] == "joint" and F(row["eta"]) == eta)
    rho = F(case["rho"])
    record, comparison = extend_record(case, args.projection_data, args.contact_data)
    oracle = SourceOracle(record)
    domain = {"b": Basis(8, True, 1), "y": Basis(8, False, 1)}
    output = {"b": Basis(9, True, 1), "y": Basis(9, False, 1)}
    operators = {"b": matrix(domain["b"], output["y"], "delta"),
                 "y": matrix(domain["y"], output["b"], "delta")}
    for key in domain:
        assert output[key].representative[:len(domain[key])] == domain[key].representative
    check = check_oracle(oracle, output["y"])
    check["exact_v_orthogonality"] = oracle.inner(CONTACT) == 0
    check["exact_orthogonality_to_all_five_local_sources"] = all(oracle.inner(vector) == 0 for vector in LOCAL)
    assert check["exact_orthogonality_to_all_five_local_sources"]
    seed_path = Path(__file__).with_name(f"relative-remainder-{args.case}-trial.json.gz")
    with gzip.open(seed_path, "rt") as stream:
        previous = json.load(stream)
    previous_source = previous["source"]["final_remainder"]
    assert record["finite_source"] == previous_source["oracle"]["finite_source"]
    seeds = {key: decode_vector(value) for key, value in previous_source["trial"].items()}
    build_seconds = time.monotonic()-started
    numerical, solver = solve_warm(oracle, rho, domain, output, operators, seeds,
                                   args.rtol, started+args.seconds)
    trials = {key: domain[key].quantize(value, args.bits) for key, value in numerical.items()}
    certificate = certify_remainder(eta, rho, trials["b"], trials["y"], oracle.norm_squared, oracle.inner)
    seed_certificate = certify_remainder(eta, rho, seeds["b"], seeds["y"], oracle.norm_squared, oracle.inner)
    assert unpack_field(certificate["primal_cost"]) <= unpack_field(seed_certificate["primal_cost"])
    assert unpack_field(certificate["dual_value"]) >= unpack_field(seed_certificate["dual_value"])
    weights = weight_report(oracle)
    weights["reason"] = "Every D_r has Pauli weight at most four and every local F vector at most three; the full projection changes no weight>=5 coefficient of Ca."
    npz = args.output.with_suffix(".npz")
    arrays = {key: value for key, value in numerical.items()}
    arrays.update({f"{key}_representative": np.asarray(basis.representative, dtype=np.uint64) for key, basis in domain.items()})
    np.savez_compressed(npz, **arrays)
    exact_path = args.output.with_name(args.output.stem+"-trial.json.gz")
    archived = {"eta": str(eta), "rho": str(rho), "span": 8, "residual_span": 9,
                "dyadic_bits": args.bits, "source": {"local_extended_remainder": {
                    "oracle": record, "trial": {key: encode_vector(value) for key, value in trials.items()},
                    "certificate": certificate}}}
    with gzip.open(exact_path, "wt") as stream:
        json.dump(archived, stream, separators=(",", ":"))
        stream.write("\n")
    verified = verify_saved(exact_path)
    result = {"eta": str(eta), "rho": str(rho), "trial_span": 8, "finite_derivative_span": 9,
              "source_definition": record["definition"], "first_trial_fixed": True,
              "first_trial_archive_sha256": record["fixed_first_trial_archive_sha256"],
              "normalization": "eta times physical descendant Abel response; no susceptibility division",
              "dyadic_bits": args.bits, "schur_rank": record["static_schur_rank"],
              "schur_nullity": record["static_schur_nullity"],
              "static_projection_comparison": comparison, "weight_decomposition": weights,
              "oracle_check": check, "solver": solver, "certificate": certificate,
              "prior_w_response_certificate": previous_source["certificate"],
              "prior_response_trials_evaluated_on_new_source": seed_certificate,
              "warm_start_archive": str(seed_path), "warm_start_archive_sha256": fingerprint(seed_path),
              "warm_start_primal_and_dual_both_improved": True,
              "exact_archive": str(exact_path), "exact_archive_sha256": fingerprint(exact_path),
              "numerical_archive": str(npz), "verification": verified,
              "build_seconds": round(build_seconds, 3),
              "peak_resident_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform == "darwin" else 1024),
              "elapsed_seconds": round(time.monotonic()-started, 3)}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"case": args.case, "schur_rank": result["schur_rank"],
                      "schur_nullity": result["schur_nullity"],
                      "weighted_response_interval": [certificate["weighted_lower"], certificate["weighted_upper"]],
                      "remainder_norm_squared_interval": [record["source_norm_squared"]["lower"], record["source_norm_squared"]["upper"]],
                      "elapsed_seconds": result["elapsed_seconds"], "archive_readback": verified}), flush=True)


if __name__ == "__main__":
    main()
