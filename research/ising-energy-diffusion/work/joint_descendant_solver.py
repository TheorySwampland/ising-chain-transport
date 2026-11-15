# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Complete sparse flexible first/descendant correctors with exact certificates.

Source j=g(YZ-ZY), balanced endpoint vertex C=(T_L-T_R)/2, full delta_0.
All four trials are independently represented in their exact symmetry sectors.
No fixed-energy projection or finite-support compression of residuals is used.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import gzip
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import LinearOperator, cg

from current_moment import G, H, SCALE
from curvature_resolvent import RationalVector, combine, dot, transitions, word_at
from local_current_corrector import even_y, reverse
from joint_descendant_certificate import (
    SOURCE, certify, decode_vector, encode_vector, vertex, verify_archive,
)


SECTOR = {"a": (True, -1), "b": (True, 1),
          "x": (False, -1), "y": (False, 1)}


class NumericalBudget(Exception):
    pass


@dataclass
class Basis:
    span: int
    even: bool
    reflection: int

    def __post_init__(self):
        self.representative = []
        self.lookup = {}
        for i in range(3 * 4 ** (self.span - 1)):
            word = word_at(i)
            if even_y(word) != self.even:
                continue
            reflected = reverse(word)
            if word > reflected or (word == reflected and self.reflection == -1):
                continue
            column = len(self.representative)
            self.representative.append(word)
            weight = 1. if word == reflected else 1 / np.sqrt(2.)
            self.lookup[word] = (column, weight)
            if word != reflected:
                self.lookup[reflected] = (column, self.reflection * weight)

    def __len__(self):
        return len(self.representative)

    def expansion(self, column):
        word = self.representative[column]
        reflected = reverse(word)
        if word == reflected:
            return ((word, 1.),)
        return ((word, 1 / np.sqrt(2.)), (reflected, self.reflection / np.sqrt(2.)))

    def coordinates(self, vector):
        result = np.zeros(len(self))
        for word, numerator in vector.numerator.items():
            if numerator:
                row, weight = self.lookup[word]
                result[row] += weight * float(F(numerator, vector.denominator))
        return result

    def quantize(self, coefficient, bits):
        denominator, numerator = 2 ** bits, {}
        for column, word in enumerate(self.representative):
            reflected = reverse(word)
            normalization = 1. if word == reflected else 1 / np.sqrt(2.)
            value = int(round(float(coefficient[column]) * normalization * denominator))
            if value:
                numerator[word] = value
                if word != reflected:
                    numerator[reflected] = self.reflection * value
        vector = RationalVector(numerator, denominator).clean()
        check_sector(vector, self.even, self.reflection)
        return vector


def check_sector(vector, even, reflection):
    for word, value in vector.numerator.items():
        assert even_y(word) == even
        assert vector.numerator.get(reverse(word), 0) == reflection * value


