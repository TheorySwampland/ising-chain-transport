# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Endpoint-only descendant postprocess of the original saved output trials.

No solve, commutator, or old certificate is recomputed. The stored pair gap is
used as input; C and C^2 preserve support and are the only vector actions.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path
import time

from current_moment import G
from curvature_resolvent import dot
from joint_descendant_certificate import decode_vector, vertex
from output_atom_certificate import add, encoded, eigen_interval, psd, scale, sqrt_bounds, worst_direction


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def matrix_parse(value):
    return [[F(entry) for entry in row] for row in value]


def normalized_gram(vectors):
    return [[dot(left, right)/2 for right in vectors] for left in vectors]


def canonical_bounds(selected, gap):
    selected_eigen, gap_eigen = eigen_interval(selected), eigen_interval(gap)
    selected_lower = F(selected_eigen["largest_lower_rational"])
    selected_upper = F(selected_eigen["largest_upper_rational"])
    gap_upper = F(gap_eigen["largest_upper_rational"])
    error_root = 2*G*sqrt_bounds(gap_upper)[1]
    lower = max(F(0), sqrt_bounds(max(F(0), selected_lower))[0]-error_root)**2
    upper = (sqrt_bounds(selected_upper)[1]+error_root)**2
    return {"selected_cost_eigenvalue": selected_eigen,
            "saved_gap_eigenvalue": gap_eigen,
            "descendant_error_squared_upper_exact": str(4*G*G*gap_upper),
            "descendant_error_norm_upper_exact": str(error_root),
            "canonical_cost_lower_exact": str(lower), "canonical_cost_upper_exact": str(upper),
            "canonical_cost_lower_display": float(lower), "canonical_cost_upper_display": float(upper),
            "formula": "[max(0,sqrt(lambda_max(H_C))-2g sqrt(lambda_max(Delta))))², (sqrt(lambda_max(H_C))+2g sqrt(lambda_max(Delta)))²] with outward rational roots",
            "scope": "Bounds canonical epsilon||C a_epsilon^V||op² at this one epsilon using the retained pair gap; no asymptotic inference."}


