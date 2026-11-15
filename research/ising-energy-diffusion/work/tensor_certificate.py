# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Exact rational certificates for complex tensor-train local trials.

The production contraction/certificate path never enumerates Pauli words and
never truncates a tensor bond. A small sparse comparison is available with
``--check``; ``--demo-span`` certifies an unoptimized bounded-bond pair.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from fractions import Fraction as F
import gzip
import json
from math import nextafter
from pathlib import Path
import time

import numpy as np

from tensor_operator import (
    Core, Gaussian, TT, TTSum, combine, project_q, projected_delta,
)


CHI = F(2000**2 + 2800**2 + 1809**2, 2000**2)
PREF = 4 * F(7, 5)**2 / CHI


def as_sum(vector: TT | TTSum) -> TTSum:
    return combine((F(1), vector))


def _integer_inner(left: TT, right: TT) -> Gaussian:
    """Contract <left,right> using only Python integer matrix products.

    Each intermediate matrix has the two current bond indices. Scalar core
    denominators accumulate separately; Fraction reduction happens only at the
    final scalar. Padding by identities is an isometry of the anchored basis.
    """
    span = max(len(left.cores), len(right.cores))
    left, right = left.pad(span), right.pad(span)
    real = np.ones((1, 1), dtype=object)
    imag = np.zeros((1, 1), dtype=object)
    denominator = 1
    for acore, bcore in zip(left.cores, right.cores):
        shape = (acore.real.shape[2], bcore.real.shape[2])
        out_real = np.zeros(shape, dtype=object)
        out_imag = np.zeros(shape, dtype=object)
        for symbol in range(4):
            ar, ai = acore.real[:, symbol, :], acore.imag[:, symbol, :]
            br, bi = bcore.real[:, symbol, :], bcore.imag[:, symbol, :]
            product_real = real @ br - imag @ bi
            product_imag = real @ bi + imag @ br
            out_real += ar.T @ product_real + ai.T @ product_imag
            out_imag += ar.T @ product_imag - ai.T @ product_real
        real, imag = out_real, out_imag
        denominator *= acore.denominator * bcore.denominator
    return Gaussian(F(int(real[0, 0]), denominator),
                    F(int(imag[0, 0]), denominator))


@dataclass
class Contraction:
    """Per-certificate pair cache; do not mutate TT cores during its lifetime."""

    cache: dict = field(default_factory=dict)
    pair_contractions: int = 0

    def tt_inner(self, left: TT, right: TT) -> Gaussian:
        key, reverse = (id(left), id(right)), (id(right), id(left))
        if key in self.cache:
            return self.cache[key][2]
        if reverse in self.cache:
            return self.cache[reverse][2].conjugate()
        value = _integer_inner(left, right)
        # Retain references to prevent id reuse, including temporary padded TTs.
        self.cache[key] = (left, right, value)
        self.pair_contractions += 1
        return value

    def inner(self, left: TT | TTSum, right: TT | TTSum) -> Gaussian:
        result = Gaussian()
        for ca, a in as_sum(left).terms:
            for cb, b in as_sum(right).terms:
                result += ca.conjugate() * cb * self.tt_inner(a, b)
        return result

    def norm_squared(self, vector: TT | TTSum) -> F:
        value = self.inner(vector, vector)
        assert value.imag == 0 and value.real >= 0
        return value.real


def inner(left: TT | TTSum, right: TT | TTSum) -> Gaussian:
    return Contraction().inner(left, right)


def norm_squared(vector: TT | TTSum) -> F:
    return Contraction().norm_squared(vector)


def quantize_cores(cores, bits: int = 24) -> TT:
    """Choose a dyadic TT by rounding each complex core, with no bond change.

    This chooses the represented trial rather than certifying closeness to the
    unrounded tensor. Subsequent projection and all certificate operations are
    exact. The input must already use canonical anchored words (first I slice
    zero); no implicit reanchoring of a noncanonical tensor is performed.
    """
    if bits < 0:
        raise ValueError("bits must be nonnegative")
    denominator = 2**bits
    result = []
    for core in cores:
        core = np.asarray(core)
        if not np.all(np.isfinite(core)):
            raise ValueError("cores must contain finite entries")
        real = np.empty(core.shape, dtype=object)
        imag = np.empty(core.shape, dtype=object)
        for index in np.ndindex(core.shape):
            real[index] = round(float(core[index].real) * denominator)
            imag[index] = round(float(core[index].imag) * denominator)
        result.append(Core(real, imag, denominator))
    if not result or np.any(result[0].real[:, 0, :]) or np.any(result[0].imag[:, 0, :]):
        raise ValueError("first core's identity slice must vanish")
    return TT(tuple(result))


