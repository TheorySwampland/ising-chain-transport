# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact real TT support-sector helpers for reflection leakage certificates.

All trimming uses exact zeros and every contraction uses Python integers and
rational scalars. Selected full sectors certify a lower bound on removed
reflection-even derivative mass; the base norm is reused from its verified
archive rather than contracted again.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gzip
import hashlib
import json
from math import nextafter
from pathlib import Path
import time

import numpy as np

from tensor_certificate import decode_vector
from tensor_operator import Core, TT, raw_delta


def require_real(vector: TT) -> None:
    if any(np.any(core.imag) for core in vector.cores):
        raise ValueError("This helper accepts exactly real TT cores only")


def trim(vector: TT) -> TT | None:
    """Remove only states lacking a nonzero boundary-to-boundary path."""
    require_real(vector)
    edges = [np.any(core.real != 0, axis=1) for core in vector.cores]
    forward = [np.ones(1, dtype=bool)]
    for edge in edges:
        forward.append(np.any(edge[forward[-1]], axis=0))
    backward = [None] * (vector.span + 1)
    backward[-1] = np.ones(1, dtype=bool)
    for site in range(vector.span - 1, -1, -1):
        backward[site] = np.any(edges[site][:, backward[site + 1]], axis=1)
    keep = [a & b for a, b in zip(forward, backward)]
    if any(not np.any(mask) for mask in keep):
        return None
    return TT(tuple(Core.real_core(
        core.real[keep[site]][:, :, keep[site + 1]], core.denominator)
        for site, core in enumerate(vector.cores)))


def exact_span(vector: TT, span: int) -> TT | None:
    """Project to words with last nonidentity at site span-1, then trim."""
    require_real(vector)
    if not 1 <= span <= vector.span:
        raise ValueError("Requested exact span must fit the original tensor")
    tail, denominator = np.ones(1, dtype=object), 1
    for core in reversed(vector.cores[span:]):
        tail = core.real[:, 0, :] @ tail
        denominator *= core.denominator
    core = vector.cores[span - 1]
    last = np.stack([core.real[:, symbol, :] @ tail for symbol in range(4)], axis=1)
    last[:, 0] = 0
    selected = Core.real_core(last[:, :, None], core.denominator * denominator)
    return trim(TT(vector.cores[:span - 1] + (selected,)))


def reverse(vector: TT) -> TT:
    """Reflect one exact-span sector; its endpoints are both nonidentity."""
    require_real(vector)
    return TT(tuple(Core.real_core(core.real.transpose(2, 1, 0), core.denominator)
                    for core in reversed(vector.cores)))


def real_inner(left: TT, right: TT) -> F:
    """Real-only exact contraction, retaining rational core denominators."""
    require_real(left)
    require_real(right)
    if left.span != right.span:
        raise ValueError("Sector contractions require equal support span")
    value, denominator = np.ones((1, 1), dtype=object), 1
    for a, b in zip(left.cores, right.cores):
        result = np.zeros((a.real.shape[2], b.real.shape[2]), dtype=object)
        for symbol in range(4):
            result += a.real[:, symbol, :].T @ (value @ b.real[:, symbol, :])
        value = result
        denominator *= a.denominator * b.denominator
    return F(int(value[0, 0]), denominator)


def load_derivative(path: Path):
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    if archive.get("format") != "ising-current-atom-tt-v1":
        raise ValueError("Expected the previously verified exact current-atom archive")
    primitive = decode_vector(archive["primitive"])
    derivative = raw_delta(primitive, F(0))
    for coefficient, vector in derivative.terms:
        if coefficient.imag:
            raise ValueError("The derivative has nonreal branch coefficients")
        require_real(vector)
    return archive, derivative


def profile(path: Path, span: int, branch: int) -> dict:
    started = time.monotonic()
    _, derivative = load_derivative(path)
    coefficient, vector = derivative.terms[branch]
    selected = exact_span(vector, span)
    if selected is None:
        raise ValueError("Selected exact-span branch vanishes")
    reflected = reverse(selected)
    preparation_seconds = time.monotonic() - started
    started = time.monotonic()
    norm = real_inner(selected, selected)
    norm_seconds = time.monotonic() - started
    started = time.monotonic()
    reflected_inner = real_inner(selected, reflected)
    reflection_seconds = time.monotonic() - started
    return {
        "source_archive": str(path), "span": span, "branch": branch,
        "branch_coefficient_exact": str(coefficient.real),
        "trimmed_rank": list(selected.ranks),
        "maximum_trimmed_rank": max(selected.ranks, default=1),
        "preparation_seconds": preparation_seconds,
        "norm_seconds": norm_seconds, "reflection_seconds": reflection_seconds,
        "branch_norm_squared_exact": str(norm),
        "branch_reflection_inner_exact": str(reflected_inner),
        "exact": True, "profile_only": True,
    }


