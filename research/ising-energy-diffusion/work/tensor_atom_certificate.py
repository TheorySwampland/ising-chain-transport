# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact one-source current-atom certificates for complex TT primitives.

For a = Qv and j = YZ - ZY, certify w0 <= ||j - delta(a)||^2 / 2.
The full zero-momentum commutator retains exterior support R+1. Numerical
regularization chooses v; its penalty is never added to the atom bound.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gzip
import json
from math import nextafter
from pathlib import Path
import time

import numpy as np

from tensor_certificate import (
    Contraction, decode_vector, encode_vector, quantize_cores,
)
from tensor_operator import Gaussian, TT, TTSum, combine, project_q, raw_delta


def _upward(value: F):
    try:
        return nextafter(float(value), float("inf"))
    except OverflowError:
        return None


def exact_certificate(primitive: TT | TTSum) -> dict:
    """Certify the selected primitive without enumerating the Pauli basis."""
    primitive = project_q(primitive)
    derivative = raw_delta(primitive, F(0))
    contraction = Contraction()
    norm = contraction.norm_squared(primitive)
    derivative_norm = contraction.norm_squared(derivative)
    # Little-endian IXYZ encoding: YZ = 2+4*3 = 14, ZY = 3+4*2 = 11.
    overlap = derivative.word_coefficient(14) - derivative.word_coefficient(11)
    residual = 2 - 2 * overlap.real + derivative_norm
    if residual < 0:
        raise ArithmeticError("The exact residual norm cannot be negative")
    bound = residual / 2
    result = {
        "source": "YZ-ZY", "source_word": [14, 11],
        "source_coefficient": [1, -1], "source_norm_squared_exact": "2",
        "momentum_parameter_exact": "0",
        "primitive_norm_squared_exact": str(norm),
        "derivative_norm_squared_exact": str(derivative_norm),
        "source_derivative_overlap_exact": [str(overlap.real), str(overlap.imag)],
        "residual_norm_squared_exact": str(residual),
        "normalized_atom_upper_exact": str(bound),
        "normalized_atom_upper": _upward(bound),
        "input_span": primitive.span,
        "full_residual_span_bound": derivative.span,
        "tt_pair_contractions": contraction.pair_contractions,
        "exact": True,
    }
    # A diagnostic candidate can be reconstructed from the archived primitive.
    # It does not replace the certificate of the selected trial above.
    if derivative_norm:
        scalar = overlap.real / derivative_norm
        rescaled_bound = 1 - overlap.real**2 / (2 * derivative_norm)
        result["real_rescaling"] = {
            "scalar_exact": str(scalar),
            "primitive_norm_squared_exact": str(scalar**2 * norm),
            "normalized_atom_upper_exact": str(rescaled_bound),
            "normalized_atom_upper": _upward(rescaled_bound),
        }
    return result


def verify_archive(path: Path) -> dict:
    """Read exact cores back and recompute every certificate scalar."""
    started = time.monotonic()
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    if archive.get("format") != "ising-current-atom-tt-v1":
        raise ValueError("Not a current-atom tensor archive")
    result = exact_certificate(decode_vector(archive["primitive"]))
    if result != archive["certificate"]:
        raise ArithmeticError("Saved current-atom certificate does not reproduce")
    return {"archive": str(path), "exact": True,
            "elapsed_seconds": time.monotonic() - started}


def _save_archive(path: Path, primitive: TT | TTSum,
                  certificate: dict, **metadata) -> dict:
    archive = {"format": "ising-current-atom-tt-v1", **metadata,
               "primitive": encode_vector(primitive), "certificate": certificate}
    # Exclusive creation preserves every previously retained exact trial.
    with gzip.open(path, "xt") as stream:
        json.dump(archive, stream, separators=(",", ":"))
        stream.write("\n")
    return verify_archive(path)


