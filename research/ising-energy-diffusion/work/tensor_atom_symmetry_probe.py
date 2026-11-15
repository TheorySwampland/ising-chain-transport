# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Certify reflection leakage on selected exact word orbits of a TT derivative.

This reuses the norm in an already verified current-atom archive. It performs
only exact word-coefficient probes, not another full tensor contraction.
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

from tensor_certificate import decode_vector
from tensor_operator import Gaussian, raw_delta


def reverse_word(word: int) -> int:
    """Canonical zero-momentum reflection of a nonempty anchored word."""
    if not isinstance(word, int) or word <= 0 or word % 4 == 0:
        raise ValueError("Probe words must be nonempty canonical anchored integers")
    result = 0
    while word:
        result = 4 * result + word % 4
        word //= 4
    return result


def normalize_orbits(data) -> list[tuple[int, int]]:
    if isinstance(data, dict):
        data = data["orbits"]
    result, used = [], set()
    for entry in data:
        if isinstance(entry, int):
            word, reflected = entry, reverse_word(entry)
        else:
            if len(entry) != 2:
                raise ValueError("Each orbit must be a word or a [word,reflection] pair")
            word, reflected = entry
            if reverse_word(word) != reflected:
                raise ValueError("Supplied reflection does not match the canonical word")
        orbit = tuple(sorted((word, reflected)))
        if orbit in used:
            raise ValueError("Probe orbits must be disjoint; duplicate reflection orbit")
        used.add(orbit)
        result.append(orbit)
    if not result:
        raise ValueError("Select at least one reflection orbit")
    return result


def _squared(value: Gaussian) -> F:
    return value.real**2 + value.imag**2


def _encoded(value: Gaussian) -> list[str]:
    return [str(value.real), str(value.imag)]