def _digest(base: dict) -> str:
    serialized = json.dumps(base, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(serialized.encode()).hexdigest()


def exact_sector_certificate(base: dict, spans, *, progress=None,
                             profile_cache=None) -> dict:
    """Certify only selected support sectors, retaining the full base norm."""
    if base.get("format") != "ising-current-atom-tt-v1":
        raise ValueError("Expected a previously verified exact current-atom archive")
    primitive = decode_vector(base["primitive"])
    derivative = raw_delta(primitive, F(0))
    spans = sorted(spans)
    if (not spans or len(set(spans)) != len(spans)
            or not all(isinstance(s, int) and 1 <= s <= derivative.span for s in spans)):
        raise ValueError("Select distinct derivative support spans")
    for coefficient, vector in derivative.terms:
        if coefficient.imag:
            raise ValueError("All derivative branch coefficients must be real")
        require_real(vector)
    prior = base["certificate"]
    if not prior["exact"] or prior["source_word"] != [14, 11]:
        raise ValueError("The base must certify the physical current YZ-ZY")
    overlap = derivative.word_coefficient(14) - derivative.word_coefficient(11)
    if [str(overlap.real), str(overlap.imag)] != prior["source_derivative_overlap_exact"]:
        raise ArithmeticError("Source overlap does not match the existing certificate")
    base_norm = F(prior["derivative_norm_squared_exact"])
    residual = F(prior["residual_norm_squared_exact"])
    if 2 - 2 * overlap.real + base_norm != residual:
        raise ArithmeticError("Inconsistent existing residual identity")
    sector_rows, leakage = [], F(0)
    for span in spans:
        started = time.monotonic()
        pieces = [exact_span(v, span) for _, v in derivative.terms]
        reflected = [reverse(v) if v is not None else None for v in pieces]
        norm, reflection, pairs = F(0), F(0), []
        for i, left in enumerate(pieces):
            if left is None:
                continue
            for j in range(i, len(pieces)):
                right = pieces[j]
                if right is None:
                    continue
                cache_matches = (profile_cache is not None
                                 and profile_cache.get("exact") is True
                                 and profile_cache["span"] == span
                                 and profile_cache["branch"] == i == j
                                 and profile_cache["trimmed_rank"] == list(left.ranks)
                                 and F(profile_cache["branch_coefficient_exact"])
                                 == derivative.terms[i][0].real)
                if cache_matches:
                    pair_norm = F(profile_cache["branch_norm_squared_exact"])
                    pair_reflection = F(profile_cache["branch_reflection_inner_exact"])
                else:
                    pair_norm = real_inner(left, right)
                    pair_reflection = real_inner(left, reflected[j])
                weight = ((1 if i == j else 2) * derivative.terms[i][0].real
                          * derivative.terms[j][0].real)
                norm += weight * pair_norm
                reflection += weight * pair_reflection
                pairs.append({"branch": [i, j], "weight_exact": str(weight),
                              "inner_exact": str(pair_norm),
                              "reflection_inner_exact": str(pair_reflection)})
        removed = (norm + reflection) / 2
        if norm < 0 or removed < 0 or removed > norm:
            raise ArithmeticError("Sector norm or reflection projection positivity failed")
        leakage += removed
        sector_rows.append({"span": span, "norm_squared_exact": str(norm),
                            "reflection_inner_exact": str(reflection),
                            "removed_reflection_even_norm_squared_exact": str(removed),
                            "trimmed_rank": [list(v.ranks) if v is not None else None
                                             for v in pieces], "pair": pairs})
        if progress:
            progress({"span": span, "removed_norm_squared": float(removed),
                      "cumulative_removed_norm_squared": float(leakage),
                      "elapsed_seconds": time.monotonic() - started})
    derivative_upper = base_norm - leakage
    if derivative_upper <= 0:
        raise ArithmeticError("This selected-trial rescaling requires positive derivative bound")
    scalar = overlap.real / derivative_upper
    bound = 1 - overlap.real**2 / (2 * derivative_upper)
    if bound < 0 or residual - leakage < 0:
        raise ArithmeticError("Residual bound violates exact positivity")
    ranks = [max(v.ranks, default=1) for _, v in primitive.terms]
    return {
        "base_archive_sha256": _digest(base),
        "source": "YZ-ZY", "source_norm_squared_exact": "2",
        "input_span": primitive.span, "full_residual_span_bound": derivative.span,
        "selected_sector": spans,
        "primitive_recipe": "alpha * (I+Y) * (I-R) * original_primitive / 4",
        "Y": "Sign (-1) to the number of Pauli-Y factors",
        "R": "Canonical zero-momentum word reversal after trailing-I removal",
        "alpha_exact": str(scalar),
        "lazy_tt_summand_upper_bound": 2 * len(primitive.terms) * (primitive.span + 1),
        "per_summand_bond_upper_bound": max(ranks),
        "representation_scope": "Bound on each lazy TT summand; no bound on a combined TT rank is asserted.",
        "base_derivative_norm_squared_exact": str(base_norm),
        "source_derivative_overlap_exact": [str(overlap.real), str(overlap.imag)],
        "removed_reflection_even_norm_squared_lower_exact": str(leakage),
        "projected_derivative_norm_squared_upper_exact": str(derivative_upper),
        "unscaled_residual_norm_squared_upper_exact": str(residual - leakage),
        "primitive_norm_squared_upper_exact": str(
            scalar**2 * F(prior["primitive_norm_squared_exact"])),
        "residual_norm_squared_upper_exact": str(2 * bound),
        "normalized_atom_upper_exact": str(bound),
        "normalized_atom_upper": nextafter(float(bound), float("inf")),
        "sector": sector_rows,
        "base_norm_dependency": "Uses the previously verified base exact norm; it is not contracted again.",
        "projection_inequality": "The commuting odd-Y and odd-reflection derivative projection removes at least the selected reflection-even mass.",
        "exact": True,
    }


def verify_archive(path: Path, *, progress=None) -> dict:
    started = time.monotonic()
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    if archive.get("format") != "ising-current-atom-symmetry-sector-v1":
        raise ValueError("Not a current-atom symmetry-sector archive")
    certificate = exact_sector_certificate(
        archive["base_archive"], archive["selected_sector"], progress=progress)
    if certificate != archive["certificate"]:
        raise ArithmeticError("Selected-sector exact archive does not reproduce")
    return {"archive": str(path), "exact_sector_readback": True,
            "base_norm_reused": True, "elapsed_seconds": time.monotonic() - started}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--from-archive", type=Path)
    mode.add_argument("--verify", type=Path)
    parser.add_argument("--profile-span", type=int, default=10)
    parser.add_argument("--profile-branch", type=int, default=0)
    parser.add_argument("--sectors", type=int, nargs="+")
    parser.add_argument("--profile-cache", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--trial-output", type=Path)
    args = parser.parse_args()
    if args.verify:
        result = verify_archive(args.verify, progress=lambda row: print(
            json.dumps({"stage": "readback", **row}), flush=True))
        print(json.dumps(result, indent=2))
        return
    if args.output is None:
        parser.error("--from-archive requires --output")
    if args.output.exists():
        parser.error("Refusing to replace a retained exact profile")
    if args.sectors:
        trial_path = args.trial_output or args.output.with_suffix(".trial.json.gz")
        if trial_path.exists():
            parser.error("Refusing to replace a retained exact trial")
        with gzip.open(args.from_archive, "rt") as stream:
            base = json.load(stream)
        cached = (json.loads(args.profile_cache.read_text())
                  if args.profile_cache else None)
        if cached and Path(cached["source_archive"]).resolve() != args.from_archive.resolve():
            parser.error("The profile cache uses a different base archive")
        started = time.monotonic()
        certificate = exact_sector_certificate(
            base, args.sectors, profile_cache=cached,
            progress=lambda row: print(json.dumps({"stage": "certificate", **row}), flush=True))
        certificate_seconds = time.monotonic() - started
        archive = {"format": "ising-current-atom-symmetry-sector-v1",
                   "source_archive": str(args.from_archive),
                   "base_archive": base, "selected_sector": sorted(args.sectors),
                   "certificate": certificate}
        with gzip.open(trial_path, "xt") as stream:
            json.dump(archive, stream, separators=(",", ":"))
            stream.write("\n")
        verification = verify_archive(trial_path, progress=lambda row: print(
            json.dumps({"stage": "readback", **row}), flush=True))
        result = {"source_archive": str(args.from_archive),
                  "profile_cache": str(args.profile_cache) if args.profile_cache else None,
                  "certificate": certificate, "certificate_seconds": certificate_seconds,
                  "saved_trial_verification": verification,
                  "scope": "Certified bound on invariant current weight, not a zero-atom or diffusion theorem."}
        with args.output.open("x") as stream:
            json.dump(result, stream, indent=2)
            stream.write("\n")
        print(json.dumps({"output": str(args.output),
                          "normalized_atom_upper": certificate["normalized_atom_upper"],
                          "archive_sector_verified": True}, indent=2))
        return
    result = profile(args.from_archive, args.profile_span, args.profile_branch)
    with args.output.open("x") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    print(json.dumps({key: result[key] for key in (
        "span", "branch", "trimmed_rank", "norm_seconds", "reflection_seconds", "exact")}, indent=2))


if __name__ == "__main__":
    main()