def encode_vector(vector: TT | TTSum) -> dict:
    """Save the exact selected cores, independently of a floating point solver."""
    return {"terms": [{"coefficient": [str(c.real), str(c.imag)],
                        "cores": [{"denominator": str(core.denominator),
                                   "real": core.real.tolist(),
                                   "imag": core.imag.tolist()} for core in v.cores]}
                       for c, v in as_sum(vector).terms]}


def decode_vector(encoded: dict) -> TTSum:
    terms = []
    for term in encoded["terms"]:
        scalar = Gaussian(*(F(part) for part in term["coefficient"]))
        cores = tuple(Core(np.asarray(core["real"], dtype=object),
                           np.asarray(core["imag"], dtype=object),
                           int(core["denominator"])) for core in term["cores"])
        terms.append((scalar, TT(cores)))
    return TTSum(tuple(terms))


def _energy_overlap(vector: TT | TTSum) -> Gaussian:
    return (vector.word_coefficient(15)
            + Gaussian(F(7, 5)) * vector.word_coefficient(1)
            + Gaussian(F(1809, 2000)) * vector.word_coefficient(3))


def exact_certificate(t: F, z: F, primal: TT | TTSum,
                      dual: TT | TTSum) -> dict:
    """Project arbitrary anchored TT trials and certify the full first defects.

    δ_k maps support R into support R+1; nothing is restricted back to R.
    Cross contractions of a,b,δa,δb give both defect norms. Their exact equality
    with P-D also checks skew-adjointness on these particular trial vectors.
    """
    t, z = F(t), F(z)
    if not t or z <= 0:
        raise ValueError("require nonzero rational t and positive rational z")
    eta = 4 * t*t * z / (1 + t*t)
    primal, dual = project_q(primal), project_q(dual)
    da, db = projected_delta(primal, t), projected_delta(dual, t)
    contraction = Contraction()
    aa, bb = contraction.norm_squared(primal), contraction.norm_squared(dual)
    dada, dbdb = contraction.norm_squared(da), contraction.norm_squared(db)
    dab, adb = contraction.inner(da, dual), contraction.inner(primal, db)
    assert dab + adb == Gaussian()
    ua, ub = primal.word_coefficient(11), dual.word_coefficient(11)
    uda = da.word_coefficient(11)
    residual = 1 - 2 * uda.real + dada
    first = residual + eta*eta*bb - 2*eta*ub.real + 2*eta*dab.real
    second = dbdb + eta*eta*aa + 2*eta*adb.real
    primal_value = eta*aa + residual / eta
    dual_value = 2*ub.real - eta*bb - dbdb / eta
    assert first >= 0 and second >= 0
    assert primal_value - dual_value == (first + second) / eta
    for vector in (primal, dual, da, db):
        assert _energy_overlap(vector) == Gaussian()
    lower, upper = PREF * max(F(0), dual_value), PREF * primal_value
    def outward(value, direction):
        try:
            approximate = float(value)
        except OverflowError:
            # Exact rational output remains authoritative if binary64 overflows.
            return None
        return nextafter(approximate, direction)
    return {
        "t": str(t), "z": str(z), "eta": str(eta),
        "sin_k": str(2*t / (1+t*t)), "cos_k": str((1-t*t) / (1+t*t)),
        "memory_lower_exact": str(lower), "memory_upper_exact": str(upper),
        "memory_lower": outward(lower, -float("inf")),
        "memory_upper": outward(upper, float("inf")),
        "memory_unclipped_gap_exact": str(PREF * (first + second) / eta),
        "primal_exact": str(primal_value), "dual_exact": str(dual_value),
        "primal_norm_squared_exact": str(aa), "dual_norm_squared_exact": str(bb),
        "residual_norm_squared_exact": str(residual),
        "dual_derivative_norm_squared_exact": str(dbdb),
        "first_defect_norm_squared_exact": str(first),
        "second_defect_norm_squared_exact": str(second),
        "gap_first_exact": str(first / eta), "gap_second_exact": str(second / eta),
        "phase_center_exact": str(-ua.imag),
        "phase_error_squared_upper_exact": str(primal_value * (first+second) / eta),
        "input_span": max(primal.span, dual.span),
        "full_residual_span_bound": max(da.span, db.span),
        "tt_pair_contractions": contraction.pair_contractions,
        "exact": True,
    }


