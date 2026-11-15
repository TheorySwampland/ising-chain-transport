# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Two fixed curve sources after the complete known local-range subtraction.

The rank-deficient finite block and infinite current tail are projected
jointly. Both sources use the same complete response support ten.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gc
import gzip
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np

from curvature_resolvent import RationalVector, dot
from joint_descendant_certificate import decode_vector, encode_vector, vertex
from joint_descendant_solver import Basis, check_sector, matrix
from local_remainder_projection import project_extended_channel
from local_remainder_solver import solve_warm
from relative_current_projection import read_label_vector, relative_current, vector_from_coefficients, word_span
from relative_current_radical import Q, QChi, pack_field, unpack_field
from relative_remainder_certificate import certify_remainder
from relative_remainder_solver import SourceOracle, check_oracle, fingerprint, verify_saved, weight_report


Q1 = RationalVector({33: 1, 18: 1})  # XIY+YIX.
Q2 = RationalVector({45: 1, 30: 1})  # XZY+YZX.
XYX = RationalVector({25: 1})


def progress(stage, **extra):
    print(json.dumps({"stage": stage, **extra}), flush=True)


def finite_block(directory):
    contact_path = directory/"relative-contact-check.json"
    contact = json.loads(contact_path.read_text())
    primitives = [read_label_vector(contact["primitive"][f"B{i}"]) for i in range(4)]
    contacts = [read_label_vector(contact["D0"]), read_label_vector(contact["D1"]),
                primitives[2].a(), primitives[3].a()]
    range_path = directory/"local-source-range.json"
    attained = json.loads(range_path.read_text())
    local = [vector_from_coefficients({int(word): F(value) for word, value in row["source_vector"]})
             for row in attained["right_inverse"]]
    assert len(local) == 10
    vectors = contacts+local
    labels = ["D0", "D1", "D2", "D3"]+[row["source"] for row in attained["right_inverse"]]
    maximum = max(word_span(word) for vector in vectors for word in vector.numerator)
    tail = {r: relative_current(r) for r in range(4, maximum+2)}
    coupling = [[dot(vector, tail[r]) for r in range(4, maximum)] for vector in vectors]
    assert all(dot(vector, tail[r]) == 0 for vector in vectors for r in (maximum, maximum+1))
    assert all(not any(row) for row in coupling[4:])
    gram = [[dot(left, right) for right in vectors] for left in vectors]
    assert all(dot(Q1, vector) == 0 and dot(XYX, vector) == 0 for vector in vectors)
    return vectors, labels, gram, coupling, {
        "contact_data": str(contact_path), "contact_data_sha256": fingerprint(contact_path),
        "local_range_data": str(range_path), "local_range_data_sha256": fingerprint(range_path)}


def source_record(archive_path, block):
    with gzip.open(archive_path, "rt") as stream:
        archive = json.load(stream)
    eta, rho = F(archive["eta"]), F(archive["rho"])
    assert eta == F(8, 27) and rho == F(4, 9) and F(archive["weight"]) == 1
    first = decode_vector(archive["trials"]["a"])
    source = vertex(first)
    check_sector(source, False, 1)
    vectors, labels, gram, coupling, provenance = block
    span = max(map(word_span, source.numerator))
    overlaps = [dot(vector, source) for vector in vectors]
    tail_overlap = [dot(relative_current(r), source) for r in range(4, span)]
    projected = project_extended_channel(overlaps, tail_overlap, gram, coupling, finite_labels=labels)
    assert projected["schur_rank"] == 13 and projected["schur_nullity"] == 1
    projection = unpack_field(projected["projection_norm_squared"])
    norm = QChi(dot(source, source))-projection
    assert norm >= 0
    record = {
        "definition": "r_known=(I-Pi_(D_all+F10))Ca; fixed saved joint first trial",
        "fixed_first_trial_archive": str(archive_path), "fixed_first_trial_archive_sha256": fingerprint(archive_path),
        "fixed_first_trial_key": "a", "fixed_first_trial_span": archive["span"],
        "fixed_first_trial": encode_vector(first), "finite_source": encode_vector(source),
        "finite_source_norm_squared_exact": str(dot(source, source)),
        "contact_vector": [encode_vector(vector) for vector in vectors], "finite_block_label": labels,
        "contact_coefficient": projected["contact_coefficient"],
        "tail_coefficient_prefix": projected["tail"]["coefficient_prefix"],
        "tail_ratio": pack_field(-Q), "tail_first_separation": 4,
        "tail_rule": "alpha_i=prefix[i] for i<len(prefix); otherwise prefix[-1]*(-q)^(i-len(prefix)+1)",
        "removed_v_coefficient_exact": "0", "projection_norm_squared": pack_field(projection),
        "source_norm_squared": pack_field(norm, nonnegative=True),
        "finite_overlap_rule": "Always include all14 finite vectors; separated D_r require only4<=r<span(test)",
        "static_schur_rank": projected["schur_rank"], "static_schur_nullity": projected["schur_nullity"],
        "finite_block_gram_exact": [[str(value) for value in row] for row in gram],
        "finite_tail_gram_exact": [[str(value) for value in row] for row in coupling],
        "finite_block_source_overlap_exact": list(map(str, overlaps)),
        "tail_source_overlap_exact": list(map(str, tail_overlap)),
        "joint_projection": projected, "infinite_tail_retained": True, **provenance,
    }
    return record, archive["certificate"]["joint"]


