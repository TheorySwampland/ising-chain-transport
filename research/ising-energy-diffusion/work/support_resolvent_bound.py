# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14"]
# ///
"""Check the exact outward-shell spectrum and finite-section defect identity."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import json
from pathlib import Path

import numpy as np

from joint_memory_certificate import build_full_operator, rational_kinematics


def exact_span_words(span):
    if span == 1:
        return [1, 2, 3]
    return [first + (middle << 2) + (last << (2 * (span - 1)))
            for last in (1, 2, 3)
            for middle in range(4 ** (span - 2))
            for first in (1, 2, 3)]


def shell_check(span, cosine, sine, denominator):
    """Scaled Gaussian-integer matrix; all Gram assertions are exact."""
    assert cosine * cosine + sine * sine == denominator * denominator
    words = exact_span_words(span)
    rows = defaultdict(list)
    for column, word in enumerate(words):
        first, last = word & 3, (word >> (2 * (span - 1))) & 3
        if first in (1, 2):
            coefficient = -2 if first == 1 else 2
            target = ((word ^ 3) << 2) | 3
            rows[target].append((column, coefficient * cosine, -coefficient * sine))
        if last in (1, 2):
            coefficient = -2 if last == 1 else 2
            target = (word ^ (3 << (2 * (span - 1)))) | (3 << (2 * span))
            rows[target].append((column, coefficient * denominator, 0))
    diagonal = [0] * len(words)
    off_diagonal = defaultdict(dict)
    for entries in rows.values():
        assert len(entries) <= 2
        for column, real, imaginary in entries:
            diagonal[column] += real * real + imaginary * imaginary
        if len(entries) == 2:
            (a, ar, ai), (b, br, bi) = entries
            real, imaginary = ar * br + ai * bi, ar * bi - ai * br
            assert b not in off_diagonal[a]
            off_diagonal[a][b] = real, imaginary
            off_diagonal[b][a] = real, -imaginary
    scale = denominator * denominator
    for column, neighbors in off_diagonal.items():
        assert len(neighbors) == 1
        other, (real, imaginary) = next(iter(neighbors.items()))
        assert diagonal[column] == diagonal[other] == 4 * scale
        assert real * real + imaginary * imaginary == 16 * scale * scale
    counts = Counter(value // scale for value in diagonal)
    assert all(value % scale == 0 for value in diagonal)
    assert set(counts) <= {0, 4, 8}
    paired = len(off_diagonal) // 2
    spectrum = {0: counts[0] + paired, 4: counts[4] - 2 * paired, 8: counts[8] + paired}
    expected = ({0: 1, 4: 0, 8: 2} if span == 1 else
                {0: 3, 4: 0, 8: 6} if span == 2 else
                {0: 2 * 4 ** (span - 2), 4: 2 * 4 ** (span - 2), 8: 5 * 4 ** (span - 2)})
    assert spectrum == expected
    return {"span": span, "phase": [cosine, sine, denominator],
            "input_dimension": len(words), "nonzero_output_rows": len(rows),
            "squared_singular_value_multiplicity": spectrum,
            "largest_squared_singular_value_exact": 8}


def finite_section_check(span, t):
    sine, cosine, eta_exact = rational_kinematics(t, F(1))
    eta = float(eta_exact)
    full = build_full_operator(span, sine, cosine)
    size = full.shape[1]
    compressed = full[:size].toarray()
    assert np.linalg.norm(compressed + compressed.conj().T) < 1e-12
    source = np.zeros(size, dtype=complex)
    source[3 * (11 >> 2) + (11 & 3) - 1] = 1
    plus = np.linalg.solve(eta * np.eye(size) - compressed, source)
    minus = np.linalg.solve(eta * np.eye(size) + compressed, source)
    primal, dual = (minus - plus) / 2, (minus + plus) / 2
    da, db = full @ primal, full @ dual
    pad = lambda vector: np.pad(vector, (0, full.shape[0] - size))
    first = pad(source) - da - eta * pad(dual)
    second = db + eta * pad(primal)
    squared = lambda vector: float(np.vdot(vector, vector).real)
    p = eta * squared(primal) + squared(pad(source) - da) / eta
    d = 2 * np.vdot(source, dual).real - eta * squared(dual) - squared(db) / eta
    interior = max(np.linalg.norm(first[:size]), np.linalg.norm(second[:size]))
    boundary_gap = (squared(da[size:]) + squared(db[size:])) / eta
    m_r = np.vdot(source, plus).real
    errors = [abs(p - m_r - squared(da[size:]) / eta),
              abs(m_r - d - squared(db[size:]) / eta), abs(p - d - boundary_gap)]
    assert interior < 1e-11 and max(errors) < 1e-10
    beta = np.sqrt(8.0)
    alpha = np.arcsinh(eta / (4 * beta))
    universal_gap = 4 * beta * beta / eta**3 * np.exp(-2 * alpha * (span - 2))
    assert p - d <= universal_gap
    return {"span": span, "t": str(t), "eta": str(eta_exact),
            "finite_section_response": float(m_r),
            "primal": p, "dual": float(d), "boundary_gap": boundary_gap,
            "interior_defect_norm": float(interior), "maximum_identity_error": max(errors),
            "universal_gap_bound_numeric": float(universal_gap),
            "scope": "Floating check of the algebraic boundary identity; no optimized physical bound is asserted."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--maximum-span", type=int, default=7)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("support-resolvent-bound-check.json"))
    args = parser.parse_args()
    result = {
        "shell": [shell_check(span, *phase)
                  for span in range(1, args.maximum_span + 1)
                  for phase in [(1, 0, 1), (3, 4, 5)]],
        "finite_section": [finite_section_check(span, t)
                           for span in (3, 4) for t in (F(1, 2), F(1, 4))],
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"exact_shell_checks": len(result["shell"]),
                      "finite_section_checks": len(result["finite_section"]),
                      "maximum_identity_error": max(row["maximum_identity_error"] for row in result["finite_section"]),
                      "output": str(args.output)}))


if __name__ == "__main__":
    main()
