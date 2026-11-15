# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact overlaps and infinite-channel decomposition of saved descendants.

The physical relative currents are assembled before translation anchoring.
Only their overlap sequence is finitely supported; the Gram inverse and its
alternating geometric coefficient tail are evaluated without a finite cutoff.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
import gzip
import hashlib
import json
from math import lcm
from pathlib import Path
import time

from current_moment import G, H
from curvature_resolvent import CHI, RationalVector, combine, dot
from joint_descendant_certificate import SOURCE, decode_vector, vertex
from local_current_corrector import even_y, reverse


DEFAULT_ARCHIVES = (
    "joint-descendant-span-six-unit-trial.json.gz",
    "joint-descendant-span-eight-unit-trial.json.gz",
    "joint-descendant-span-eight-curve-trial.json.gz",
)
CONTACT = RationalVector({6: 1, 9: 1})  # YX+XY.


def density(site):
    return ((F(1), {site: 3, site + 1: 3}),
            (G / 2, {site: 1}), (G / 2, {site + 1: 1}),
            (H / 2, {site: 3}), (H / 2, {site + 1: 3}))


def current(site):
    return ((G, {site: 2, site + 1: 3}),
            (-G, {site - 1: 3, site: 2}))


def anchored_word(sites):
    first = min(sites)
    return sum(pauli << (2 * (site - first)) for site, pauli in sites.items())


def vector_from_coefficients(coefficients):
    coefficients = {word: value for word, value in coefficients.items() if value}
    denominator = lcm(*(value.denominator for value in coefficients.values())) if coefficients else 1
    return RationalVector({word: int(value * denominator) for word, value in coefficients.items()}, denominator).clean()


def separated_product(left, right):
    result = defaultdict(F)
    for a, first in left:
        for b, second in right:
            assert not first.keys() & second.keys()
            result[anchored_word(first | second)] += a * b
    return vector_from_coefficients(result)


def relative_current(separation):
    if separation < 3:
        raise ValueError("This disjoint-factor construction starts at separation three")
    left = separated_product(current(0), density(separation))
    right = separated_product(density(0), current(separation + 1))
    return combine((F(1), left), (F(-1), right))


def word_span(word):
    return (word.bit_length() + 1) // 2


def check_channel(currents):
    c0, c1 = (CHI + 1) / 2, (CHI - 1) / 4
    for r, vector in currents.items():
        assert min(map(word_span, vector.numerator)) == r + 1
        assert max(map(word_span, vector.numerator)) == r + 3
        assert dot(CONTACT, vector) == 0
        assert all(not even_y(word) and vector.numerator.get(reverse(word)) == value
                   for word, value in vector.numerator.items())
        for s, other in currents.items():
            expected = 4 * G * G * (c0 if r == s else c1 if abs(r - s) == 1 else F(0))
            assert dot(vector, other) == expected
    for r in (5, 6):
        product = separated_product(density(0), density(r))
        assert not combine((F(1), product.a()), (F(-1), currents[r]),
                           (F(1), currents[r - 1])).numerator
    return {"exact_physical_gram": True, "minimum_span": "r+1",
            "maximum_span": "r+3", "contact_orthogonality": True,
            "reflection_even_odd_Y": True, "continuity_identity": True,
            "gram_diagonal_exact": str(4 * G * G * c0),
            "gram_off_diagonal_exact": str(4 * G * G * c1)}