def static_split(oracle):
    coefficient = [oracle.inner(vector)/2 for vector in (Q1, Q2)]
    original = [dot(oracle.source, vector)/2 for vector in (Q1, Q2)]
    assert coefficient[0] == original[0]
    assert oracle.inner(XYX) == 0
    c = [unpack_field(value) for value in oracle.record["contact_coefficient"]]
    from current_moment import G
    assert coefficient[1] == original[1]-(G*G/2)*(c[1]+c[2])
    # Complete low-span source sector: after F10 removal only q1,q2 can remain.
    local_basis = Basis(3, False, 1)
    for representative in local_basis.representative:
        probe = RationalVector({representative: 1})
        expected = coefficient[0]*dot(Q1, probe)+coefficient[1]*dot(Q2, probe)
        assert oracle.inner(probe) == expected
    norms = [2*value*value for value in coefficient]
    local_norm = sum(norms, QChi())
    remaining = oracle.norm_squared-local_norm
    assert remaining >= 0
    weights = weight_report(oracle)
    weights["reason"] = "The full D_all+F10 projection has Pauli weight<=4, so every weight>=5 coefficient remains exactly that of Ca."
    return {"q1_label": "XIY+YIX", "q2_label": "XZY+YZX",
            "raw_pair_norm_squared": "2", "original_Ca_pair_coefficient_exact": list(map(str, original)),
            "remainder_pair_coefficient": [pack_field(value) for value in coefficient],
            "remainder_pair_norm_squared": [pack_field(value, nonnegative=True) for value in norms],
            "q1_coefficient_unchanged": True, "q2_contact_shift": "beta2(remainder)=beta2(Ca)-(g²/2)(c_D1+c_D2)",
            "XYX_coefficient_exact": "0", "span_at_most_three_norm_squared": pack_field(local_norm, nonnegative=True),
            "span_at_least_four_norm_squared": pack_field(remaining, nonnegative=True),
            "full_remainder_norm_squared": pack_field(oracle.norm_squared, nonnegative=True),
            "weight_decomposition": weights,
            "scope": "Exact orthogonal Pauli-support split of the source, not an additive split of its Abel response."}