def random_trial(span: int, bond: int, seed: int, bits: int = 12) -> TT:
    """A deterministic complex bounded-bond probe, with no optimization claim."""
    if span < 2 or bond < 1:
        raise ValueError("require span >= 2 and bond >= 1")
    random = np.random.default_rng(seed)
    cores = []
    ranks = [1] + [bond] * (span - 1) + [1]
    for site in range(span):
        shape = (ranks[site], 4, ranks[site+1])
        core = (random.normal(size=shape) + 1j*random.normal(size=shape))
        core /= np.sqrt(8 * ranks[site+1])
        if site == 0:
            core[:, 0, :] = 0
        cores.append(core)
    return quantize_cores(cores, bits)


def check_against_sparse() -> dict:
    """Only this test path enumerates the complete small anchored basis."""
    from curvature_resolvent import RationalVector, word_at
    from joint_memory_certificate import (
        ComplexRationalVector, exact_certificate as sparse_certificate,
    )
    from math import lcm

    def sparse(vector):
        coeffs = {word_at(i): vector.word_coefficient(word_at(i))
                  for i in range(3 * 4**(vector.span - 1))}
        def component(part):
            denominator = lcm(*(getattr(v, part).denominator for v in coeffs.values()))
            return RationalVector({word: int(getattr(value, part) * denominator)
                                   for word, value in coeffs.items()
                                   if getattr(value, part)}, denominator).clean()
        return ComplexRationalVector(component("real"), component("imag"))

    rows = []
    for span, bond, t, z in ((3, 2, F(1, 3), F(2)),
                             (4, 3, F(-2, 5), F(3, 7))):
        a = project_q(random_trial(span, bond, 100 + span, bits=5))
        b = project_q(random_trial(span, bond, 200 + span, bits=5))
        actual = exact_certificate(t, z, a, b)
        sa, sb = sparse(a), sparse(b)
        expected = sparse_certificate(t, z, sa, sb)
        shared = sorted(key for key in expected if key in actual and key.endswith("_exact"))
        for key in shared:
            assert actual[key] == expected[key], (span, key)
        contraction = Contraction()
        exact_ab = contraction.inner(a, b)
        from curvature_resolvent import dot
        assert exact_ab == Gaussian(dot(sa.real, sb.real) + dot(sa.imag, sb.imag),
                                    dot(sa.real, sb.imag) - dot(sa.imag, sb.real))
        rows.append({"span": span, "bond": bond, "t": str(t), "z": str(z),
                     "matched_exact_scalar_count": len(shared),
                     "complex_inner_product": "passed",
                     "full_residual_span": expected["full_residual_span"]})
    return {"sparse_comparison": rows, "exact": True}


def verify_archive(path: Path) -> dict:
    started = time.monotonic()
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    result = exact_certificate(F(archive["t"]), F(archive["z"]),
                               decode_vector(archive["primal"]),
                               decode_vector(archive["dual"]))
    assert result == archive["certificate"]
    return {"archive": str(path), "exact": True,
            "elapsed_seconds": time.monotonic() - started}