def _digest(base: dict) -> str:
    serialized = json.dumps(base, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(serialized.encode()).hexdigest()


def exact_probe_certificate(base: dict, orbits: list[tuple[int, int]]) -> dict:
    """Lower-bound removed even-reflection mass and rescale the odd part."""
    if base.get("format") != "ising-current-atom-tt-v1":
        raise ValueError("Input must be a previously verified current-atom TT archive")
    prior = base["certificate"]
    if not prior["exact"] or prior["source_word"] != [14, 11]:
        raise ValueError("The base certificate must use the physical source YZ-ZY")
    primitive = decode_vector(base["primitive"])
    derivative = raw_delta(primitive, F(0))
    norm = F(prior["derivative_norm_squared_exact"])
    primitive_norm = F(prior["primitive_norm_squared_exact"])
    source_overlap = (derivative.word_coefficient(14)
                      - derivative.word_coefficient(11))
    if _encoded(source_overlap) != prior["source_derivative_overlap_exact"]:
        raise ArithmeticError("Exact source coefficient does not match the base archive")
    residual = 2 - 2 * source_overlap.real + norm
    if residual != F(prior["residual_norm_squared_exact"]):
        raise ArithmeticError("Base residual identity is inconsistent")
    coefficient_cache = {}

    def coefficient(word):
        if word >= 4**derivative.span:
            raise ValueError("Probe word exceeds the full derivative support")
        if word not in coefficient_cache:
            coefficient_cache[word] = derivative.word_coefficient(word)
        return coefficient_cache[word]

    leakage, rows = F(0), []
    for word, reflected in normalize_orbits(orbits):
        value, reflected_value = coefficient(word), coefficient(reflected)
        removed = (_squared(value) if word == reflected
                   else _squared(value + reflected_value) / 2)
        leakage += removed
        rows.append({"word": word, "reflection": reflected,
                     "coefficient_exact": _encoded(value),
                     "reflection_coefficient_exact": _encoded(reflected_value),
                     "removed_norm_squared_exact": str(removed)})
    derivative_upper = norm - leakage
    if derivative_upper < 0:
        raise ArithmeticError("Selected leakage exceeds the archived derivative norm")
    s = source_overlap.real
    if derivative_upper:
        scalar = s / derivative_upper
        atom_upper = 1 - s*s / (2 * derivative_upper)
    else:
        if s:
            raise ArithmeticError("Zero derivative norm is incompatible with nonzero overlap")
        scalar, atom_upper = F(0), F(1)
    if atom_upper < 0 or residual - leakage < 0:
        raise ArithmeticError("Probe bound violates exact norm positivity")
    return {
        "base_archive_sha256": _digest(base),
        "source": "YZ-ZY", "source_norm_squared_exact": "2",
        "input_span": primitive.span,
        "full_residual_span_bound": derivative.span,
        "primitive_recipe": "scalar * (1-reflection) * original_primitive / 2",
        "reflection": "Canonical zero-momentum word reversal after trailing-I removal",
        "scalar_exact": str(scalar),
        "base_derivative_norm_squared_exact": str(norm),
        "source_derivative_overlap_exact": _encoded(source_overlap),
        "removed_reflection_even_norm_squared_lower_exact": str(leakage),
        "projected_derivative_norm_squared_upper_exact": str(derivative_upper),
        "unscaled_residual_norm_squared_upper_exact": str(residual - leakage),
        "primitive_norm_squared_upper_exact": str(scalar**2 * primitive_norm),
        "residual_norm_squared_upper_exact": str(2 * atom_upper),
        "normalized_atom_upper_exact": str(atom_upper),
        "normalized_atom_upper": nextafter(float(atom_upper), float("inf")),
        "probe_orbit_count": len(rows), "exact_word_coefficient_count": len(coefficient_cache),
        "probe": rows,
        "base_norm_dependency": "Reuses the previously verified exact base norm; no new full contraction.",
        "exact": True,
    }


def verify_archive(path: Path) -> dict:
    started = time.monotonic()
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    if archive.get("format") != "ising-current-atom-reflection-probe-v1":
        raise ValueError("Not a reflection-probe archive")
    result = exact_probe_certificate(archive["base_archive"], archive["orbits"])
    if result != archive["certificate"]:
        raise ArithmeticError("Exact reflection-probe certificate does not reproduce")
    return {"archive": str(path), "exact_probe_readback": True,
            "base_norm_reused": True, "elapsed_seconds": time.monotonic() - started}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--from-archive", type=Path)
    mode.add_argument("--verify", type=Path)
    parser.add_argument("--orbits", type=Path,
                        help="JSON list, or {orbits:list}, of words or [word,reflection] pairs")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--trial-output", type=Path)
    args = parser.parse_args()
    if args.verify:
        print(json.dumps(verify_archive(args.verify), indent=2))
        return
    if args.orbits is None or args.output is None:
        parser.error("--from-archive requires --orbits and --output")
    trial_path = args.trial_output or args.output.with_suffix(".trial.json.gz")
    if args.output.exists() or trial_path.exists():
        parser.error("Refusing to replace a retained report or exact archive")
    with gzip.open(args.from_archive, "rt") as stream:
        base = json.load(stream)
    orbits = normalize_orbits(json.loads(args.orbits.read_text()))
    started = time.monotonic()
    certificate = exact_probe_certificate(base, orbits)
    certificate_seconds = time.monotonic() - started
    archive = {"format": "ising-current-atom-reflection-probe-v1",
               "source_archive": str(args.from_archive), "source_orbits": str(args.orbits),
               "base_archive": base, "orbits": orbits, "certificate": certificate}
    with gzip.open(trial_path, "xt") as stream:
        json.dump(archive, stream, separators=(",", ":"))
        stream.write("\n")
    verification = verify_archive(trial_path)
    report = {"source_archive": str(args.from_archive), "source_orbits": str(args.orbits),
              "certificate": certificate, "certificate_seconds": certificate_seconds,
              "saved_trial_verification": verification,
              "scope": "Finite reflection leakage strengthens a current-atom upper bound; no zero-atom or diffusion theorem."}
    with args.output.open("x") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(json.dumps({"output": str(args.output),
                      "normalized_atom_upper": certificate["normalized_atom_upper"],
                      "probe_orbit_count": certificate["probe_orbit_count"],
                      "archive_probe_verified": True}, indent=2))


if __name__ == "__main__":
    main()