def summarize(results, output_directory):
    rows = []
    for path in results:
        data = json.loads(path.read_text())
        certificate = data["certificate"]
        rows.append({"first_trial_span": data["first_trial_span"], "response_trial_span": data["response_trial_span"],
                     "schur_rank": data["schur_rank"], "schur_nullity": data["schur_nullity"],
                     "result": str(path), "result_sha256": fingerprint(path),
                     "exact_archive": data["exact_archive"], "exact_archive_sha256": data["exact_archive_sha256"],
                     "weighted_lower_bound": certificate["weighted_lower_bound"],
                     "weighted_upper_bound": certificate["weighted_upper_bound"],
                     "weighted_gap": certificate["weighted_gap"],
                     "static_split": data["static_split"], "verification": data["verification"]})
    old, new = rows
    separation = unpack_field(new["weighted_lower_bound"])-unpack_field(old["weighted_upper_bound"])
    difference_upper = unpack_field(new["weighted_upper_bound"])-unpack_field(old["weighted_lower_bound"])
    summary = {"eta": "8/27", "rho": "4/9", "case": rows,
               "new_first_trial_remainder_response_provably_larger": separation > 0,
               "new_lower_minus_old_upper": pack_field(separation),
               "response_difference_upper_bound": pack_field(difference_upper),
               "scope": "Different fixed selected first trials at the same frequencies, compared after the same exact known-channel removal with the same response support. No first-trial reoptimization and no Abel-orthogonal component attribution."}
    path = output_directory/"known-local-source-summary.json"
    path.write_text(json.dumps(summary, indent=2)+"\n")
    progress("summary_complete", result=str(path))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-directory", type=Path, default=Path(__file__).parent)
    parser.add_argument("--bits", type=int, default=44)
    parser.add_argument("--rtol", type=float, default=2e-11)
    parser.add_argument("--seconds-per-case", type=float, default=300)
    parser.add_argument("--summarize-existing", action="store_true")
    args = parser.parse_args()
    directory = Path(__file__).parent
    paths = [args.output_directory/f"known-local-source-first-{name}-response-ten.json" for name in ("eight", "ten")]
    if args.summarize_existing:
        summarize(paths, args.output_directory)
        return
    started = time.monotonic()
    eta, rho = F(8, 27), F(4, 9)
    block = finite_block(directory)
    progress("building_shared_response_maps", response_span=10, derivative_span=11)
    domain = {"b": Basis(10, True, 1), "y": Basis(10, False, 1)}
    output = {"b": Basis(11, True, 1), "y": Basis(11, False, 1)}
    operators = {"b": matrix(domain["b"], output["y"], "delta"),
                 "y": matrix(domain["y"], output["b"], "delta")}
    build_seconds = time.monotonic()-started
    matrix_bytes = sum(op.data.nbytes+op.indices.nbytes+op.indptr.nbytes for op in operators.values())
    progress("shared_maps_ready", seconds=round(build_seconds, 3), sparse_matrix_bytes=matrix_bytes)
    seed_path = directory/"local-remainder-curve-trial.json.gz"
    with gzip.open(seed_path, "rt") as stream:
        prior = json.load(stream)
    initial = prior["source"]["local_extended_remainder"]
    seed = {key: decode_vector(value) for key, value in initial["trial"].items()}
    del prior, initial
    source_archives = [directory/"joint-descendant-span-eight-curve-trial.json.gz",
                       directory/"joint-support-span-ten-curve-trial.json.gz"]
    for source_path, result_path in zip(source_archives, paths):
        case_started = time.monotonic()
        record, original_certificate = source_record(source_path, block)
        oracle = SourceOracle(record)
        split = static_split(oracle)
        check = check_oracle(oracle, output["y"])
        check["exact_orthogonality_to_all_fourteen_finite_vectors"] = True
        check["rank_deficiency_handled_exactly"] = record["static_schur_nullity"] == 1
        # v is included in F10, even though no separate beta-v subtraction occurs.
        check["exact_v_orthogonality"] = oracle.inner(RationalVector({6: 1, 9: 1})) == 0
        progress("source_ready", first_trial_span=record["fixed_first_trial_span"],
                 schur_rank=record["static_schur_rank"], schur_nullity=record["static_schur_nullity"],
                 remainder_norm_squared=record["source_norm_squared"]["upper"])
        numerical, solver = solve_warm(oracle, rho, domain, output, operators, seed,
                                       args.rtol, case_started+args.seconds_per_case)
        trials = {key: domain[key].quantize(value, args.bits) for key, value in numerical.items()}
        certificate = certify_remainder(eta, rho, trials["b"], trials["y"], oracle.norm_squared, oracle.inner)
        npz = result_path.with_suffix(".npz")
        arrays = dict(numerical)
        arrays.update({f"{key}_representative": np.asarray(basis.representative, dtype=np.uint64) for key, basis in domain.items()})
        np.savez_compressed(npz, **arrays)
        exact_path = result_path.with_name(result_path.stem+"-trial.json.gz")
        archive = {"eta": str(eta), "rho": str(rho), "span": 10, "residual_span": 11,
                   "dyadic_bits": args.bits, "source": {"known_local_remainder": {
                       "oracle": record, "trial": {key: encode_vector(value) for key, value in trials.items()},
                       "certificate": certificate}}}
        with gzip.open(exact_path, "wt") as stream:
            json.dump(archive, stream, separators=(",", ":"))
            stream.write("\n")
        del archive, numerical, arrays
        gc.collect()
        verification = verify_saved(exact_path)
        result = {"eta": str(eta), "rho": str(rho), "first_trial_span": record["fixed_first_trial_span"],
                  "response_trial_span": 10, "full_derivative_span": 11,
                  "source_definition": record["definition"], "dyadic_bits": args.bits,
                  "schur_rank": record["static_schur_rank"], "schur_nullity": record["static_schur_nullity"],
                  "certificate": certificate, "static_split": split, "oracle_check": check,
                  "first_trial_archive": str(source_path), "first_trial_archive_sha256": fingerprint(source_path),
                  "original_joint_certificate": original_certificate,
                  "solver": solver, "shared_map_build_seconds": round(build_seconds, 3), "sparse_matrix_bytes": matrix_bytes,
                  "warm_start_archive": str(seed_path), "warm_start_archive_sha256": fingerprint(seed_path),
                  "exact_archive": str(exact_path), "exact_archive_sha256": fingerprint(exact_path),
                  "numerical_archive": str(npz), "verification": verification,
                  "peak_resident_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform == "darwin" else 1024),
                  "case_seconds_excluding_shared_build": round(time.monotonic()-case_started, 3)}
        result_path.write_text(json.dumps(result, indent=2)+"\n")
        progress("case_complete", first_trial_span=record["fixed_first_trial_span"],
                 weighted_interval=[certificate["weighted_lower"], certificate["weighted_upper"]],
                 seconds=result["case_seconds_excluding_shared_build"], archive_readback=True)
        seed, seed_path = trials, exact_path
        del oracle, record, split, check, trials, result, certificate
        gc.collect()
    summarize(paths, args.output_directory)
    progress("complete", total_seconds=round(time.monotonic()-started, 3))


if __name__ == "__main__":
    main()