def add_abel_cap(result, saved_primal):
    eigen = eigen_interval(saved_primal)
    upper = 4*G*G*F(eigen["largest_upper_rational"])
    bound = result["canonical_cost_bound"]
    best = min(upper, F(bound["canonical_cost_upper_exact"]))
    bound.update({"saved_abel_primal_eigenvalue": eigen,
                  "generic_abel_cost_upper_exact": str(upper),
                  "generic_abel_cost_upper_display": float(upper),
                  "best_canonical_cost_upper_exact": str(best),
                  "best_canonical_cost_upper_display": float(best),
                  "generic_cap_reason": "H_exact<=4g² epsilon a_exact†a_exact<=4g² M_V(epsilon)<=4g² P; scalar norm cap only"})
    result["saved_abel_primal_matrix_exact"] = encoded(saved_primal)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=Path(__file__).with_name("output-atom-span-ten.trial.json.gz"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("output-descendant-cost.json"))
    parser.add_argument("--refresh-scalar-bounds", action="store_true")
    args = parser.parse_args()
    started = time.monotonic()
    with gzip.open(args.archive, "rt") as stream:
        archive = json.load(stream)
    if args.refresh_scalar_bounds:
        result = json.loads(args.output.read_text())
        assert result["source_archive_sha256"] == fingerprint(args.archive)
        add_abel_cap(result, matrix_parse(archive["certificate"]["abel_primal_matrix_exact"]))
        args.output.write_text(json.dumps(result, indent=2)+"\n")
        print(json.dumps({"best_canonical_upper": result["canonical_cost_bound"]["best_canonical_cost_upper_display"],
                          "endpoint_actions": 0, "commutator_evaluations": 0, "numerical_solves": 0}), flush=True)
        return
    epsilon = F(archive["eta"])
    assert epsilon == F(1, 10)
    primal = [decode_vector(archive["trial"][name]) for name in ("a1", "a2")]
    # Read stored certificates only. Do not call their certify functions.
    saved = archive["certificate"]
    gap = matrix_parse(saved["abel_gap_matrix_exact"])
    primitive = matrix_parse(saved["original"]["GA_exact"])
    del archive
    descendant = [vertex(vector) for vector in primal]
    h_c = scale(epsilon, normalized_gram(descendant))
    second = [vertex(vector) for vector in descendant]
    h_c4 = scale(epsilon, normalized_gram(second))
    del second, descendant, primal
    x, y = scale(1/(G*G), h_c), scale(1/(G**4), h_c4)
    mass_g = scale(F(1, 3), add(scale(F(4), x), scale(F(-1), y)))
    mass_2g = scale(F(1, 12), add(y, scale(F(-1), x)))
    mass_nonzero = add(mass_g, mass_2g)
    total_mass = scale(epsilon, primitive)
    mass_kernel = add(total_mass, scale(F(-1), mass_nonzero))
    assert h_c == add(scale(G*G, mass_g), scale(4*G*G, mass_2g))
    assert mass_nonzero == scale(F(1, 4), add(scale(F(5), x), scale(F(-1), y)))
    assert all(psd(value) for value in (h_c, mass_g, mass_2g, mass_nonzero, mass_kernel, gap))
    bounds = canonical_bounds(h_c, gap)
    result = {"epsilon": str(epsilon), "g_exact": str(G),
              "source_normalization": "V=(XIY+YIX,XZY+YZX)/sqrt(2)",
              "primal_selection": "Original saved a1,a2 at epsilon=.1; atom retune_T was not applied",
              "H_C_exact": encoded(h_c), "H_C4_exact": encoded(h_c4),
              "selected_worst_cost_direction_approx": worst_direction(h_c),
              "saved_pair_gap_exact": encoded(gap), "saved_original_primitive_gram_exact": encoded(primitive),
              "canonical_cost_bound": bounds,
              "C_spectrum_exact": [str(value*G) for value in (-2, -1, 0, 1, 2)],
              "regularized_C_spectral_mass": {
                  "abs_C_eq_g_exact": encoded(mass_g), "abs_C_eq_2g_exact": encoded(mass_2g),
                  "outside_ker_C_exact": encoded(mass_nonzero), "ker_C_exact": encoded(mass_kernel),
                  "total_corrector_mass_exact": encoded(total_mass),
                  "outside_ker_C_eigenvalue": eigen_interval(mass_nonzero),
                  "ker_C_eigenvalue": eigen_interval(mass_kernel)},
              "C_projection_identity": "P_(C!=0)=(5 C²/g²-C⁴/g⁴)/4; P_|C|=g=(4 C²/g²-C⁴/g⁴)/3; P_|C|=2g=(C⁴/g⁴-C²/g²)/12",
              "canonical_mass_equivalence": "g² epsilon||P_(kerC)^perp a_exact||op² <= chi_V(epsilon) <=4g² epsilon||P_(kerC)^perp a_exact||op²",
              "directionwise_bound": "For each c, (sqrt(c†H_Cc)-2g sqrt(c†Delta c))_+² <= epsilon||C a_exact c||² <= (sqrt(c†H_Cc)+2g sqrt(c†Delta c))²",
              "matrix_young_bounds": "For theta>0: H_C/(1+theta)-(4g²/theta)Delta <= H_exact <=(1+theta)H_C+(1+1/theta)4g²Delta",
              "spectral_mass_identities_checked_exactly": True,
              "old_pair_gap_reused_without_recertification": True,
              "commutator_evaluations": 0, "numerical_solves": 0,
              "endpoint_actions": "C applied to each original primitive, then C again only for its spectral-mass decomposition",
              "source_archive": str(args.archive), "source_archive_sha256": fingerprint(args.archive),
              "elapsed_seconds": round(time.monotonic()-started, 3),
              "scope": "One new endpoint descendant quantity from old exact trial data. ker(C) is not the Hamiltonian invariant subspace; no limiting value or decay rate follows from this point."}
    add_abel_cap(result, matrix_parse(saved["abel_primal_matrix_exact"]))
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"result": str(args.output), "selected_cost_upper": bounds["selected_cost_eigenvalue"]["largest_upper"],
                      "canonical_cost_interval_display": [bounds["canonical_cost_lower_display"], bounds["canonical_cost_upper_display"]],
                      "commutator_evaluations": 0, "elapsed_seconds": result["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
