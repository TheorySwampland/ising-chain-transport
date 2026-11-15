# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Optimize local primal-dual current trials and certify their exact gap."""

import argparse
from fractions import Fraction as F
import json
from math import nextafter
from pathlib import Path
import time

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import LinearOperator, cg, lsmr

from curvature_resolvent import CHI, RationalVector, combine, dot, index, transitions, word_at
from current_moment import G
from local_current_corrector import even_y, reverse


PREF = G * G / CHI
CURRENT = RationalVector({14: 1, 11: -1})


def matrix(span, parity):
    n = 3 * 4 ** (span - 1)
    representative = [word_at(i) for i in range(n)
                      if even_y(word_at(i)) == parity and word_at(i) < reverse(word_at(i))]
    row, col, value = [], [], []
    scale = 2000 * np.sqrt(2)
    for column, word in enumerate(representative):
        for source, sign in ((word, 1), (reverse(word), -1)):
            for target, coefficient, _ in transitions(source):
                row.append(index(target))
                col.append(column)
                value.append(sign * coefficient / scale)
    result = coo_matrix((value, (row, col)), shape=(4 * n, len(representative))).tocsr()
    result.eliminate_zeros()
    return representative, result


def exact_vector(representative, coefficient, bits=44):
    denominator = 2 ** bits
    numerator = {}
    for word, value in zip(representative, coefficient):
        rounded = int(round(float(value) * denominator / np.sqrt(2)))
        if rounded:
            numerator[word], numerator[reverse(word)] = rounded, -rounded
    return RationalVector(numerator, denominator).clean()


def certify(eta, a, b):
    da, db = a.a(), b.a()
    residual = combine((F(1), CURRENT), (F(-1), da))
    defect_1 = combine((F(1), residual), (-eta, b))
    defect_2 = combine((F(1), db), (eta, a))
    primal = eta * dot(a, a) + dot(residual, residual) / eta
    dual = 2 * dot(CURRENT, b) - eta * dot(b, b) - dot(db, db) / eta
    first, second = dot(defect_1, defect_1), dot(defect_2, defect_2)
    gap = (first + second) / eta
    assert primal - dual == gap
    lower, upper = max(F(), PREF * dual), PREF * primal
    return {
        "eta": str(eta), "lower_exact": str(lower), "upper_exact": str(upper),
        "lower": nextafter(float(lower), float("-inf")) if lower else 0.0,
        "upper": nextafter(float(upper), float("inf")),
        "gap_exact": str(PREF * gap), "gap": nextafter(float(PREF * gap), float("inf")),
        "first_defect_squared_exact": str(first), "second_defect_squared_exact": str(second),
        "primal_norm_squared_exact": str(dot(a, a)), "dual_norm_squared_exact": str(dot(b, b)),
        "primal_residual_squared_exact": str(dot(residual, residual)),
        "primal_terms": len(a.numerator), "dual_terms": len(b.numerator),
        "first_defect_max_span": max((w.bit_length() + 1) // 2 for w in defect_1.numerator),
        "second_defect_max_span": max((w.bit_length() + 1) // 2 for w in defect_2.numerator),
        "gap_identity": True,
    }


def save_pair(path, eta, a, b):
    content = {"eta": np.array(str(eta))}
    for name, vector in (("a", a), ("b", b)):
        words = sorted(vector.numerator)
        content[f"{name}_word"] = np.array(words, dtype=np.uint64)
        content[f"{name}_numerator"] = np.array([vector.numerator[w] for w in words], dtype=np.int64)
        content[f"{name}_denominator"] = np.array(vector.denominator, dtype=np.uint64)
    np.savez_compressed(path, **content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--span", type=int, default=8)
    parser.add_argument("--eta", nargs="+", default=["1", "0.3", "0.1"])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--save-eta")
    parser.add_argument("--verify-pair", type=Path)
    args = parser.parse_args()
    if args.verify_pair:
        with np.load(args.verify_pair, allow_pickle=False) as data:
            vectors = []
            for name in ("a", "b"):
                vectors.append(RationalVector({int(w): int(v) for w, v in zip(data[f"{name}_word"], data[f"{name}_numerator"])},
                                              int(data[f"{name}_denominator"])))
            result = certify(F(str(data["eta"])), *vectors)
        print(json.dumps(result, indent=2))
        return
    if args.span < 2:
        parser.error("--span must be at least two")
    if args.save_eta and not args.output:
        parser.error("--save-eta requires --output")
    started = time.monotonic()
    reps_a, op_a = matrix(args.span, True)
    reps_b, op_b = matrix(args.span, False)
    source = np.zeros(op_a.shape[0])
    source[index(14)], source[index(11)] = 1, -1
    source_b = np.zeros(len(reps_b))
    source_b[reps_b.index(11)] = -np.sqrt(2)
    diagonal = np.asarray(op_b.multiply(op_b).sum(axis=0)).ravel()
    previous_b = None
    result = []
    for eta in map(F, args.eta):
        value = float(eta)
        solve_a = lsmr(op_a, source, damp=value, atol=1e-11, btol=1e-11, maxiter=6000)
        def matvec(vector):
            return op_b.T @ (op_b @ vector) + value * value * vector
        normal = LinearOperator((len(reps_b), len(reps_b)), matvec=matvec, dtype=float)
        preconditioner = LinearOperator(normal.shape, matvec=lambda vector: vector / (diagonal + value * value), dtype=float)
        iterations = [0]
        def callback(_):
            iterations[0] += 1
        coefficient_b, status_b = cg(normal, value * source_b, x0=previous_b, M=preconditioner,
                                      rtol=1e-10, atol=1e-12, maxiter=6000, callback=callback)
        previous_b = coefficient_b
        a, b = exact_vector(reps_a, solve_a[0]), exact_vector(reps_b, coefficient_b)
        row = certify(eta, a, b)
        row.update({"span": args.span, "primal_stop": int(solve_a[1]), "primal_iterations": int(solve_a[2]),
                    "dual_stop": int(status_b), "dual_iterations": iterations[0],
                    "elapsed_seconds": round(time.monotonic() - started, 3)})
        if args.save_eta and eta == F(args.save_eta):
            path = args.output.with_name(f"abel-pair-span{args.span}-eta{eta.numerator}_{eta.denominator}.npz")
            save_pair(path, eta, a, b)
            row["pair_file"] = path.name
        result.append(row)
        print(json.dumps({k: row[k] for k in ("span", "eta", "lower", "upper", "gap", "primal_iterations", "dual_iterations", "elapsed_seconds")}), flush=True)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps({
                "primal_dimension": len(reps_a), "dual_dimension": len(reps_b),
                "codomain_dimension": op_a.shape[0], "result": result,
                "scope": "Exact full-commutator primal-dual bounds at positive frequency; no zero-frequency extrapolation.",
            }, indent=2) + "\n")


if __name__ == "__main__":
    main()
