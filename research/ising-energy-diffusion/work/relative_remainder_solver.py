# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Full-source Abel certificates for two fixed infinite descendant remainders.

Only response trials are optimized.  The source is represented by an exact
finite-overlap oracle and its exact infinite-volume norm, never by a cutoff.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np
from scipy.sparse.linalg import LinearOperator

from curvature_resolvent import RationalVector, dot
from joint_descendant_certificate import decode_vector, encode_vector, vertex
from joint_descendant_solver import Basis, check_sector, matrix, norm_diagonal, solve
from relative_current_projection import (
    CONTACT, read_label_vector, relative_current, vector_from_coefficients, word_span,
)
from relative_current_radical import CHI, Q, QChi, pack_field, pack_interval, sqrt_interval, unpack_field
from relative_remainder_certificate import certify_remainder


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def field_float(value):
    lower, upper = QChi.coerce(value).interval(40)
    return float((lower + upper) / 2)


def pauli_weight(word):
    result = 0
    while word:
        result += bool(word & 3)
        word >>= 2
    return result


class SourceOracle:
    """Self-contained exact oracle for z-Pi_all z, optionally minus beta v."""

    def __init__(self, record):
        self.record = record
        self.source = decode_vector(record["finite_source"])
        self.contacts = [decode_vector(item) for item in record["contact_vector"]]
        self.contact_coefficient = [unpack_field(item) for item in record["contact_coefficient"]]
        self.prefix = [unpack_field(item) for item in record["tail_coefficient_prefix"]]
        self.ratio = unpack_field(record["tail_ratio"])
        assert self.ratio == -Q
        self.beta = F(record["removed_v_coefficient_exact"])
        self.norm_squared = unpack_field(record["source_norm_squared"])
        projection = unpack_field(record["projection_norm_squared"])
        assert self.norm_squared == dot(self.source, self.source) - projection - 2*self.beta*self.beta
        self.current_cache = {}

    def coefficient(self, separation):
        index = separation - 4
        assert index >= 0
        if not self.prefix:
            return QChi()
        if index < len(self.prefix):
            return self.prefix[index]
        return self.prefix[-1] * self.ratio**(index-len(self.prefix)+1)

    def current(self, separation):
        if separation not in self.current_cache:
            self.current_cache[separation] = relative_current(separation)
        return self.current_cache[separation]

    def inner(self, trial):
        result = QChi(dot(self.source, trial) - self.beta*dot(CONTACT, trial))
        for coefficient, vector in zip(self.contact_coefficient, self.contacts):
            result -= coefficient*dot(vector, trial)
        span = max(map(word_span, trial.numerator), default=0)
        # Every later D_r has minimum span r+1, hence exactly zero overlap.
        for separation in range(4, span):
            result -= self.coefficient(separation)*dot(self.current(separation), trial)
        return result

    def finite_restriction(self, span):
        """Return rational A,B with P_span source=A+sqrt(chi)B.

        This supplies numerical RHS coordinates only.  The residual certificate
        always uses self.norm_squared, including the omitted infinite tail.
        """
        a = {word: F(value, self.source.denominator)
             for word, value in self.source.numerator.items() if word_span(word) <= span}
        b = {}
        def subtract(coefficient, vector):
            coefficient = QChi.coerce(coefficient)
            for word, value in vector.numerator.items():
                if word_span(word) <= span:
                    entry = F(value, vector.denominator)
                    a[word] = a.get(word, F(0)) - coefficient.a*entry
                    b[word] = b.get(word, F(0)) - coefficient.b*entry
        subtract(self.beta, CONTACT)
        for coefficient, vector in zip(self.contact_coefficient, self.contacts):
            subtract(coefficient, vector)
        for separation in range(4, span):
            subtract(self.coefficient(separation), self.current(separation))
        return vector_from_coefficients(a), vector_from_coefficients(b)

    def coordinates(self, basis):
        # Evaluate the small algebraic coefficients before adding the large
        # rational source; this avoids cancellation in a+b*sqrt(chi).
        result = np.zeros(len(basis))
        def add(coefficient, vector):
            for word, value in vector.numerator.items():
                if word_span(word) <= basis.span:
                    row, weight = basis.lookup[word]
                    result[row] += coefficient*weight*float(F(value, vector.denominator))
        add(1., self.source)
        add(-float(self.beta), CONTACT)
        for coefficient, vector in zip(self.contact_coefficient, self.contacts):
            add(-field_float(coefficient), vector)
        for separation in range(4, basis.span):
            add(-field_float(self.coefficient(separation)), self.current(separation))
        return result


