"""Exact local witness for the first-letter vertex-kernel obstruction.

Run with uv run research/ising-energy-diffusion/work/vertex_kernel_obstruction.py.
The all-support inequality is proved in vertex-kernel-obstruction.md. This
script contracts its fixed span-three witness using the full commutator.
"""

import json
from pathlib import Path
from collections import defaultdict
from fractions import Fraction

from current_moment import G, H, SCALE, commutator


def word(label: str) -> int:
    return sum("IXYZ".index(letter) << (2 * site)
               for site, letter in enumerate(label))


def label(value: int) -> str:
    result = ""
    while value:
        result += "IXYZ"[value & 3]
        value >>= 2
    return result


def balanced_vertex(operator):
    result = defaultdict(Fraction)
    for w, value in operator.items():
        last = ((w.bit_length() + 1) // 2 - 1) * 2
        if w & 3 in (2, 3):
            result[w ^ 1] -= G * value
        if (w >> last) & 3 in (2, 3):
            result[w ^ (1 << last)] += G * value
    return {w: value for w, value in result.items() if value}


def main() -> None:
    plus = 1 / (1 + (H + 1) ** 2)
    minus = 1 / (1 + (H - 1) ** 2)
    alpha = (plus + minus) / 2
    beta = (plus - minus) / 2
    witness = {
        word("ZY"): 1 - alpha,
        word("ZYZ"): -beta,
        word("Y"): -(H * alpha + beta),
        word("YZ"): -(alpha + H * beta),
    }
    derivative = {w: value / SCALE
                  for w, value in commutator(witness).items()}
    epsilon = (H ** 4 - H ** 2 + 2) / (H ** 4 + 4)
    norm = sum(value * value for value in witness.values())
    derivative_norm = sum(value * value for value in derivative.values())
    assert witness[word("ZY")] == norm == epsilon
    assert all(w & 3 != 1 for w in derivative)
    kappa_square = 4 * G * G * epsilon * epsilon / derivative_norm
    current = {word("YZ"): G, word("ZY"): -G}
    companion = {word("XY"): Fraction(1), word("YX"): Fraction(1)}
    current_derivative = {w: value / SCALE
                          for w, value in commutator(current).items()}
    vertex_companion = balanced_vertex(companion)
    assert current_derivative == {w: 2 * H * v for w, v in vertex_companion.items()}
    result = {
        "g": str(G),
        "h": str(H),
        "restricted_residual_squared_lower_exact": str(epsilon),
        "restricted_residual_squared_lower": float(epsilon),
        "witness": {label(w): str(v) for w, v in witness.items()},
        "full_derivative": {label(w): str(v) for w, v in derivative.items()},
        "witness_norm_squared_exact": str(norm),
        "derivative_norm_squared_exact": str(derivative_norm),
        "derivative_has_no_first_X": True,
        "descendant_norm_lower_when_residual_vanishes_squared_exact": str(kappa_square),
        "descendant_norm_lower_when_residual_vanishes": float(kappa_square) ** 0.5,
        "balanced_kernel_residual_squared_floor_exact": str(2 * G * G),
        "physical_current_derivative": {label(w): str(v) for w, v in current_derivative.items()},
        "balanced_vertex_of_XY_plus_YX": {label(w): str(v) for w, v in vertex_companion.items()},
        "balanced_descendant_norm_lower_at_zero_residual_squared_exact": str(G ** 4 / (2 * H * H)),
        "balanced_descendant_norm_lower_at_zero_residual": float(G ** 4 / (2 * H * H)) ** 0.5,
        "scope": "All-support vertex-kernel residual floors and local dual witnesses; no descendant Abel lower bound or diffusion conclusion.",
    }
    output = Path(__file__).with_name("vertex-kernel-obstruction.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in (
        "restricted_residual_squared_lower",
        "descendant_norm_lower_when_residual_vanishes",
        "derivative_has_no_first_X",
        "balanced_kernel_residual_squared_floor_exact",
        "balanced_descendant_norm_lower_at_zero_residual",
    )}))


if __name__ == "__main__":
    main()
