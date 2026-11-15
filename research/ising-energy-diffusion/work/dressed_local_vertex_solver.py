# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""One finite-momentum comparison of the actual balanced local bath vertex.

An exact gauge-back keeps the moving symmetric density and physical current
while using Gaussian rational phases. Full exterior residuals are retained.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gzip
import hashlib
import json
from math import isqrt, nextafter
from pathlib import Path
import resource
import sys
import time

import numpy as np
from scipy.sparse import coo_matrix, diags, eye
from scipy.sparse.linalg import LinearOperator, cg

from current_moment import G, H, SCALE
from curvature_resolvent import RationalVector, index, transitions, word_at
from joint_memory_certificate import decode_vector as decode_old, numerical_vector
from balanced_memory_certificate import (
    ComplexRationalVector, Gaussian, combine, inner, norm_squared, project, delta,
    source, density, local_sources, parity, encode_vector, decode_vector,
    certify, certify_forms,
)


T, Z = F(1, 2), F(1)
ETA = F(4, 5)
SPAN = 8


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def progress(stage, **values):
    print(json.dumps({"stage": stage, **values}), flush=True)


def raw_matrix(span, tangent=T):
    sine = float(2*tangent/(1+tangent*tangent))
    cosine = float((1-tangent*tangent)/(1+tangent*tangent))
    n, m = 3*4**(span-1), 3*4**span
    rows, columns, values = [], [], []
    for column in range(n):
        for target, coefficient, shift in transitions(word_at(column)):
            phase = complex(cosine, sine*shift) if shift else 1.
            rows.append(index(target)); columns.append(column)
            values.append(coefficient*phase/SCALE)
    result = coo_matrix((values, (rows, columns)), shape=(m, n)).tocsr()
    result.eliminate_zeros()
    return result


def sparse_column(vector, size):
    values = numerical_vector(vector, size)
    locations = np.flatnonzero(values)
    return coo_matrix((values[locations], (locations, np.zeros(len(locations), dtype=int))), shape=(size, 1)).tocsr()


def vertex_matrix(span):
    n, m = 3*4**(span-1), 3*4**span
    vectors = local_sources(T)
    wout = [sparse_column(vector, m) for vector in vectors]
    win = [vector[:n] for vector in wout]
    result = sum((float(G)/2*(wout[i]@win[i+2].getH()-wout[i+2]@win[i].getH()) for i in range(2)))
    result.eliminate_zeros()
    return result


def build_operators():
    raw = raw_matrix(SPAN)
    m, n = raw.shape
    e = sparse_column(density(T), m)
    ein = e[:n]
    se = float(norm_squared(density(T)))
    qout = eye(m, dtype=np.complex128, format="csr")-e@e.getH()/se
    qin = eye(n, dtype=np.complex128, format="csr")-ein@ein.getH()/se
    full = (qout@raw@qin).tocsr()
    correction = vertex_matrix(SPAN)
    removed = (full-correction).tocsr()
    for operator in (full, removed):
        operator.eliminate_zeros()
    # These concern the new moving-density compression and actual rank-four
    # subtraction. The previously validated commutator algebra is reused.
    w = complex(3/5, 4/5)
    current = numerical_vector(source(T), m)
    assert np.linalg.norm(raw@ein.toarray().ravel()-(w.conjugate()-1)*current) < 3e-14
    assert np.linalg.norm(correction@ein.toarray().ravel()) == 0
    for operator in (full, removed):
        skew = operator[:n]+operator[:n].getH()
        assert np.max(np.abs(skew.data), initial=0.) < 3e-14
        assert np.linalg.norm(operator@ein.toarray().ravel()) < 3e-14
    return {"full": full, "removed": removed}, se


