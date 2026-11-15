# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Certify finite-support optimization error and a tensor-rank penalty.

The reference trials are existing exact full-space archives. Normal residuals
are evaluated with the complete exterior action before the final restriction.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
import gzip
import json
from math import isqrt, lcm
from pathlib import Path
import time

import numpy as np

from curvature_resolvent import PREF, QINT, RationalVector, SCALE, transitions, index
from joint_memory_certificate import (
    ComplexRationalVector, complex_combine, decode_vector, rational_kinematics,
)


def sqrt_upper(value, bits=80):
    denominator = 1 << bits
    numerator = value.numerator * denominator * denominator
    root = isqrt(numerator // value.denominator)
    if root * root * value.denominator < numerator:
        root += 1
    return F(root, denominator)


def delta_exact(vector, sine, cosine, maximum_span=None):
    """One integer phase-weighted transition pass, then exact output Q."""
    denominator = lcm(vector.real.denominator, vector.imag.denominator)
    real_scale = denominator // vector.real.denominator
    imag_scale = denominator // vector.imag.denominator
    phase_denominator = lcm(sine.denominator, cosine.denominator)
    phase_cosine = cosine.numerator * (phase_denominator // cosine.denominator)
    phase_sine = sine.numerator * (phase_denominator // sine.denominator)
    real, imag = defaultdict(int), defaultdict(int)
    ceiling = 1 << (2 * maximum_span) if maximum_span else None
    for word in vector.real.numerator.keys() | vector.imag.numerator.keys():
        ar = vector.real.numerator.get(word, 0) * real_scale
        ai = vector.imag.numerator.get(word, 0) * imag_scale
        for target, coefficient, shift in transitions(word):
            if ceiling is not None and target >= ceiling:
                continue
            pr = phase_cosine if shift else phase_denominator
            pi = shift * phase_sine
            real[target] += coefficient * (ar * pr - ai * pi)
            imag[target] += coefficient * (ai * pr + ar * pi)
    denominator *= SCALE * phase_denominator
    return ComplexRationalVector(RationalVector(dict(real), denominator).project(),
                                 RationalVector(dict(imag), denominator).project())


def check_action():
    vector = ComplexRationalVector(
        RationalVector({1: 7, 11: -3, 15: 2, 45: 5}, 16).project(),
        RationalVector({3: 4, 14: 9, 59: -2}, 32).project(),
    )
    sine, cosine, _ = rational_kinematics(F(1, 2), F(1))
    expected, actual = vector.delta(sine, cosine), delta_exact(vector, sine, cosine)
    assert complex_combine((F(1), actual), (F(-1), expected)).norm_squared() == 0
    restricted = delta_exact(vector, sine, cosine, maximum_span=2)
    for label in ("real", "imag"):
        component = getattr(expected, label)
        projected = RationalVector({word: value for word, value in component.numerator.items()
                                    if word < 16}, component.denominator)
        assert getattr(restricted, label) == projected.clean()


def dense_matrix(vector, span, cut):
    denominator = lcm(vector.real.denominator, vector.imag.denominator)
    arrays = []
    size = 3 * 4 ** (span - 1)
    for component in (vector.real, vector.imag):
        data = np.zeros(size, dtype=object)
        scale = denominator // component.denominator
        for word, value in component.numerator.items():
            data[index(word)] = value * scale
        arrays.append(data.reshape((3 * 4 ** (cut - 1), 4 ** (span - cut)), order="F"))
    return arrays[0], arrays[1], denominator


def normal_report(archive_path, t, z):
    check_action()
    with gzip.open(archive_path, "rt") as stream:
        archive = json.load(stream)
    entry = next(row for row in archive["trial"] if F(row["t"]) == t and F(row["z"]) == z)
    span = archive["span"]
    pair = {role: decode_vector(entry[role]) for role in ("primal", "dual")}
    for vector in pair.values():
        for component in (vector.real, vector.imag):
            assert all(word < 4**span for word in component.numerator)
            assert sum(value * component.numerator.get(word, 0) for word, value in QINT.items()) == 0
    source = ComplexRationalVector(RationalVector({11: 1}), RationalVector({}))
    sine, cosine, eta = rational_kinematics(t, z)
    du = delta_exact(source, sine, cosine, maximum_span=span)
    rows = {}
    for role, vector in pair.items():
        started = time.monotonic()
        derivative = delta_exact(vector, sine, cosine)
        second = delta_exact(derivative, sine, cosine, maximum_span=span)
        rhs = (F(1), du) if role == "primal" else (-eta, source)
        residual = complex_combine((eta * eta, vector), (F(-1), second), rhs)
        norm_squared = residual.norm_squared()
        rows[role] = {
            "normal_residual_squared_exact": str(norm_squared),
            "distance_to_full_support_optimizer_upper_exact": str(sqrt_upper(norm_squared) / (eta * eta)),
            "objective_suboptimality_upper_exact": str(norm_squared / eta**3),
            "distance_upper_numeric": float(sqrt_upper(norm_squared) / (eta * eta)),
            "suboptimality_upper_numeric": float(norm_squared / eta**3),
            "elapsed_seconds": time.monotonic() - started,
        }
        print(json.dumps({"role": role, **rows[role]}), flush=True)
    reference_gap = F(entry["certificate"]["primal_exact"]) - F(entry["certificate"]["dual_exact"])
    lower_gap = max(F(0), reference_gap - sum(F(row["objective_suboptimality_upper_exact"]) for row in rows.values()))
    report = {"archive": str(archive_path), "span": span, "t": str(t), "z": str(z),
              "eta": str(eta), "prefactor": str(PREF), "trial": rows,
              "reference_unprefactored_gap_exact": str(reference_gap),
              "optimal_full_support_gap_lower_exact": str(lower_gap),
              "physical_full_support_gap_lower_exact": str(PREF * lower_gap),
              "physical_full_support_gap_upper_exact": str(PREF * reference_gap),
              "action_check": "exact phase transition comparison passed"}
    return report, pair


def factor_report(path, vector, span, cut, ranks, verify=False):
    from schmidt_tail_certificate import (
        certify_schmidt_tail, load_factor_archive, matrix_fingerprint,
        rounded_svd_factors, save_factor_archive,
    )
    real, imag, denominator = dense_matrix(vector, span, cut)
    fingerprint = matrix_fingerprint(real, imag, denominator)
    if path.exists():
        restored = load_factor_archive(path)
        report = restored["certificate"]
        if report is None or report["matrix_fingerprint"] != fingerprint:
            raise ValueError(f"Existing factor archive does not certify this matrix: {path}")
        assert set(ranks) <= {row["rank"] for row in report["bound"]}
        if verify:
            recomputed, _ = certify_schmidt_tail(real, imag, denominator,
                                                [row["rank"] for row in report["bound"]], factors=restored)
            assert recomputed == report
        return report, {"path": str(path), "exact_input_match": True,
                        "existing_certificate_reused": not verify, "exact_recomputation": verify}
    factors = rounded_svd_factors(real, imag, denominator, bits=40)
    metadata = {"span": span, "cut": cut, "matrix_fingerprint": fingerprint}
    save_factor_archive(path, factors, metadata=metadata)
    restored = load_factor_archive(path)
    report, _ = certify_schmidt_tail(real, imag, denominator, ranks, factors=restored)
    save_factor_archive(path, factors, certificate=report, metadata=metadata)
    final = load_factor_archive(path)
    assert final["certificate"] == report
    assert all(np.array_equal(final[key], restored[key]) for key in ("ur", "ui", "vr", "vi", "s"))
    return report, {"path": str(path), "exact_input_match": True,
                    "contracted_loaded_factors": True, "saved_factor_readback": True}


def rank_report(normal, pair, cut, ranks, primal_factor, dual_factor, verify=False):
    span, eta, prefactor = normal["span"], F(normal["eta"]), F(normal["prefactor"])
    if not 1 <= cut < span:
        raise ValueError("The Schmidt cut must lie strictly inside the trial span")
    density_rank = 2 if cut == 1 else 1
    relaxed_ranks = [rank + density_rank for rank in ranks]
    tail, archive = {}, {}
    for role, path in (("primal", primal_factor), ("dual", dual_factor)):
        tail[role], archive[role] = factor_report(path, pair[role], span, cut, relaxed_ranks, verify)
    by_rank = {role: {row["rank"]: row for row in report["bound"]} for role, report in tail.items()}
    rows = []
    for rank in ranks:
        distance = {}
        for role in ("primal", "dual"):
            reference_tail = by_rank[role][rank + density_rank]["tail_lower"]
            reference_error = F(normal["trial"][role]["distance_to_full_support_optimizer_upper_exact"])
            distance[role] = max(F(0), reference_tail - reference_error)
        penalty = prefactor * eta * sum(value * value for value in distance.values())
        lower_gap = F(normal["physical_full_support_gap_lower_exact"]) + penalty
        row = {"raw_tensor_bond_cap": rank, "projected_schmidt_rank_relaxation": rank + density_rank,
               "primal_distance_lower_exact": str(distance["primal"]),
               "dual_distance_lower_exact": str(distance["dual"]),
               "physical_rank_penalty_lower_exact": str(penalty),
               "physical_rank_penalty_lower_numeric": float(penalty),
               "physical_minimum_gap_lower_exact": str(lower_gap),
               "physical_minimum_gap_lower_numeric": float(lower_gap)}
        rows.append(row)
        print(json.dumps({key: row[key] for key in ("raw_tensor_bond_cap", "physical_rank_penalty_lower_numeric", "physical_minimum_gap_lower_numeric")}), flush=True)
    return {"normal_certificate": normal, "cut": cut, "density_schmidt_rank": density_rank,
            "factor_archive": archive, "tail_certificate": tail, "rank": rows,
            "scope": "Rigorous lower bound on the best full primal-dual gap of Q-projected single tensor trains at this fixed support and cut. Not a bound on the scalar physical response or all-scale tensor rank."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=Path(__file__).with_name("joint-memory-certificate-span-eight.trial.json.gz"))
    parser.add_argument("--t", default="1/2")
    parser.add_argument("--z", default="1")
    parser.add_argument("--normal-input", type=Path)
    parser.add_argument("--cut", type=int, default=4)
    parser.add_argument("--rank", type=int, nargs="+", default=[2, 4, 8, 16, 32, 64])
    parser.add_argument("--verify-factors", action="store_true", help="recompute all exact contractions from retained SVD factors")
    parser.add_argument("--primal-factor", type=Path, default=Path(__file__).with_name("joint-schmidt-tail-reference.npz"))
    parser.add_argument("--dual-factor", type=Path, default=Path(__file__).with_name("tensor-rank-bound-dual-factor.npz"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("tensor-rank-bound-normal.json"))
    args = parser.parse_args()
    if args.normal_input:
        normal = json.loads(args.normal_input.read_text())
        assert normal["archive"] == str(args.archive) and F(normal["t"]) == F(args.t) and F(normal["z"]) == F(args.z)
        with gzip.open(args.archive, "rt") as stream:
            reference = json.load(stream)
        assert reference["span"] == normal["span"]
        entry = next(row for row in reference["trial"] if F(row["t"]) == F(args.t) and F(row["z"]) == F(args.z))
        pair = {role: decode_vector(entry[role]) for role in ("primal", "dual")}
        assert F(entry["certificate"]["primal_exact"]) - F(entry["certificate"]["dual_exact"]) == F(normal["reference_unprefactored_gap_exact"])
        for vector in pair.values():
            for component in (vector.real, vector.imag):
                assert sum(value * component.numerator.get(word, 0) for word, value in QINT.items()) == 0
        report = rank_report(normal, pair, args.cut, args.rank, args.primal_factor, args.dual_factor, args.verify_factors)
    else:
        report, _ = normal_report(args.archive, F(args.t), F(args.z))
    args.output.write_text(json.dumps(report, indent=2, default=lambda value: str(value) if isinstance(value, F) else value) + "\n")
    print(json.dumps({"output": str(args.output)}), flush=True)


if __name__ == "__main__":
    main()