def vertex_transitions(word):
    """Independent numerical endpoint action, with physical coupling g."""
    last = 2 * (((word.bit_length() + 1) // 2) - 1)
    if (word & 3) in (2, 3):
        yield word ^ 1, -float(G)
    if ((word >> last) & 3) in (2, 3):
        yield word ^ (1 << last), float(G)


def matrix(domain, codomain, kind):
    rows, columns, values = [], [], []
    for column in range(len(domain)):
        cancelled = {}
        for word, source_weight in domain.expansion(column):
            targets = ((target, value / SCALE) for target, value, _ in transitions(word)) if kind == "delta" else vertex_transitions(word)
            for target, value in targets:
                entry = codomain.lookup.get(target)
                if entry is None:
                    cancelled[target] = cancelled.get(target, 0.) + source_weight * value
                    continue
                row, target_weight = entry
                rows.append(row)
                columns.append(column)
                values.append(source_weight * target_weight * value)
        assert max((abs(value) for value in cancelled.values()), default=0.) < 2e-13
    result = coo_matrix((values, (rows, columns)), shape=(len(codomain), len(domain))).tocsr()
    result.eliminate_zeros()
    return result


def sparse_max(matrix):
    return float(np.max(np.abs(matrix.data), initial=0.))


def build(span):
    domain = {name: Basis(span, *symmetry) for name, symmetry in SECTOR.items()}
    output = {name: Basis(span + 1, *symmetry) for name, symmetry in SECTOR.items()}
    for name in SECTOR:
        assert output[name].representative[:len(domain[name])] == domain[name].representative
    op = {
        "A": matrix(domain["a"], output["x"], "delta"),
        "B": matrix(domain["b"], output["y"], "delta"),
        "X": matrix(domain["x"], output["a"], "delta"),
        "Y": matrix(domain["y"], output["b"], "delta"),
        "Ca": matrix(domain["a"], output["y"], "vertex"),
        "Cy": matrix(domain["y"], output["a"], "vertex"),
    }
    # These checks concern the newly assembled symmetry maps, not a repeat of
    # the existing commutator backend's Pauli algebra checks.
    assert sparse_max(op["A"][:len(domain["x"])] + op["X"][:len(domain["a"])].T) < 2e-13
    assert sparse_max(op["B"][:len(domain["y"])] + op["Y"][:len(domain["b"])].T) < 2e-13
    assert sparse_max(op["Ca"][:len(domain["y"])] - op["Cy"][:len(domain["a"])].T) < 2e-14
    return domain, output, op


def check_new_vertex(domain, output, op):
    for word in (1, 2, 3):
        assert not vertex(RationalVector({word: 1})).numerator
    cf = vertex(SOURCE)
    assert not combine((F(1), cf), (-2 * G * G, RationalVector({10: 1, 15: -1}))).numerator
    companion = RationalVector({6: 1, 9: 1})  # YX+XY.
    assert not combine((F(1), SOURCE.a()), (-2 * H, vertex(companion))).numerator
    eigenvector = RationalVector({10: 1, 14: 1, 11: -1, 15: -1})
    assert not combine((F(1), vertex(eigenvector)), (-2 * G, eigenvector)).numerator
    errors = {}
    for name, target, key in (("a", "y", "Ca"), ("y", "a", "Cy")):
        coefficient = np.random.default_rng(119 + len(domain[name])).normal(size=len(domain[name]))
        trial = domain[name].quantize(coefficient, 20)
        actual = op[key] @ domain[name].coordinates(trial)
        expected = output[target].coordinates(vertex(trial))
        errors[key] = float(np.max(np.abs(actual - expected), initial=0.))
        assert errors[key] < 2e-13
    return {"one_site_cancellation": True, "physical_Cj_identity": True,
            "delta_j_vertex_witness": True, "exact_norm_eigenvector_2g": True,
            "matrix_vs_rational_vertex_max_error": errors,
            "new_four_defect_gap": "checked by every exact certificate and archive readback"}


def norm_diagonal(matrix):
    return np.asarray(matrix.multiply(matrix).sum(axis=0)).ravel()


def solve(operator, rhs, diagonal, *, seed, tolerance, deadline, label):
    iterations = 0
    started = time.monotonic()
    best = np.zeros_like(rhs) if seed is None else seed.copy()
    def callback(current):
        nonlocal iterations, best
        iterations += 1
        best = current.copy()
        if time.monotonic() >= deadline:
            raise NumericalBudget
    preconditioner = LinearOperator(operator.shape, matvec=lambda v: v / diagonal, dtype=float)
    timed_out = False
    try:
        selected, status = cg(operator, rhs, x0=seed, M=preconditioner,
                              rtol=tolerance, atol=1e-13, maxiter=6000, callback=callback)
    except NumericalBudget:
        selected, status, timed_out = best, 6001, True
    residual = operator @ selected - rhs
    residual_norm = float(np.linalg.norm(residual))
    report = {"label": label, "status": int(status), "iterations": iterations,
              "timed_out": timed_out, "normal_residual_norm": residual_norm,
              "relative_normal_residual": residual_norm / max(float(np.linalg.norm(rhs)), 1e-300),
              "mass_scaled_trial_error_upper_estimate": residual_norm,
              "quadratic_cost_error_upper_estimate": residual_norm**2,
              "coercivity": "mass-scaled normal operator >= I; estimates use floating residuals",
              "elapsed_seconds": round(time.monotonic() - started, 3)}
    print(json.dumps(report), flush=True)
    if timed_out:
        raise NumericalBudget(f"Case budget reached during {label}; no incomplete comparison retained")
    return selected, report


def numerical_solve(domain, output, op, eta, rho, weight, seed, tolerance, deadline):
    eta, rho, weight = float(eta), float(rho), float(weight)
    na, nb, nx, ny = (len(domain[key]) for key in ("a", "b", "x", "y"))
    A, B, X, Y = op["A"] / eta, op["B"] / rho, op["X"] / eta, op["Y"] / rho
    Ca, Cy = np.sqrt(weight / rho) * op["Ca"], np.sqrt(weight / rho) * op["Cy"]
    f_out, f_in = output["x"].coordinates(SOURCE) / np.sqrt(eta), domain["x"].coordinates(SOURCE) / np.sqrt(eta)
    diagonal_a = 1 + norm_diagonal(A)
    diagonal_b = 1 + norm_diagonal(B)
    diagonal_x = 1 + norm_diagonal(X)
    diagonal_y = 1 + norm_diagonal(Cy) + norm_diagonal(Y)
    rhs_a = A.T @ f_out
    report = {}
    def get_seed(key, scale):
        return None if key not in seed else scale * seed[key]
    initial_operator = LinearOperator((na, na), matvec=lambda u: u + A.T @ (A @ u), dtype=float)
    u0, report["initial_only"] = solve(initial_operator, rhs_a, diagonal_a,
                                      seed=get_seed("a0", np.sqrt(eta)), tolerance=tolerance,
                                      deadline=deadline, label="initial-only a0")
    descendant_operator = LinearOperator((nb, nb), matvec=lambda v: v + B.T @ (B @ v), dtype=float)
    v0, report["posthoc_descendant"] = solve(descendant_operator, B.T @ (Ca @ u0), diagonal_b,
                                            seed=get_seed("b0", np.sqrt(weight * eta * rho)), tolerance=tolerance,
                                            deadline=deadline, label="posthoc b0 for selected a0")
    def primal_matvec(vector):
        u, v = vector[:na], vector[na:]
        residual = Ca @ u - B @ v
        return np.concatenate((u + A.T @ (A @ u) + Ca.T @ residual,
                               v - B.T @ residual))
    primal_operator = LinearOperator((na + nb, na + nb), matvec=primal_matvec, dtype=float)
    primal_seed = np.concatenate((get_seed("a", np.sqrt(eta)) if "a" in seed else u0,
                                  get_seed("b", np.sqrt(weight * eta * rho)) if "b" in seed else v0))
    uv, report["joint_primal"] = solve(primal_operator, np.concatenate((rhs_a, np.zeros(nb))),
                                      np.concatenate((diagonal_a + norm_diagonal(Ca), diagonal_b)),
                                      seed=primal_seed, tolerance=tolerance,
                                      deadline=deadline, label="joint a,b")
    def dual_matvec(vector):
        r, s = vector[:nx], vector[nx:]
        coupled = X @ r + Cy @ s
        return np.concatenate((r + X.T @ coupled, s + Cy.T @ coupled + Y.T @ (Y @ s)))
    dual_operator = LinearOperator((nx + ny, nx + ny), matvec=dual_matvec, dtype=float)
    dual_seed = None
    if "x" in seed and "y" in seed:
        dual_seed = np.concatenate((np.sqrt(eta) * seed["x"],
                                    np.sqrt(rho / (weight * eta)) * seed["y"]))
    rs, report["independent_dual"] = solve(dual_operator, np.concatenate((f_in, np.zeros(ny))),
                                          np.concatenate((diagonal_x, diagonal_y)), seed=dual_seed,
                                          tolerance=tolerance, deadline=deadline, label="independent x,y")
    vectors = {"a": uv[:na] / np.sqrt(eta), "b": uv[na:] / np.sqrt(weight * eta * rho),
               "x": rs[:nx] / np.sqrt(eta), "y": rs[nx:] * np.sqrt(weight * eta / rho),
               "a0": u0 / np.sqrt(eta), "b0": v0 / np.sqrt(weight * eta * rho)}
    return vectors, report


def load_seed(path, domain):
    if not path:
        return {}
    result = {}
    with np.load(path, allow_pickle=False) as archive:
        for key in ("a", "b", "x", "y", "a0", "b0"):
            name = key[0]
            representatives = archive[f"{key}_representative"]
            assert np.array_equal(np.asarray(domain[name].representative[:len(representatives)]), representatives)
            result[key] = np.zeros(len(domain[name]))
            result[key][:len(representatives)] = archive[key]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--span", type=int, default=6)
    parser.add_argument("--eta", default="1")
    parser.add_argument("--rho", default="1")
    parser.add_argument("--weight", default="1")
    parser.add_argument("--bits", type=int, default=44)
    parser.add_argument("--rtol", type=float, default=2e-11)
    parser.add_argument("--seconds", type=float, default=300)
    parser.add_argument("--seed-npz", type=Path)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    eta, rho, weight = map(F, (args.eta, args.rho, args.weight))
    if args.span < 2 or min(eta, rho, weight) <= 0 or args.bits < 1 or args.seconds <= 0:
        parser.error("require span>=2 and positive frequencies, weight, precision, and time budget")
    started = time.monotonic()
    domain, output, operators = build(args.span)
    build_seconds = time.monotonic() - started
    checks = check_new_vertex(domain, output, operators) if args.check else {}
    seed = load_seed(args.seed_npz, domain)
    vectors, solver = numerical_solve(domain, output, operators, eta, rho, weight, seed,
                                      args.rtol, started + args.seconds)
    numerical_seconds = time.monotonic() - started
    trials = {key: domain[key[0]].quantize(value, args.bits) for key, value in vectors.items()}
    joint = certify(eta, rho, weight, *(trials[name] for name in ("a", "b", "x", "y")))
    sequential = certify(eta, rho, weight, *(trials[name] for name in ("a0", "b0", "x", "y")))
    cost_gain = F(sequential["joint_primal_exact"]) - F(joint["joint_primal_exact"])
    initial_increase = F(joint["initial_primal_exact"]) - F(sequential["initial_primal_exact"])
    descendant_decrease = F(sequential["weighted_descendant_contribution_exact"]) - F(joint["weighted_descendant_contribution_exact"])
    assert cost_gain == descendant_decrease - initial_increase
    npz_path = args.output.with_suffix(".npz")
    arrays = {key: value for key, value in vectors.items()}
    arrays.update({f"{key}_representative": np.asarray(domain[key[0]].representative, dtype=np.uint64) for key in vectors})
    np.savez_compressed(npz_path, **arrays)
    metadata = {"span": args.span, "eta": str(eta), "rho": str(rho), "weight": str(weight),
                "source": "physical j=(7/5)(YZ-ZY)", "vertex": "C=(T_L-T_R)/2",
                "normalization": "unscaled J_lambda; no susceptibility or finite-momentum memory prefactor",
                "energy_projection": False, "dyadic_bits": args.bits,
                "sector": {name: {"even_Y": value[0], "reflection": value[1]} for name, value in SECTOR.items()},
                "domain_dimension": {name: len(basis) for name, basis in domain.items()},
                "output_dimension": {name: len(basis) for name, basis in output.items()},
                "matrix_nonzero": {name: matrix.nnz for name, matrix in operators.items()},
                "sparse_matrix_bytes": sum(matrix.data.nbytes + matrix.indices.nbytes + matrix.indptr.nbytes for matrix in operators.values()),
                "build_seconds": round(build_seconds, 3), "numerical_seconds": round(numerical_seconds, 3),
                "solver": solver, "focused_check": checks,
                "seed_npz": str(args.seed_npz) if args.seed_npz else None,
                "numerical_archive": str(npz_path),
                "joint_adaptation_gain_exact": str(cost_gain), "joint_adaptation_gain": float(cost_gain),
                "initial_cost_increase_exact": str(initial_increase),
                "weighted_descendant_cost_decrease_exact": str(descendant_decrease),
                "comparison_scope": "Exact selected-cost comparison; floating coercive residual estimates do not certify globally optimal sequential cost."}
    archive_path = args.output.with_name(args.output.stem + "-trial.json.gz")
    archive = {"eta": str(eta), "rho": str(rho), "weight": str(weight), "span": args.span,
               "trials": {key: encode_vector(vector) for key, vector in trials.items()},
               "certificate": {"joint": joint, "sequential": sequential}, "metadata": metadata}
    with gzip.open(archive_path, "wt") as stream:
        json.dump(archive, stream, separators=(",", ":"))
        stream.write("\n")
    # Every saved vector, including both sequential comparators, is reloaded.
    with gzip.open(archive_path, "rt") as stream:
        reloaded = json.load(stream)
    for key, encoded in reloaded["trials"].items():
        check_sector(decode_vector(encoded), *SECTOR[key[0]])
    verification = verify_archive(archive_path)
    result = {**metadata, "certificate": {"joint": joint, "sequential": sequential},
              "exact_archive": str(archive_path), "verification": verification,
              "peak_resident_bytes": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
                                     * (1 if sys.platform == "darwin" else 1024),
              "elapsed_seconds": round(time.monotonic() - started, 3)}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"span": args.span, "eta": str(eta), "rho": str(rho),
                      "joint_interval": [joint["joint_lower"], joint["joint_upper"]],
                      "sequential_cost": sequential["joint_upper"], "adaptation_gain": float(cost_gain),
                      "numerical_seconds": result["numerical_seconds"],
                      "elapsed_seconds": result["elapsed_seconds"], "all_six_trials_reloaded": True}), flush=True)


if __name__ == "__main__":
    main()