def make_record(case, data_path, contact_path, remove_contact):
    archive_path = Path(case["archive"])
    assert fingerprint(archive_path) == case["archive_sha256"]
    with gzip.open(archive_path, "rt") as stream:
        old_archive = json.load(stream)
    first = decode_vector(old_archive["trials"][case["first_trial_key"]])
    source = vertex(first)
    check_sector(source, False, 1)
    assert dot(source, source) == F(case["source_norm_squared_exact"])
    contact_data = json.loads(contact_path.read_text())
    primitives = [read_label_vector(contact_data["primitive"][f"B{i}"]) for i in range(4)]
    contacts = [read_label_vector(contact_data["D0"]), read_label_vector(contact_data["D1"]),
                primitives[2].a(), primitives[3].a()]
    assert all(pauli_weight(word) <= 4 for vector in contacts for word in vector.numerator)
    assert all(pauli_weight(word) <= 4 for r in range(4, 10)
               for word in relative_current(r).numerator)
    channel = case["completed_decomposition"]["channel"]
    projection = unpack_field(channel["projection_norm_squared"])
    beta = F(case["contact_coefficient_exact"]) if remove_contact else F(0)
    source_norm = QChi(dot(source, source)) - projection - 2*beta*beta
    record = {
        "definition": "w=(I-Pi_all-P_v)Ca" if remove_contact else "u=(I-Pi_all)Ca",
        "fixed_first_trial_archive": str(archive_path),
        "fixed_first_trial_archive_sha256": fingerprint(archive_path),
        "fixed_first_trial_key": case["first_trial_key"],
        "fixed_first_trial": encode_vector(first),
        "projection_data": str(data_path), "projection_data_sha256": fingerprint(data_path),
        "contact_data": str(contact_path), "contact_data_sha256": fingerprint(contact_path),
        "finite_source": encode_vector(source),
        "finite_source_norm_squared_exact": str(dot(source, source)),
        "contact_vector": [encode_vector(vector) for vector in contacts],
        "contact_coefficient": channel["contact_coefficient"],
        "tail_coefficient_prefix": channel["tail"]["coefficient_prefix"],
        "tail_ratio": pack_field(-Q), "tail_first_separation": 4,
        "tail_rule": "alpha_i=prefix[i] for i<len(prefix); otherwise prefix[-1]*(-q)^(i-len(prefix)+1)",
        "removed_v_coefficient_exact": str(beta),
        "projection_norm_squared": pack_field(projection),
        "source_norm_squared": pack_field(source_norm, nonnegative=True),
        "finite_overlap_rule": "Only D_r with 4<=r<span(test) enter; all later overlaps vanish by minimum span r+1",
        "static_schur_rank": channel["schur_rank"],
        "infinite_tail_retained": True,
    }
    return record


def weight_report(oracle):
    by_weight = {}
    for word, value in oracle.source.numerator.items():
        weight = pauli_weight(word)
        by_weight[weight] = by_weight.get(weight, F(0)) + F(value, oracle.source.denominator)**2
    high = sum((value for weight, value in by_weight.items() if weight >= 5), F(0))
    original = dot(oracle.source, oracle.source)
    low = oracle.norm_squared-high
    assert low >= 0
    return {"finite_Ca_norm_squared_by_weight_exact": {str(k): str(v) for k, v in sorted(by_weight.items())},
            "finite_Ca_weight_at_most_four_exact": str(original-high),
            "finite_Ca_weight_at_least_five_exact": str(high),
            "remainder_weight_at_most_four": pack_field(low, nonnegative=True),
            "remainder_weight_at_least_five_exact": str(high),
            "remainder_high_weight_fraction": pack_field(QChi(high)/oracle.norm_squared, nonnegative=True),
            "reason": "Every D_r and v has Pauli weight at most four, including the full geometric tail; higher-weight coefficients are exactly those of Ca."}


