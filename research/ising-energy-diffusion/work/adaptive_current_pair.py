# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Adaptive local trial spaces with exact full-residual current certificates.

The search uses orthonormal reflection-odd Pauli pairs. Selection is heuristic;
every retained interval is certified independently with rational arithmetic.
"""

import argparse
from fractions import Fraction as F
import heapq
import json
from pathlib import Path
import time

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import LinearOperator, cg

from current_moment import SCALE, commutator
from curvature_resolvent import RationalVector, word_at
from local_current_corrector import even_y, reverse
from regularized_current_pair import certify, save_pair


class PairedGenerator:
    def __init__(self):
        self.cache = {}

    def image(self, word):
        if word not in self.cache:
            result = {}
            for target, value in commutator({word: 1}).items():
                reflected = reverse(target)
                if target == reflected:
                    continue
                representative = min(target, reflected)
                signed = value if target < reflected else -value
                result[representative] = result.get(representative, 0) + signed
            self.cache[word] = {w: v for w, v in result.items() if v}
        return self.cache[word]

    def matrix(self, basis):
        output = sorted({target for word in basis for target in self.image(word)})
        lookup = {word: i for i, word in enumerate(output)}
        rows, columns, values = [], [], []
        for column, word in enumerate(basis):
            for target, value in self.image(word).items():
                rows.append(lookup[target])
                columns.append(column)
                values.append(value / SCALE)
        operator = coo_matrix((values, (rows, columns)), shape=(len(output), len(basis))).tocsr()
        return output, operator

    def apply_float(self, vector):
        result = {}
        for word, coefficient in vector.items():
            if not coefficient:
                continue
            for target, value in self.image(word).items():
                result[target] = result.get(target, 0.0) + coefficient * value / SCALE
        return result


def seed(span, parity):
    return sorted(word_at(i) for i in range(3 * 4 ** (span - 1))
                  if even_y(word_at(i)) == parity and word_at(i) < reverse(word_at(i)))


def weight(word):
    total = 0
    while word:
        total += bool(word & 3)
        word >>= 2
    return total


def exact_vector(basis, coefficient):
    # Source in the paired numerical space is j/sqrt(2). Multiplying the
    # resulting trial by sqrt(2) gives original-word coefficients ±x_w.
    denominator = 2 ** 44
    numerator = {}
    for word, value in zip(basis, coefficient):
        integer = int(round(float(value) * denominator))
        if integer:
            numerator[word], numerator[reverse(word)] = integer, -integer
    return RationalVector(numerator, denominator).clean()


def solve_and_expand(generator, basis, previous, eta, rhs, addition, max_span):
    output, operator = generator.matrix(basis)
    n = len(basis)
    diagonal = eta * eta + np.asarray(operator.multiply(operator).sum(axis=0)).ravel()
    normal = LinearOperator((n, n), matvec=lambda x: operator.T @ (operator @ x) + eta * eta * x, dtype=float)
    preconditioner = LinearOperator((n, n), matvec=lambda x: x / diagonal, dtype=float)
    source = np.array([rhs.get(w, 0.0) for w in basis])
    initial = np.array([previous.get(w, 0.0) for w in basis]) if previous else None
    iterations = [0]
    def callback(_):
        iterations[0] += 1
    coefficient, status = cg(normal, source, x0=initial, M=preconditioner,
                              rtol=2e-10, atol=1e-12, maxiter=6000, callback=callback)
    current = dict(zip(basis, coefficient))
    image = dict(zip(output, operator @ coefficient))
    second = generator.apply_float(image)
    # H=eta²-A²; full normal residual is rhs-eta²*x+A²*x.
    gradient = dict(second)
    for word, value in rhs.items():
        gradient[word] = gradient.get(word, 0.0) + value
    for word, value in current.items():
        gradient[word] = gradient.get(word, 0.0) - eta * eta * value
    occupied = set(basis)
    candidates = ((value * value / (1 + weight(word)), word)
                  for word, value in gradient.items()
                  if word not in occupied and (word.bit_length() + 1) // 2 <= max_span)
    # A cheap weight-based preselection limits cache growth. The final ranking
    # uses the exact diagonal of the numerical normal matrix for each candidate.
    shortlist = heapq.nlargest(4 * addition, candidates)
    ranked = []
    for _, word in shortlist:
        norm_squared = sum(value * value for value in generator.image(word).values()) / (SCALE * SCALE)
        ranked.append((gradient[word] ** 2 / (eta * eta + norm_squared), word))
    new_words = [word for _, word in heapq.nlargest(addition, ranked)]
    return coefficient, current, sorted(occupied.union(new_words)), {
        "iterations": iterations[0], "status": int(status), "input_dimension": n,
        "output_dimension": len(output), "maximum_span": max((w.bit_length() + 1) // 2 for w in basis),
        "added": len(new_words), "candidate_count": len(gradient) - len(basis),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--eta", default="0.1")
    parser.add_argument("--seed-span", type=int, default=5)
    parser.add_argument("--stages", type=int, default=8)
    parser.add_argument("--add", type=int, default=1024)
    parser.add_argument("--max-span", type=int, default=20)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("adaptive-current-pair.json"))
    args = parser.parse_args()
    eta = F(args.eta)
    if eta <= 0 or args.seed_span < 2 or args.stages < 1 or args.add < 1:
        parser.error("Positive eta/stages/add and seed span>=2 required")
    generator = PairedGenerator()
    basis_a, basis_b = seed(args.seed_span, True), seed(args.seed_span, False)
    rhs_a = {word: value / SCALE for word, value in generator.image(11).items()}
    rhs_b = {11: -float(eta)}
    previous_a = previous_b = {}
    result = []
    started = time.monotonic()
    best_lower, best_upper = F(), None
    for stage in range(args.stages):
        xa, previous_a, next_a, info_a = solve_and_expand(generator, basis_a, previous_a, float(eta), rhs_a, args.add, args.max_span)
        xb, previous_b, next_b, info_b = solve_and_expand(generator, basis_b, previous_b, float(eta), rhs_b, args.add, args.max_span)
        a, b = exact_vector(basis_a, xa), exact_vector(basis_b, xb)
        row = certify(eta, a, b)
        best_lower = max(best_lower, F(row["lower_exact"]))
        best_upper = F(row["upper_exact"]) if best_upper is None else min(best_upper, F(row["upper_exact"]))
        row.update({"stage": stage, "primal_search": info_a, "dual_search": info_b,
                    "cached_columns": len(generator.cache), "elapsed_seconds": round(time.monotonic() - started, 3),
                    "best_lower_exact": str(best_lower), "best_upper_exact": str(best_upper)})
        result.append(row)
        print(json.dumps({"stage": stage, "eta": str(eta), "lower": row["lower"], "upper": row["upper"],
                          "primal_dimension": len(basis_a), "dual_dimension": len(basis_b),
                          "primal_span": info_a["maximum_span"], "dual_span": info_b["maximum_span"],
                          "cached_columns": len(generator.cache), "elapsed_seconds": row["elapsed_seconds"]}), flush=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "eta": str(eta), "seed_span": args.seed_span, "addition": args.add, "maximum_span_cap": args.max_span,
            "result": result,
            "scope": "Adaptive finite local trial selection with exact full residual bounds; no convergence theorem for the selection heuristic.",
        }, indent=2) + "\n")
        basis_a, basis_b = next_a, next_b
    pair_path = args.output.with_suffix(".npz")
    save_pair(pair_path, eta, a, b)


if __name__ == "__main__":
    main()
