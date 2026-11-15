# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact sparse four-trial certificate for the flexible descendant minimum.

Physical source f=g(YZ-ZY), vertex C=(T_L-T_R)/2, full delta_0.
The observable is J_min(eta,rho,weight), not memory or a diffusion coefficient.
All exterior rows are retained. Real trials suffice for these real operators;
no energy projection or symmetry projection is imposed by this certificate.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
import gzip
import json
from math import nextafter
from pathlib import Path
import time

from curvature_resolvent import RationalVector, combine, dot
from current_moment import G


SOURCE = RationalVector({14: G.numerator, 11: -G.numerator}, G.denominator)


def _validate(vector: RationalVector) -> None:
    if not isinstance(vector.denominator, int) or vector.denominator <= 0:
        raise ValueError("Require a positive integer denominator")
    if any(not isinstance(word, int) or word <= 0 or not word & 3
           or not isinstance(value, int) for word, value in vector.numerator.items()):
        raise ValueError("Require anchored positive integer words and integer coefficients")


def span(vector: RationalVector) -> int:
    return max(((word.bit_length() + 1) // 2 for word, value in vector.numerator.items() if value),
               default=0)


def vertex(vector: RationalVector) -> RationalVector:
    """Exact T_-: coefficient -g on the left flip and +g on the right.

    A Y or Z endpoint is flipped to the other letter; X gives zero. For a
    one-site word the two contributions cancel exactly, as required by the
    balanced endpoint gauge. Support never increases.
    """
    result = defaultdict(int)
    for word, coefficient in vector.numerator.items():
        last_shift = 2 * (((word.bit_length() + 1) // 2) - 1)
        if (word & 3) in (2, 3):
            result[word ^ 1] -= G.numerator * coefficient
        if ((word >> last_shift) & 3) in (2, 3):
            result[word ^ (1 << last_shift)] += G.numerator * coefficient
    return RationalVector(dict(result), G.denominator * vector.denominator).clean()


def encode_vector(vector: RationalVector) -> dict:
    _validate(vector)
    return {"denominator": str(vector.denominator),
            "numerator": [[word, str(value)] for word, value in sorted(vector.numerator.items())
                          if value]}


def decode_vector(encoded: dict) -> RationalVector:
    entries = encoded["numerator"]
    if len({int(word) for word, _ in entries}) != len(entries):
        raise ValueError("Duplicate words in rational archive")
    vector = RationalVector({int(word): int(value) for word, value in entries},
                            int(encoded["denominator"]))
    _validate(vector)
    return vector


def _display(value: F, direction: float) -> float:
    return nextafter(float(value), direction)


def certify(eta, rho, weight, a: RationalVector, b: RationalVector,
            x: RationalVector, y: RationalVector) -> dict:
    """Enclose the full-space joint variational minimum with four exact trials."""
    eta, rho, weight = F(eta), F(rho), F(weight)
    if min(eta, rho, weight) <= 0:
        raise ValueError("eta, rho, and weight must be positive")
    vectors = {"a": a, "b": b, "x": x, "y": y}
    for vector in vectors.values():
        _validate(vector)
    da, db, dx, dy = (vector.a() for vector in (a, b, x, y))
    ca, cy = vertex(a), vertex(y)
    r0 = combine((F(1), SOURCE), (F(-1), da))
    r1 = combine((F(1), ca), (F(-1), db))
    adjoint_a = combine((F(1), dx), (F(1), cy))
    norms = {name: dot(vector, vector) for name, vector in vectors.items()}
    norm_r0, norm_r1 = dot(r0, r0), dot(r1, r1)
    initial_primal = eta * norms["a"] + norm_r0 / eta
    descendant_primal = rho * norms["b"] + norm_r1 / rho
    weighted_descendant = eta * descendant_primal
    primal = initial_primal + weight * weighted_descendant
    dual = (2 * dot(SOURCE, x) - eta * norms["x"]
            - rho * norms["y"] / (weight * eta)
            - dot(adjoint_a, adjoint_a) / eta
            - dot(dy, dy) / (weight * eta * rho))

    defect = {
        "a_stationarity": combine((F(1), a), (1 / eta, adjoint_a)),
        "b_stationarity": combine((F(1), b), (1 / (weight * eta * rho), dy)),
        "initial_source": combine((F(1), r0), (-eta, x)),
        "descendant_source": combine((F(1), r1), (-rho / (weight * eta), y)),
    }
    defect_weight = {"a_stationarity": eta, "b_stationarity": weight * eta * rho,
                     "initial_source": 1 / eta, "descendant_source": weight * eta / rho}
    defect_norm = {name: dot(vector, vector) for name, vector in defect.items()}
    contribution = {name: defect_weight[name] * squared for name, squared in defect_norm.items()}
    gap = sum(contribution.values(), F(0))
    assert primal - dual == gap
    # The existing y/(weight*eta) is also a valid independent dual trial for
    # the selected descendant source C a. Its pair gap is two of the four
    # joint defect contributions, without another commutator.
    descendant_dual_weighted = (2 * dot(ca, y) / weight
                               - rho * norms["y"] / (weight * weight * eta)
                               - dot(dy, dy) / (weight * weight * eta * rho))
    descendant_pair_gap = weighted_descendant - descendant_dual_weighted
    assert descendant_pair_gap == (contribution["b_stationarity"]
                                    + contribution["descendant_source"]) / weight
    assert dot(da, x) == -dot(a, dx)
    assert dot(db, y) == -dot(b, dy)
    assert dot(ca, y) == dot(a, cy)
    assert initial_primal >= 0 and descendant_primal >= 0
    lower = max(F(0), dual)
    residual_spans = {"initial": span(r0), "descendant": span(r1),
                      **{name: span(vector) for name, vector in defect.items()}}
    input_span = max(span(v) for v in vectors.values())
    return {
        "observable": "full-space joint descendant variational minimum J_min",
        "eta": str(eta), "rho": str(rho), "weight": str(weight),
        "source": "physical j = g(YZ-ZY)", "vertex": "T_- = (T_L-T_R)/2",
        "g_exact": str(G), "source_norm_squared_exact": str(dot(SOURCE, SOURCE)),
        "joint_primal_exact": str(primal), "joint_dual_exact": str(dual),
        "joint_lower_exact": str(lower), "joint_upper_exact": str(primal),
        "joint_gap_exact": str(gap),
        "joint_lower": 0.0 if lower == 0 else _display(lower, -float("inf")),
        "joint_upper": _display(primal, float("inf")),
        "joint_gap_upper": _display(gap, float("inf")),
        "initial_primal_exact": str(initial_primal),
        "selected_descendant_primal_exact": str(descendant_primal),
        "eta_selected_descendant_primal_exact": str(weighted_descendant),
        "eta_selected_descendant_dual_exact": str(descendant_dual_weighted),
        "eta_selected_descendant_lower_exact": str(max(F(0), descendant_dual_weighted)),
        "eta_selected_descendant_upper_exact": str(weighted_descendant),
        "eta_selected_descendant_pair_gap_exact": str(descendant_pair_gap),
        "weighted_descendant_contribution_exact": str(weight * weighted_descendant),
        "selected_descendant_source_norm_squared_exact": str(dot(ca, ca)),
        "initial_residual_norm_squared_exact": str(norm_r0),
        "descendant_residual_norm_squared_exact": str(norm_r1),
        "trial_norm_squared_exact": {name: str(value) for name, value in norms.items()},
        "defect_norm_squared_exact": {name: str(value) for name, value in defect_norm.items()},
        "defect_contribution_exact": {name: str(value) for name, value in contribution.items()},
        "input_span": input_span, "full_residual_span": max(residual_spans.values()),
        "full_residual_span_bound": max(2, input_span + 1),
        "residual_spans": residual_spans,
        "trial_terms": {name: sum(bool(value) for value in vector.numerator.values())
                        for name, vector in vectors.items()},
        "gap_identity": True,
        "scope": "J_min enclosure and selected costs; no memory, diffusion, or canonical-descendant identification.",
    }


def verify_archive(path: Path | str) -> dict:
    """Read all saved trials, then recompute each selected exact certificate."""
    started = time.monotonic()
    path = Path(path)
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    trials = {name: decode_vector(encoded) for name, encoded in archive["trials"].items()}
    cases = {"joint": ("a", "b", "x", "y"),
             "sequential": ("a0", "b0", "x", "y")}
    result = []
    for name, expected in archive["certificate"].items():
        if name not in cases:
            raise ValueError(f"Unknown certificate case {name}")
        actual = certify(F(archive["eta"]), F(archive["rho"]), F(archive["weight"]),
                         *(trials[key] for key in cases[name]))
        assert actual == expected, f"Archive mismatch for {name}"
        result.append({"case": name, "joint_lower": actual["joint_lower"],
                       "joint_upper": actual["joint_upper"],
                       "full_residual_span": actual["full_residual_span"]})
    return {"archive": str(path), "exact": True, "decoded_trial_count": len(trials),
            "verified_case": result, "elapsed_seconds": time.monotonic() - started}


def check() -> dict:
    """Small physical, nonunit-frequency check of the newly implemented gap."""
    for word in (1, 2, 3):
        assert not vertex(RationalVector({word: 1})).numerator
    expected = RationalVector({10: 98, 15: -98}, 25)
    actual = vertex(SOURCE)
    assert combine((F(1), actual), (F(-1), expected)).numerator == {}
    a = RationalVector({13: -7, 7: 7}, 25)
    b = RationalVector({5: 1, 15: -1, 10: 1}, 37)
    x = RationalVector({14: 2, 11: -2}, 17)
    y = RationalVector({6: 3, 9: 3}, 19)
    row = certify(F(3, 10), F(1, 7), F(5, 4), a, b, x, y)
    assert row["full_residual_span"] == 3
    for vector in (a, b, x, y):
        encoded = encode_vector(vector)
        assert encode_vector(decode_vector(encoded)) == encoded
    return {"physical_source_and_vertex": True, "nonunit_frequency_gap": True,
            "full_residual_span": row["full_residual_span"], "serialization": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.verify and not args.check:
        parser.error("specify --check or --verify")
    result = {}
    if args.check:
        result["check"] = check()
    if args.verify:
        result["verification"] = verify_archive(args.verify)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