def check_oracle(oracle, output_basis):
    # The new source must be orthogonal to the entire channel, including
    # currents beyond the finite source support and beyond the RHS support.
    probes = oracle.contacts + [oracle.current(r) for r in (4, 7, 8, 10)]
    assert all(oracle.inner(probe) == 0 for probe in probes)
    if oracle.beta:
        assert oracle.inner(CONTACT) == 0
    a, b = oracle.finite_restriction(output_basis.span)
    finite_norm = QChi(dot(a, a)+CHI*dot(b, b), 2*dot(a, b))
    assert oracle.inner(a) + QChi(0, 1)*oracle.inner(b) == finite_norm
    omitted = oracle.norm_squared-finite_norm
    assert omitted >= 0
    numerical = oracle.coordinates(output_basis)
    assert abs(float(numerical@numerical)-field_float(finite_norm)) < 2e-12
    return {"exact_channel_orthogonality_including_D10": True,
            "exact_v_orthogonality": bool(oracle.beta),
            "rhs_span": output_basis.span,
            "finite_rhs_norm_squared": pack_field(finite_norm, nonnegative=True),
            "omitted_infinite_source_norm_squared": pack_field(omitted, nonnegative=True),
            "rhs_is_not_the_full_source": bool(omitted)}


def solve_response(oracle, rho, domain, output, operators, tolerance, deadline):
    rho_float = float(rho)
    numerical = {}
    report = {}
    source_out = oracle.coordinates(output["y"])
    source_in = source_out[:len(domain["y"])]
    for key, source in (("b", source_out), ("y", source_in)):
        action = operators[key]/rho_float
        size = len(domain[key])
        operator = LinearOperator((size, size), matvec=lambda v, op=action: v+op.T@(op@v), dtype=float)
        rhs = action.T@(source/np.sqrt(rho_float)) if key == "b" else source/np.sqrt(rho_float)
        scaled, report[key] = solve(operator, rhs, 1+norm_diagonal(action), seed=None,
                                    tolerance=tolerance, deadline=deadline, label=f"{oracle.record['definition']} {key}")
        numerical[key] = scaled/np.sqrt(rho_float)
    return numerical, report


def verify_saved(path):
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    for selected in archive["source"].values():
        oracle = SourceOracle(selected["oracle"])
        first = decode_vector(selected["oracle"]["fixed_first_trial"])
        regenerated = vertex(first)
        assert encode_vector(regenerated) == selected["oracle"]["finite_source"]
        trials = {key: decode_vector(value) for key, value in selected["trial"].items()}
        check_sector(trials["b"], True, 1)
        check_sector(trials["y"], False, 1)
        certificate = certify_remainder(F(archive["eta"]), F(archive["rho"]),
                                        trials["b"], trials["y"], oracle.norm_squared, oracle.inner)
        assert certificate == selected["certificate"]
    return {"all_response_trials_reloaded": True, "fixed_first_trial_source_reconstructed": True,
            "self_contained_infinite_source_oracle_reloaded": True,
            "every_exact_certificate_reproduced": True}


