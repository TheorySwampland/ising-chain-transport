"""Exact Pauli check of the energy-pair Weyl sequence and momentum derivative.

Run: uv run research/ising-energy-diffusion/work/check_energy_pair.py
The calculation stays in infinite-volume translation classes and uses only
the standard library. It checks one signed, nonconstant finite coefficient
sequence; it is a convention check for the analytic identities, not a proof
of their all-support versions or a transport calculation.
"""

from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

from current_moment import G, H, PHASE, SCALE, commutator, inner


def add(target, source, coefficient=1):
    for word, value in source.items():
        target[word] += coefficient * value


def product_disjoint(left, right, separation):
    result = defaultdict(Fraction)
    for a, ca in left.items():
        for b, cb in right.items():
            shifted = b << (2 * separation)
            assert not a & shifted
            result[a | shifted] += ca * cb
    return dict(result)


def anchor(word, origin):
    while word and not word & 3:
        word >>= 2
        origin += 1
    return word, origin


def direct_momentum_derivative(operator):
    """Compute L'_0 from phase e^(ik*anchor_shift), using physical couplings.

    If i[H,P] has coefficient c and anchor shift r, then L_k has
    coefficient -i c exp(ikr), whose derivative at zero is r c.
    Only bond terms can change the anchor; onsite terms have zero derivative.
    """
    result = defaultdict(Fraction)
    for word, coefficient in operator.items():
        length = (word.bit_length() + 1) // 2
        for site in range(-1, length):
            shifted = word << 2 if site == -1 else word
            origin = -1 if site == -1 else 0
            position = max(site, 0)
            left = (shifted >> (2 * position)) & 3
            right = (shifted >> (2 * (position + 1))) & 3
            phase = (PHASE[3][left] + PHASE[3][right]) % 4
            if phase & 1:
                target, shift = anchor(shifted ^ (15 << (2 * position)), origin)
                delta_coefficient = (-2 if phase == 1 else 2) * coefficient
                result[target] += shift * delta_coefficient
    return {word: value for word, value in result.items() if value}


def main():
    chi = 1 + G * G + H * H
    q = {15: Fraction(1), 1: G, 3: H}
    f = {4: 1, 5: -2, 6: 0, 7: 3, 8: -1}
    d = {r: f.get(r, 0) - f.get(r + 1, 0) for r in range(3, 9)}
    pair = defaultdict(Fraction)
    for r, coefficient in f.items():
        add(pair, product_disjoint(q, q, r), coefficient)
    pair = {word: value for word, value in pair.items() if value}
    derivative = {word: value / SCALE for word, value in commutator(pair).items()}
    # In j_0 q_r, j_0=-2g Z_{-1}Y_0, so anchoring shifts q_r to r+1.
    j_anchored = {11: -2 * G}  # ZY
    telescoped = defaultdict(Fraction)
    for r, coefficient in d.items():
        add(telescoped, product_disjoint(j_anchored, q, r + 1), coefficient)
        add(telescoped, product_disjoint(q, j_anchored, r), -coefficient)
    telescoped = {word: value for word, value in telescoped.items() if value}
    assert derivative == telescoped
    projection = {word: value for word, value in pair.items()
                  if word & 3 in (1, 2) or (word & 3 == 3 and (word >> 2) & 3 in (1, 2))}
    v1 = direct_momentum_derivative(pair)
    expected_v1 = defaultdict(Fraction)
    for r, coefficient in f.items():
        add(expected_v1, product_disjoint({11: 2 * G}, q, r + 1), coefficient)
    expected_v1 = {word: value for word, value in expected_v1.items() if value}
    assert v1 == expected_v1
    f_norm = sum(value * value for value in f.values())
    d_norm = sum(value * value for value in d.values())
    assert inner(pair, pair) == chi * chi * f_norm
    assert inner(derivative, derivative) == 8 * G * G * chi * d_norm
    assert inner(projection, projection) == G * G * chi * f_norm
    assert inner(v1, v1) == 4 * G * G * chi * f_norm
    assert inner(pair, q) == 0
    result = {
        "status": "PASS",
        "f": f,
        "delta_f": d,
        "f_norm_squared": f_norm,
        "delta_f_norm_squared": d_norm,
        "chi": str(chi),
        "unnormalized_pair_norm_squared": str(inner(pair, pair)),
        "unnormalized_derivative_norm_squared": str(inner(derivative, derivative)),
        "unnormalized_boundary_projection_norm_squared": str(inner(projection, projection)),
        "unnormalized_momentum_derivative_norm_squared": str(inner(v1, v1)),
        "pair_pauli_term_count": len(pair),
        "derivative_pauli_term_count": len(derivative),
        "meaning": "Exact rational convention check of pair norm, telescoping derivative, boundary projection, and direct phase-differentiated L'_0. General proof is in resonance-criterion.md.",
    }
    output = Path(__file__).with_name("energy-pair-check.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