def certify_numpy_archive(path: Path, metadata_path: Path, bits: int,
                          trial_path: Path, *, t=None, z=None) -> dict:
    """Select exact dyadic trials from the optimizer's saved complex cores."""
    metadata = json.loads(metadata_path.read_text())
    span = int(metadata["span"])
    t = F(metadata["t"] if t is None else t)
    z = F(metadata["z"] if z is None else z)
    started = time.monotonic()
    with np.load(path, allow_pickle=False) as archive:
        primal_cores = [archive[f"primal_{site}"] for site in range(span)]
        dual_cores = [archive[f"dual_{site}"] for site in range(span)]
    primal, dual = quantize_cores(primal_cores, bits), quantize_cores(dual_cores, bits)
    quantize_seconds = time.monotonic() - started
    started = time.monotonic()
    certificate = exact_certificate(t, z, primal, dual)
    certificate_seconds = time.monotonic() - started
    archive = {"t": str(t), "z": str(z), "source_numpy_archive": str(path),
               "core_dyadic_bits": bits,
               "primal": encode_vector(primal), "dual": encode_vector(dual),
               "certificate": certificate}
    with gzip.open(trial_path, "wt") as stream:
        json.dump(archive, stream, separators=(",", ":"))
        stream.write("\n")
    verification = verify_archive(trial_path)
    comparison = {}
    # This comparison is diagnostic only. It is not an error allowance in the
    # rigorous bound, which applies directly to the chosen dyadic trial.
    if t == F(metadata["t"]) and z == F(metadata["z"]):
        for kind in ("primal", "dual"):
            key = f"final_{kind}"
            if key in metadata:
                exact_rounded = float(F(certificate[f"{kind}_exact"]))
                numerical = float(metadata[key])
                comparison[kind] = {"numerical_objective": numerical,
                                    "dyadic_objective": exact_rounded,
                                    "absolute_difference": abs(exact_rounded - numerical)}
    rationals = [F(value) for key, value in certificate.items() if key.endswith("_exact")]
    return {
        "source_numpy_archive": str(path), "source_metadata": str(metadata_path),
        "core_dyadic_bits": bits,
        "primal_bond": max(primal.ranks, default=1),
        "dual_bond": max(dual.ranks, default=1),
        "stored_integer_core_entries": primal.stored_entries + dual.stored_entries,
        "quantize_seconds": quantize_seconds,
        "certificate_seconds": certificate_seconds,
        "maximum_certificate_integer_bits": max(max(abs(x.numerator).bit_length(),
                                                     x.denominator.bit_length()) for x in rationals),
        "floating_objective_comparison": comparison,
        "certificate": certificate, "saved_trial_verification": verification,
        "scope": "Exact physical fixed-q local-trial enclosure at the specified rational parameters.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--demo-span", type=int)
    parser.add_argument("--bond", type=int, default=2)
    parser.add_argument("--bits", type=int)
    parser.add_argument("--t")
    parser.add_argument("--z")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--trial-output", type=Path)
    parser.add_argument("--verify", type=Path,
                        help="recompute the exact certificate of a saved gzip trial archive")
    parser.add_argument("--from-npz", type=Path,
                        help="certify optimized complex cores saved as primal_i and dual_i arrays")
    parser.add_argument("--metadata", type=Path,
                        help="optimizer metadata with span,t,z and optional final_primal,final_dual")
    args = parser.parse_args()
    if not args.check and args.demo_span is None and args.verify is None and args.from_npz is None:
        parser.error("specify --check, --demo-span, --verify, or --from-npz")
    report = {}
    if args.verify:
        report["verification"] = verify_archive(args.verify)
    if args.from_npz:
        args.output = args.output or args.from_npz.with_name(args.from_npz.stem + "-certificate.json")
        trial_path = args.trial_output or args.output.with_suffix(".trial.json.gz")
        report["physical_trial"] = certify_numpy_archive(
            args.from_npz, args.metadata or args.from_npz.with_suffix(".json"),
            28 if args.bits is None else args.bits, trial_path, t=args.t, z=args.z)
    if args.check:
        started = time.monotonic()
        report["check"] = check_against_sparse()
        report["check"]["elapsed_seconds"] = time.monotonic() - started
    if args.demo_span is not None:
        started = time.monotonic()
        bits = 12 if args.bits is None else args.bits
        t, z = F(args.t or "1/8"), F(args.z or "1")
        a = random_trial(args.demo_span, args.bond, 101, bits)
        b = random_trial(args.demo_span, args.bond, 202, bits)
        result = exact_certificate(t, z, a, b)
        trial_path = args.trial_output or (
            args.output.with_suffix(".trial.json.gz") if args.output else None)
        if trial_path:
            archive = {"t": str(t), "z": str(z),
                       "primal": encode_vector(a), "dual": encode_vector(b),
                       "certificate": result}
            with gzip.open(trial_path, "wt") as stream:
                json.dump(archive, stream, separators=(",", ":"))
                stream.write("\n")
        result.update({"elapsed_seconds": time.monotonic() - started,
                       "input_bond": args.bond, "core_dyadic_bits": bits,
                       "purpose": "unoptimized scalability probe, not a diffusion estimate",
                       "enumerated_pauli_words": 0})
        report["demo"] = result
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report if not args.output else {
        "output": str(args.output),
        "check": report.get("check"),
        "verification": report.get("verification"),
        "physical_trial_summary": {
            "span": report["physical_trial"]["certificate"]["input_span"],
            "bond": report["physical_trial"]["primal_bond"],
            "bits": report["physical_trial"]["core_dyadic_bits"],
            "certificate_seconds": report["physical_trial"]["certificate_seconds"],
            "memory_lower": report["physical_trial"]["certificate"]["memory_lower"],
            "memory_upper": report["physical_trial"]["certificate"]["memory_upper"],
            "comparison": report["physical_trial"]["floating_objective_comparison"],
            "archive_verified": report["physical_trial"]["saved_trial_verification"]["exact"],
        } if "physical_trial" in report else None,
        "demo_summary": {key: report["demo"][key] for key in (
            "input_span", "input_bond", "full_residual_span_bound", "tt_pair_contractions",
            "elapsed_seconds", "memory_lower", "memory_upper", "exact",
        )} if "demo" in report else None,
    }, indent=2))


if __name__ == "__main__":
    main()