def summarize_existing(directory):
    """Cheap scalar-only comparison, without another solve or certification."""
    projection = json.loads((directory/"relative-current-projection-data.json").read_text())
    primitive_norm = F(594931438135361, 1810305073382400)
    rows = []
    for name in ("unit", "curve"):
        path = directory/f"relative-remainder-{name}.json"
        data = json.loads(path.read_text())
        eta, rho = F(data["eta"]), F(data["rho"])
        case = next(row for row in projection["case"] if row["trial_span"] == 8
                    and row["selection"] == "joint" and F(row["eta"]) == eta)
        final = data["source"]["final_remainder"]["certificate"]
        reduced = data["source"]["channel_complement"]["certificate"]
        channel_upper = F(case["completed_decomposition"]["eta_completed_channel_abel_upper_rational"])
        beta = F(case["contact_coefficient_exact"])
        contact_upper = eta*rho*beta*beta*primitive_norm
        def triangle(*components):
            return sum((sqrt_interval(value)[1] for value in components), F(0))**2
        upper_two = triangle(channel_upper, F(reduced["weighted_upper_rational"]))
        upper_three = triangle(channel_upper, contact_upper, F(final["weighted_upper_rational"]))
        direct = F(case["retained_eta_descendant_response_upper_exact"])
        rows.append({"case": name, "eta": str(eta), "rho": str(rho),
                     "result": str(path), "result_sha256": fingerprint(path),
                     "exact_archive": data["exact_archive"],
                     "exact_archive_sha256": data["exact_archive_sha256"],
                     "final_remainder_eta_response": pack_interval(F(final["weighted_lower_rational"]), F(final["weighted_upper_rational"])),
                     "channel_complement_eta_response": pack_interval(F(reduced["weighted_lower_rational"]), F(reduced["weighted_upper_rational"])),
                     "eta_completed_channel_upper_rational": str(channel_upper),
                     "eta_contact_primitive_upper_rational": str(contact_upper),
                     "eta_two_part_triangle_upper_rational": str(upper_two),
                     "eta_three_part_triangle_upper_rational": str(upper_three),
                     "retained_direct_eta_Ca_upper_rational": str(direct),
                     "decomposition_improves_retained_direct_bound": min(upper_two, upper_three) < direct,
                     "weight_decomposition": data["source"]["final_remainder"]["weight_decomposition"],
                     "verification": data["verification"]})
    report = {"scope": "Two fixed span8 joint first trials; response trials only. The infinite source oracle and full norm remain exact. Different source response bounds are not additive.",
              "contact_primitive_source": "local-source-inverse.md Eq(6)",
              "contact_primitive_norm_squared_exact": str(primitive_norm), "case": rows}
    target = directory/"relative-remainder-summary.json"
    target.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"summary": str(target), "new_solve": False}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("unit", "curve"))
    parser.add_argument("--summarize-existing", action="store_true")
    parser.add_argument("--projection-data", type=Path, default=Path(__file__).with_name("relative-current-projection-data.json"))
    parser.add_argument("--contact-data", type=Path, default=Path(__file__).with_name("relative-contact-check.json"))
    parser.add_argument("--include-reduced", action="store_true")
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
    case = next(row for row in data["case"] if row["trial_span"] == 8 and row["selection"] == "joint" and F(row["eta"]) == eta)
    rho = F(case["rho"])
    domain = {"b": Basis(8, True, 1), "y": Basis(8, False, 1)}
    output = {"b": Basis(9, True, 1), "y": Basis(9, False, 1)}
    operators = {"b": matrix(domain["b"], output["y"], "delta"),
                 "y": matrix(domain["y"], output["b"], "delta")}
    for key in domain:
        assert output[key].representative[:len(domain[key])] == domain[key].representative
    build_seconds = time.monotonic()-started
    selected, arrays, summary = {}, {}, {}
    for name in (["final_remainder", "channel_complement"] if args.include_reduced else ["final_remainder"]):
        record = make_record(case, args.projection_data, args.contact_data, name == "final_remainder")
        oracle = SourceOracle(record)
        checks = check_oracle(oracle, output["y"])
        numerical, solver = solve_response(oracle, rho, domain, output, operators, args.rtol, started+args.seconds)
        trials = {key: domain[key].quantize(value, args.bits) for key, value in numerical.items()}
        certificate = certify_remainder(eta, rho, trials["b"], trials["y"], oracle.norm_squared, oracle.inner)
        selected[name] = {"oracle": record, "trial": {key: encode_vector(value) for key, value in trials.items()},
                          "certificate": certificate}
        for key, value in numerical.items():
            arrays[f"{name}_{key}"] = value
        summary[name] = {"certificate": certificate, "solver": solver, "oracle_check": checks,
                         "weight_decomposition": weight_report(oracle)}
    npz = args.output.with_suffix(".npz")
    arrays.update({f"{key}_representative": np.asarray(basis.representative, dtype=np.uint64)
                   for key, basis in domain.items()})
    np.savez_compressed(npz, **arrays)
    archive_path = args.output.with_name(args.output.stem+"-trial.json.gz")
    archive = {"eta": str(eta), "rho": str(rho), "span": 8, "residual_span": 9,
               "dyadic_bits": args.bits, "source": selected}
    with gzip.open(archive_path, "wt") as stream:
        json.dump(archive, stream, separators=(",", ":"))
        stream.write("\n")
    verified = verify_saved(archive_path)
    result = {"eta": str(eta), "rho": str(rho), "trial_span": 8, "full_delta_output_span": 9,
              "first_trial_fixed": True, "first_trial_selection": "joint", "dyadic_bits": args.bits,
              "normalization": "Physical current descendants; eta times Abel response, no susceptibility division",
              "source": summary, "build_seconds": round(build_seconds, 3),
              "domain_dimension": {key: len(basis) for key, basis in domain.items()},
              "output_dimension": {key: len(basis) for key, basis in output.items()},
              "retained_direct_eta_descendant_lower_exact": case["retained_eta_descendant_response_lower_exact"],
              "retained_direct_eta_descendant_upper_exact": case["retained_eta_descendant_response_upper_exact"],
              "exact_archive": str(archive_path), "exact_archive_sha256": fingerprint(archive_path),
              "numerical_archive": str(npz), "verification": verified,
              "peak_resident_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform == "darwin" else 1024),
              "elapsed_seconds": round(time.monotonic()-started, 3)}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"output": str(args.output), "elapsed_seconds": result["elapsed_seconds"],
                      "exact_archive_readback": verified}), flush=True)


if __name__ == "__main__":
    main()