def certify_numpy_archive(path: Path, metadata_path: Path, bits: int,
                          trial_path: Path) -> dict:
    """Read primitive_i cores and optimizer metadata; retain an exact trial."""
    metadata = json.loads(metadata_path.read_text())
    span = int(metadata["span"])
    if span < 2:
        raise ValueError("The physical current primitive needs span >= 2")
    regularization = F(metadata["lambda"])
    if regularization < 0:
        raise ValueError("Numerical regularization lambda must be nonnegative")
    started = time.monotonic()
    with np.load(path, allow_pickle=False) as archive:
        cores = [archive[f"primitive_{site}"] for site in range(span)]
    primitive = quantize_cores(cores, bits)
    quantize_seconds = time.monotonic() - started
    started = time.monotonic()
    certificate = exact_certificate(primitive)
    certificate_seconds = time.monotonic() - started
    verification = _save_archive(
        trial_path, primitive, certificate,
        source_numpy_archive=str(path), source_metadata=str(metadata_path),
        core_dyadic_bits=bits, selection_lambda=str(regularization))
    comparisons = {}
    for numerical_key, exact_key in (
        ("final_residual_norm_squared", "residual_norm_squared_exact"),
        ("final_projected_norm_squared", "primitive_norm_squared_exact"),
        ("normalized_atom_upper_numeric", "normalized_atom_upper_exact"),
    ):
        if numerical_key in metadata:
            numerical = float(metadata[numerical_key])
            dyadic = float(F(certificate[exact_key]))
            comparisons[numerical_key] = {
                "numerical": numerical, "selected_dyadic": dyadic,
                "absolute_difference": abs(numerical - dyadic),
            }
    return {
        "source_numpy_archive": str(path), "source_metadata": str(metadata_path),
        "selection_lambda": str(regularization),
        "regularization_role": "Trial selection only; absent from the atom bound.",
        "core_dyadic_bits": bits, "primitive_bond": max(primitive.ranks, default=1),
        "stored_integer_core_entries": primitive.stored_entries,
        "quantize_seconds": quantize_seconds,
        "certificate_seconds": certificate_seconds,
        "floating_comparison": comparisons,
        "certificate": certificate, "saved_trial_verification": verification,
        "scope": "Upper bound on normalized invariant current weight w0; no diffusion claim.",
    }


def reference_check(trial_path: Path) -> dict:
    """Integrate with the analytic physical support-two local corrector."""
    # a = -h/(2(g^2+h^2)) (XZ-ZX), at g=7/5 and h=1809/2000.
    scalar = F(-1809000, 11112481)
    primitive = combine((scalar, TT.word(13, 2)), (-scalar, TT.word(7, 2)))
    certificate = exact_certificate(primitive)
    expected = F(7840000, 11112481)
    if F(certificate["normalized_atom_upper_exact"]) != expected:
        raise ArithmeticError("Physical support-two corrector minimum disagrees")
    if F(certificate["primitive_norm_squared_exact"]) != 2 * scalar**2:
        raise ArithmeticError("Physical support-two corrector norm disagrees")
    verification = _save_archive(
        trial_path, primitive, certificate,
        reference="Exact optimum in the support-two reflection-odd even-Y sector")
    return {"analytic_normalized_atom_upper_exact": str(expected),
            "certificate": certificate, "saved_trial_verification": verification}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--from-npz", type=Path)
    mode.add_argument("--verify", type=Path)
    mode.add_argument("--check-reference", action="store_true")
    parser.add_argument("--metadata", type=Path,
                        help="JSON with span,lambda and optional final numerical norms")
    parser.add_argument("--bits", type=int, default=28)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--trial-output", type=Path)
    args = parser.parse_args()
    if args.from_npz:
        args.output = args.output or args.from_npz.with_name(
            args.from_npz.stem + "-certificate.json")
    if args.check_reference and args.output is None and args.trial_output is None:
        parser.error("--check-reference requires --output or --trial-output for readback")
    if args.output and args.output.exists():
        parser.error(f"Refusing to replace retained report: {args.output}")
    if not args.verify:
        trial_path = args.trial_output or args.output.with_suffix(".trial.json.gz")
        if trial_path.exists():
            parser.error(f"Refusing to replace retained trial: {trial_path}")
    if args.verify:
        report = {"verification": verify_archive(args.verify)}
    elif args.check_reference:
        report = {"physical_reference": reference_check(trial_path)}
    else:
        report = {"physical_trial": certify_numpy_archive(
            args.from_npz, args.metadata or args.from_npz.with_suffix(".json"),
            args.bits, trial_path)}
    if args.output:
        with args.output.open("x") as stream:
            json.dump(report, stream, indent=2)
            stream.write("\n")
        selected = report.get("physical_trial", report.get("physical_reference"))
        display = {"output": str(args.output)}
        if selected:
            display.update({"span": selected["certificate"]["input_span"],
                            "normalized_atom_upper": selected["certificate"]["normalized_atom_upper"],
                            "archive_verified": selected["saved_trial_verification"]["exact"]})
        else:
            display.update(report)
        print(json.dumps(display, indent=2))
    else:
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