def collect(archives, contact_archive):
    currents = {r: relative_current(r) for r in range(4, 10)}
    checks = check_channel(currents)
    delta_j = SOURCE.a()
    contact_data = json.loads(contact_archive.read_text())
    a3_squared = F(next(row["norm_squared_exact"] for row in contact_data["primitive_norm"] if row["r"] == 3))
    assert a3_squared == F(5415184313482581, 128000000000000)
    cases = []
    for archive_path in archives:
        with gzip.open(archive_path, "rt") as stream:
            archive = json.load(stream)
        fingerprint = hashlib.sha256(archive_path.read_bytes()).hexdigest()
        for selection, key in (("joint", "a"), ("sequential", "a0")):
            first = decode_vector(archive["trials"][key])
            source = vertex(first)
            span = max(map(word_span, source.numerator), default=0)
            norm = dot(source, source)
            overlap_v = dot(CONTACT, source)
            residual_overlap = dot(SOURCE, SOURCE) + dot(delta_j, first)
            forced_overlap = (residual_overlap - 2 * G * G) / (2 * H)
            assert overlap_v == forced_overlap
            overlaps = [dot(currents[r], source) for r in range(4, span)]
            # The first omitted coordinates vanish by disjoint span; all later
            # coordinates vanish by the same r+1 minimum-span argument.
            omitted = {r: dot(currents[r], source) for r in range(max(4, span), min(10, span + 2))}
            assert not any(omitted.values())
            assert all(not even_y(word) and source.numerator.get(reverse(word)) == value
                       for word, value in source.numerator.items())
            cases.append({"archive": str(archive_path), "archive_sha256": fingerprint,
                          "selection": selection, "first_trial_key": key,
                          "eta": archive["eta"], "rho": archive["rho"], "weight": archive["weight"],
                          "trial_span": archive["span"], "source_span": span,
                          "source_terms": len(source.numerator),
                          "source_norm_squared_exact": str(norm),
                          "contact_overlap_exact": str(overlap_v),
                          "contact_coefficient_exact": str(overlap_v / 2),
                          "contact_norm_squared_exact": str(overlap_v * overlap_v / 2),
                          "first_residual_current_overlap_exact": str(residual_overlap),
                          "forced_contact_identity": True,
                          "overlap_first_separation": 4,
                          "overlap_last_possible_separation": span - 1,
                          "overlap_exact": [str(value) for value in overlaps],
                          "first_omitted_overlap_exact": {str(r): str(value) for r, value in omitted.items()},
                          "overlap_tail_reason": "D_r has minimum Pauli span r+1, while z=C a has span at most source_span"})
    return {"source": "z=C a, C=(T_L-T_R)/2, physical first source j=g(YZ-ZY)",
            "g_exact": str(G), "h_exact": str(H), "chi_exact": str(CHI),
            "relative_current_definition": "D_r=j_0 e_r-e_0 j_(r+1), symmetric local e and physical local j",
            "contact_archive": str(contact_archive), "a3_norm_squared_exact": str(a3_squared),
            "contact_norm_reused_without_rechecking": True,
            "channel_check": checks, "case": cases}


def read_label_vector(encoded):
    alphabet = {"I": 0, "X": 1, "Y": 2, "Z": 3}
    coefficients = {}
    for label, value in encoded.items():
        word = sum(alphabet[symbol] << (2 * site) for site, symbol in enumerate(label))
        assert word and word & 3
        coefficients[word] = F(value)
    return vector_from_coefficients(coefficients)