def gauge_check():
    """Focused new gauge/vertex check, including the one-site correction."""
    span = 3
    original, zero = raw_matrix(span), raw_matrix(span, F(0))
    m, n = original.shape
    angle = 2*np.arctan(.5)
    def phase(word):
        length = (word.bit_length()+1)//2
        left, right = word & 3, (word>>(2*(length-1))) & 3
        exponent = length-3-int(left in (1, 2))+int(right in (1, 2))
        return np.exp(.5j*angle*exponent)
    phases = np.asarray([phase(word_at(i)) for i in range(m)])
    gauged = diags(phases)@original@diags(phases[:n].conjugate())
    rows, columns, c_values, f_values = [], [], [], []
    for column in range(n):
        word = word_at(column)
        length = (word.bit_length()+1)//2
        if length == 1:
            continue  # F_L+F_R-2F_1 and C both vanish here.
        for shift, c_sign in ((0, -1), (2*(length-1), 1)):
            letter = (word>>shift)&3
            if letter in (2, 3):
                rows.append(index(word^(1<<shift))); columns.append(column)
                c_values.append(c_sign*float(G))
                f_values.append((-2 if letter == 2 else 2)*float(G))
    C = coo_matrix((c_values, (rows, columns)), shape=(m, n)).tocsr()
    iF = coo_matrix((f_values, (rows, columns)), shape=(m, n)).tocsr()
    s = c = 2/np.sqrt(5.)
    difference = gauged-(zero+1j*s*C+(c-1)*iF)
    gauge_error = float(np.max(np.abs(difference.data), initial=0.))
    assert gauge_error < 4e-14
    # Compare the transformed rational rank-four correction to i*s*C_b.
    p = [RationalVector({49: 1, 19: -1}), RationalVector({61: 1, 31: -1})]
    q = [RationalVector({33: 1, 18: 1}), RationalVector({45: 1, 30: 1})]
    cb = np.zeros((m, n), dtype=np.complex128)
    for pv, qv in zip(p, q):
        pc = numerical_vector(ComplexRationalVector(pv, RationalVector({})), m)
        qc = numerical_vector(ComplexRationalVector(qv, RationalVector({})), m)
        cb += float(G)/2*(np.outer(pc, qc[:n].conjugate())+np.outer(qc, pc[:n].conjugate()))
    transformed = diags(phases)@vertex_matrix(span)@diags(phases[:n].conjugate())
    vertex_error = float(np.max(np.abs(transformed.toarray()-1j*s*cb)))
    assert vertex_error < 4e-14
    return {"balanced_gauge_max_error": gauge_error, "actual_local_vertex_max_error": vertex_error,
            "one_site_F_sigma_correction_retained": True,
            "moving_density_continuity_and_projection": True,
            "full_and_removed_baths_skew_adjoint_on_local_core": True}


def quantize_raw(values, bits):
    denominator = 2**bits
    def component(part):
        return RationalVector({word_at(i): int(round(float(value)*denominator))
                               for i, value in enumerate(part) if abs(value) >= .5/denominator}, denominator).clean()
    return project(ComplexRationalVector(component(values.real), component(values.imag)), T)


def normal_solver(operator, label):
    n = operator.shape[1]
    adjoint = operator.getH()
    normal = LinearOperator((n, n), matvec=lambda v: float(ETA)**2*v+adjoint@(operator@v), dtype=np.complex128)
    diagonal = float(ETA)**2+np.asarray(abs(operator).power(2).sum(axis=0)).ravel()
    preconditioner = LinearOperator((n, n), matvec=lambda v: v/diagonal, dtype=np.complex128)
    def run(rhs, seed, role):
        started, iterations = time.monotonic(), 0
        def callback(_):
            nonlocal iterations
            iterations += 1
        vector, status = cg(normal, rhs, x0=seed, M=preconditioner,
                            rtol=2e-11, atol=1e-13, maxiter=5000, callback=callback)
        residual = float(np.linalg.norm(normal@vector-rhs))
        report = {"status": int(status), "iterations": iterations, "normal_residual": residual,
                  "seconds": round(time.monotonic()-started, 3)}
        assert status == 0
        progress("solve", bath=label, role=role, **report)
        return vector, report
    return run


def old_warmstart(directory, size):
    path = directory/"joint-memory-certificate-span-eight.trial.json.gz"
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    saved = next(row for row in archive["trial"] if F(row["t"]) == T and F(row["z"]) == Z)
    a = numerical_vector(decode_old(saved["primal"]), size)
    b = numerical_vector(decode_old(saved["dual"]), size)
    local = np.zeros(size, dtype=np.complex128)
    local[index(1)], local[index(3)] = float(G), float(H)
    w = complex(.6, .8)
    e = numerical_vector(density(T), size)
    se = float(norm_squared(density(T)))
    def project_float(v):
        return v-e*(np.vdot(e, v)/se)
    # j_k=-2g ZY-(w/2)delta_k(gX+hZ). This supplies a local
    # primitive correction to the old source seed, without reusing its bound.
    return {"primal": project_float(-2*float(G)*a-w*local/2),
            "dual": project_float(-2*float(G)*b)}, {
        "archive": str(path), "sha256": fingerprint(path),
        "scope": "Warm start only; old fixed-q memory endpoints are not the symmetric-density observable",
        "primal_seed_recipe": "Q_e[-2g a_old-(w/2)(gX+hZ)]", "dual_seed_recipe": "Q_e[-2g b_old]"}


def paired_certificate(full, removed, se):
    """Exact cross-bath difference from stationary local form factors.

    Full residual Grams give a correlated error bound; entry discs give an
    independent bound. This small-matrix calculation calls no new generator.
    """
    def unpack(value):
        return Gaussian(F(value["real"]), F(value["imag"]))
    def pack(value):
        return {"real": str(value.real), "imag": str(value.imag)}
    def sqrt_upper(value):
        assert value >= 0
        scale = 10**40
        target = value.numerator*scale*scale
        root = isqrt(target//value.denominator)
        return F(root+(root*root*value.denominator < target), scale)
    def absolute(value):
        return sqrt_upper(value.real*value.real+value.imag*value.imag)
    def mv(matrix, vector):
        return [sum((matrix[i][j]*vector[j] for j in range(4)), Gaussian()) for i in range(4)]
    def adjoint(matrix):
        return [[matrix[j][i].conjugate() for j in range(4)] for i in range(4)]
    def mm(left, right):
        return [[sum((left[i][k]*right[k][j] for k in range(4)), Gaussian()) for j in range(4)] for i in range(4)]
    def quadratic(vector, matrix):
        value = sum((a.conjugate()*b for a, b in zip(vector, mv(matrix, vector))), Gaussian())
        assert value.imag == 0 and value.real >= 0
        return value.real
    def interval(center, radius):
        lower, upper = center.real-radius, center.real+radius
        return {"center": pack(center), "error_upper_exact": str(radius),
                "lower_exact": str(lower), "upper_exact": str(upper),
                "lower": nextafter(float(lower), -float("inf")),
                "upper": nextafter(float(upper), float("inf"))}
    signs = [1, 1, -1, -1]
    f, m = full["forms"], removed["forms"]
    cf = [unpack(f["centers"][i][4]) for i in range(4)]
    cm = [unpack(m["centers"][i][4]) for i in range(4)]
    ef = [F(f["radii_upper_exact"][i][4]) for i in range(4)]
    em = [F(m["radii_upper_exact"][i][4]) for i in range(4)]
    gf = [[signs[i]*signs[j]*unpack(f["residual_gram"][i][j]) for j in range(4)] for i in range(4)]
    gm = [[signs[i]*signs[j]*unpack(m["residual_gram"][i][j]) for j in range(4)] for i in range(4)]
    nf, nm = F(f["residual_norm_squared_exact"][4]), F(m["residual_norm_squared_exact"][4])
    J = [[Gaussian() for _ in range(4)] for _ in range(4)]
    for i in range(2):
        J[i][i+2], J[i+2][i] = Gaussian(G/2), Gaussian(-G/2)
    B = [[signs[i]*J[i][j] for j in range(4)] for i in range(4)]
    def bound(matrix):
        center = -sum((a.conjugate()*b for a, b in zip(cf, mv(matrix, cm))), Gaussian())/se
        entry = sum((absolute(matrix[i][j])*(absolute(cf[i])*em[j]+absolute(cm[j])*ef[i]+ef[i]*em[j])
                     for i in range(4) for j in range(4)), F(0))/se
        vf, vm = mv(matrix, cm), mv(adjoint(matrix), cf)
        trace_matrix = mm(mm(mm(gf, matrix), gm), adjoint(matrix))
        trace = sum((trace_matrix[i][i] for i in range(4)), Gaussian())
        assert trace.imag == 0 and trace.real >= 0
        correlated = (sqrt_upper(nf*quadratic(vf, gf))/ETA
                      +sqrt_upper(nm*quadratic(vm, gm))/ETA
                      +sqrt_upper(nf*nm*trace.real)/(ETA*ETA))/se
        return {**interval(center, min(entry, correlated)),
                "entry_disk_error_upper_exact": str(entry),
                "correlated_gram_error_upper_exact": str(correlated)}
    result = bound(B)
    channels = []
    for i in range(2):
        block = [[Gaussian() for _ in range(4)] for _ in range(4)]
        block[i][i+2], block[i+2][i] = B[i][i+2], B[i+2][i]
        channels.append(bound(block))
    old_lower = F(full["certificate"]["memory_lower_exact"])-F(removed["certificate"]["memory_upper_exact"])
    old_upper = F(full["certificate"]["memory_upper_exact"])-F(removed["certificate"]["memory_lower_exact"])
    result["independent_interval_difference"] = {"lower_exact": str(old_lower), "upper_exact": str(old_upper)}
    result["algebraic_channel_contribution"] = channels
    result["channel_scope"] = "The two terms of R_full D_b R_removed, with both dressed resolvents fixed; not separate one-channel removal experiments."
    # Woodbury is evaluated at certified matrix centers only. Its estimate is
    # a diagnostic; the rigorous difference enclosure above needs no inverse.
    tm = np.asarray([[complex(unpack(m["centers"][i][j])) for j in range(4)] for i in range(4)])
    jc = np.asarray([[complex(value) for value in row] for row in J])
    am = np.asarray(list(map(complex, cm)))
    ell = np.asarray([complex(unpack(m["centers"][4][i])) for i in range(4)])
    feedback = ell@jc@np.linalg.solve(np.eye(4)-tm@jc, am)/float(se)
    result["dressed_feedback_center_estimate"] = {"real": float(feedback.real), "imag": float(feedback.imag),
                                                 "scope": "Diagnostic evaluation at stationary form-factor centers; the paired interval is the certified result."}
    result["identity"] = "M_full-M_removed=-a_full† S J a_removed/s_e; r_i already includes i*s"
    result["exact_residual_grams_used"] = True
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, default=44)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("dressed-local-vertex-span-eight.json"))
    args = parser.parse_args()
    started = time.monotonic()
    checks = gauge_check()
    operators, se = build_operators()
    m, n = operators["full"].shape
    seed, seed_metadata = old_warmstart(Path(__file__).parent, n)
    exact_sources = local_sources(T)+[source(T)]
    source_arrays = [numerical_vector(vector, m) for vector in exact_sources]
    current = source_arrays[-1]
    saved, numerical, report = {}, {}, {}
    previous_local = [None]*4
    for label, removed in (("full", False), ("removed", True)):
        operator = operators[label]
        run = normal_solver(operator, label)
        a, ar = run(operator.getH()@current, seed["primal"], "current primal")
        b, br = run(float(ETA)*current[:n], seed["dual"], "current dual")
        primal, dual = quantize_raw(a, args.bits), quantize_raw(b, args.bits)
        selected = []
        solver = {"primal": ar, "dual": br, "local": []}
        for i, rhs in enumerate(source_arrays[:4]):
            x, xr = run(float(ETA)*rhs[:n]-operator.getH()@rhs, previous_local[i], f"local resolvent {i}")
            selected.append(quantize_raw(x, args.bits))
            previous_local[i] = x
            numerical[f"{label}_local_{i}"] = x
            solver["local"].append(xr)
        right = selected+[combine((F(1), dual), (F(-1), primal))]
        certificate = certify(T, Z, primal, dual, removed=removed)
        forms = certify_forms(T, Z, exact_sources, right, removed=removed,
                              labels=["r1", "r2", "q1", "q2", "j_k"])
        saved[label] = {"removed": removed, "primal": encode_vector(primal), "dual": encode_vector(dual),
                        "right_trials": [encode_vector(vector) for vector in right],
                        "certificate": certificate, "forms": forms}
        report[label] = {"certificate": certificate, "forms": forms, "solver": solver}
        numerical[f"{label}_primal"], numerical[f"{label}_dual"] = a, b
        seed = {"primal": a, "dual": b}
        progress("bath_certified", bath=label)
    paired = paired_certificate(report["full"], report["removed"], norm_squared(density(T)))
    npz = args.output.with_suffix(".npz")
    np.savez_compressed(npz, **numerical)
    archive_path = args.output.with_suffix(".trial.json.gz")
    archive = {"t": str(T), "z": str(Z), "eta": str(ETA), "span": SPAN,
               "dyadic_bits": args.bits, "source": encode_vector(source(T)), "density": encode_vector(density(T)),
               "local_source": [encode_vector(vector) for vector in exact_sources[:4]], "bath": saved,
               "paired_certificate": paired}
    with gzip.open(archive_path, "wt") as stream:
        json.dump(archive, stream, separators=(",", ":"))
        stream.write("\n")
    with gzip.open(archive_path, "rt") as stream:
        reloaded = json.load(stream)
    reloaded_sources = [decode_vector(value) for value in reloaded["local_source"]]+[decode_vector(reloaded["source"])]
    assert [encode_vector(value) for value in reloaded_sources] == [encode_vector(value) for value in exact_sources]
    assert reloaded["density"] == encode_vector(density(T))
    for label, row in reloaded["bath"].items():
        primal, dual = decode_vector(row["primal"]), decode_vector(row["dual"])
        right = [decode_vector(value) for value in row["right_trials"]]
        assert certify(T, Z, primal, dual, removed=row["removed"]) == row["certificate"]
        assert certify_forms(T, Z, reloaded_sources, right, removed=row["removed"],
                             labels=["r1", "r2", "q1", "q2", "j_k"]) == row["forms"]
    assert paired_certificate(reloaded["bath"]["full"], reloaded["bath"]["removed"], norm_squared(density(T))) == reloaded["paired_certificate"]
    result = {"t": str(T), "z": str(Z), "eta": str(ETA), "span": SPAN,
              "density_norm_squared_exact": str(norm_squared(density(T))),
              "normalization": "Physical symmetric-density memory Re<j_k,(eta-delta_bath)^-1j_k>/||e_k||²",
              "gauge": "Exact unitary pullback of balanced E_k,j and full cosine vertex; Gaussian rational phases",
              "focused_check": checks, "warm_start": seed_metadata, "bath": report,
              "paired_certificate": paired,
              "exact_archive": str(archive_path), "exact_archive_sha256": fingerprint(archive_path),
              "numerical_archive": str(npz), "all_trials_and_form_certificates_reloaded": True,
              "source_and_density_metadata_reloaded": True,
              "peak_resident_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform == "darwin" else 1024),
              "elapsed_seconds": round(time.monotonic()-started, 3)}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    progress("complete", result=str(args.output), elapsed_seconds=result["elapsed_seconds"], archive_readback=True)


if __name__ == "__main__":
    main()