def add_completed_channel(data, contact_archive, digits):
    """Add the finite-rank contact correction to the exact infinite tail."""
    from relative_current_radical import (
        QChi, pack_field, pack_interval, project_completed_channel,
        sqrt_interval, unpack_field,
    )
    contact_data = json.loads(contact_archive.read_text())
    primitives = [read_label_vector(contact_data["primitive"][f"B{i}"]) for i in range(4)]
    # These identities were already proved in the authoritative contact
    # archive. Applying delta constructs the two vectors not explicitly saved.
    contacts = [read_label_vector(contact_data["D0"]), read_label_vector(contact_data["D1"]),
                primitives[2].a(), primitives[3].a()]
    transformed_contacts = [vertex(vector) for vector in contacts]
    gram = [[dot(left, right) for right in contacts] for left in contacts]
    primitive_gram = [[dot(left, right) for right in primitives] for left in primitives]
    max_span = max(word_span(word) for vector in contacts for word in vector.numerator)
    tail = {r: relative_current(r) for r in range(4, max_span + 2)}
    coupling = [[dot(vector, tail[r]) for r in range(4, max_span)] for vector in contacts]
    assert all(dot(vector, tail[r]) == 0 for vector in contacts for r in (max_span, max_span + 1))
    assert all(dot(CONTACT, vector) == 0 for vector in contacts)
    data["completed_channel_static"] = {
        "contact_vector_recipe": ["archive D0", "archive D1", "delta archive B2", "delta archive B3"],
        "contact_gram_exact": [[str(value) for value in row] for row in gram],
        "primitive_gram_exact": [[str(value) for value in row] for row in primitive_gram],
        "contact_tail_first_separation": 4,
        "contact_tail_last_possible_separation": max_span - 1,
        "contact_tail_gram_exact": [[str(value) for value in row] for row in coupling],
        "contact_v_orthogonal_to_all_D": True,
        "omitted_contact_tail_entries_vanish_by_span": True,
    }
    loaded = {}
    for case in data["case"]:
        path = case["archive"]
        if path not in loaded:
            with gzip.open(path, "rt") as stream:
                archive = json.load(stream)
            loaded[path] = ({key: decode_vector(archive["trials"][key]) for key in ("a", "a0")},
                            archive["certificate"])
        first = loaded[path][0][case["first_trial_key"]]
        direct = loaded[path][1][case["selection"]]
        dc = [dot(vector, first) for vector in transformed_contacts]
        dt = [F(value) for value in case["overlap_exact"]]
        completed = project_completed_channel(dc, dt, gram, coupling, digits=digits)
        projection = unpack_field(completed["projection_norm_squared"])
        separate = unpack_field(case["decomposition"]["channel"]["projection_norm_squared"])
        assert separate == unpack_field(completed["separated_projection_norm_squared"])
        norm = F(case["source_norm_squared_exact"])
        contact_norm = F(case["contact_norm_squared_exact"])
        remainder = QChi(norm - contact_norm) - projection
        complement = QChi(norm) - projection
        assert remainder >= 0
        c = [unpack_field(value) for value in completed["contact_coefficient"]]
        sigma = unpack_field(completed["tail"]["coefficient_sum"])
        cumulative_l2 = unpack_field(completed["tail"]["cumulative_l2_norm_squared"])
        t = [value + (sigma if i == 3 else 0) for i, value in enumerate(c)]
        finite_primitive_norm = sum((t[i] * primitive_gram[i][j] * t[j]
                                     for i in range(4) for j in range(4)), QChi())
        assert finite_primitive_norm >= 0
        b_lo, b_hi = sqrt_interval(finite_primitive_norm, digits)
        f_lo, f_hi = sqrt_interval(cumulative_l2, digits)
        primitive_lo, primitive_hi = (b_lo + CHI*f_lo)**2, (b_hi + CHI*f_hi)**2
        eta, rho = F(case["eta"]), F(case["rho"])
        channel_primitive_upper = eta * rho * primitive_hi
        channel_trivial = eta * projection / rho
        channel_upper = min(channel_primitive_upper, channel_trivial.interval(digits)[1])
        complement_bound = eta * complement / rho
        first_root = sqrt_interval(QChi(channel_upper), digits)[1]
        second_root = sqrt_interval(complement_bound, digits)[1]
        triangle = (first_root + second_root)**2
        total_upper = min(triangle, eta * norm / rho)
        direct_upper = F(direct["eta_selected_descendant_upper_exact"])
        coefficient_l1 = sum((abs(value) for value in c), QChi()) + unpack_field(completed["tail"]["coefficient_l1_norm"])
        case["contact_completed_overlap_exact"] = list(map(str, dc))
        case["completed_decomposition"] = {
            "channel": completed,
            "completed_coefficient_l1_norm": pack_field(coefficient_l1, digits, nonnegative=True),
            "projection_fraction_of_source_norm_squared": pack_field(projection / norm, digits, nonnegative=True),
            "forced_v_fraction_of_source_norm_squared": str(contact_norm / norm),
            "orthogonal_remainder_norm_squared": pack_field(remainder, digits, nonnegative=True),
            "orthogonal_remainder_fraction": pack_field(remainder / norm, digits, nonnegative=True),
            "finite_primitive_coefficient": [pack_field(value, digits) for value in t],
            "finite_primitive_norm_squared": pack_field(finite_primitive_norm, digits, nonnegative=True),
            "primitive_triangle_squared_expression": pack_interval(primitive_lo, primitive_hi),
            "eta_completed_channel_primitive_abel_upper_rational": str(channel_primitive_upper),
            "eta_completed_channel_trivial_abel_bound": pack_field(channel_trivial, digits, nonnegative=True),
            "eta_completed_channel_abel_upper_rational": str(channel_upper),
            "eta_complement_trivial_bound": pack_field(complement_bound, digits, nonnegative=True),
            "eta_total_two_part_triangle_upper_rational": str(triangle),
            "eta_total_abel_upper_rational": str(total_upper),
            "improves_retained_direct_descendant_bound": total_upper < direct_upper,
            "primitive_recipe": "sum_i c_i B_i + sigma B3 + sum_{m>=4}F_m P_m; finite primitive norm uses the exact contact Gram",
            "scope": "Contact-completed infinite-channel projection with exact Schur rank/range handling; Abel cross terms bounded by a triangle, not discarded.",
        }
        case["retained_eta_descendant_response_lower_exact"] = direct["eta_selected_descendant_lower_exact"]
        case["retained_eta_descendant_response_upper_exact"] = str(direct_upper)
        case["separated_decomposition_improves_retained_bound"] = F(case["decomposition"]["eta_total_abel_upper_rational"]) < direct_upper
        case["best_combined_eta_descendant_upper_exact"] = str(min(
            total_upper, F(case["decomposition"]["eta_total_abel_upper_rational"]), direct_upper))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, nargs="+")
    parser.add_argument("--contact-archive", type=Path, default=Path(__file__).with_name("relative-contact-check.json"))
    parser.add_argument("--overlap-input", type=Path, help="Reuse the exact scalar overlap record")
    parser.add_argument("--overlap-only", action="store_true")
    parser.add_argument("--separated-only", action="store_true")
    parser.add_argument("--digits", type=int, default=40)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("relative-current-projection-data.json"))
    args = parser.parse_args()
    started = time.monotonic()
    if args.overlap_input:
        data = json.loads(args.overlap_input.read_text())
        for case in data["case"]:
            assert hashlib.sha256(Path(case["archive"]).read_bytes()).hexdigest() == case["archive_sha256"]
    else:
        archives = args.archive or [Path(__file__).with_name(name) for name in DEFAULT_ARCHIVES]
        data = collect(archives, args.contact_archive)
    if not args.overlap_only:
        from relative_current_radical import decompose_source
        a3_squared = F(data["a3_norm_squared_exact"])
        for case in data["case"]:
            if "decomposition" not in case or data.get("interval_digits", 40) != args.digits:
                case["decomposition"] = decompose_source(
                    [F(value) for value in case["overlap_exact"]],
                    F(case["source_norm_squared_exact"]), F(case["contact_overlap_exact"]),
                    F(case["eta"]), F(case["rho"]), a3_norm_squared=a3_squared, digits=args.digits)
        if not args.separated_only:
            add_completed_channel(data, args.contact_archive, args.digits)
        data["interval_digits"] = args.digits
    data["scope"] = ("Exact finite overlaps for six selected sources; no optimization. "
                     "Full decomposition uses the infinite half-line inverse and exact geometric tails; "
                     "static orthogonality is not dynamical orthogonality.")
    data["elapsed_seconds"] = round(time.monotonic() - started, 3)
    args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"source_count": len(data["case"]), "overlap_only": args.overlap_only,
                      "output": str(args.output), "elapsed_seconds": data["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
