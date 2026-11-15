# /// script
# dependencies = []
# ///
"""Bound the invariant current component using existing exact spectral moments.

No Hamiltonian moments are generated here.  The exact Christoffel bound is
independently checked against the optimal residual polynomial and the saved
moment functional.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def polynomial_add_scaled(
    target: list[Fraction], source: list[Fraction], scale: Fraction
) -> None:
    target.extend([Fraction(0)] * max(0, len(source) - len(target)))
    for degree, coefficient in enumerate(source):
        target[degree] += scale * coefficient


def main() -> None:
    directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=directory / "current-moment.json")
    parser.add_argument("--output", type=Path, default=directory / "drude-criterion.json")
    parser.add_argument("--max-pair", type=int)
    args = parser.parse_args()

    input_bytes = args.input.read_bytes()
    data = json.loads(input_bytes)
    beta = [Fraction(value) for value in data["lanczos_beta_exact"]]
    pair_count = len(beta) // 2 if args.max_pair is None else args.max_pair
    if not 1 <= pair_count <= len(beta) // 2:
        raise ValueError("max-pair must be positive and supported by the input coefficients")
    beta = beta[: 2 * pair_count]
    if any(value <= 0 for value in beta):
        raise ValueError("Lanczos squared coefficients must be positive")

    moment = {
        item["power"]: Fraction(item["moment_exact"]) for item in data["moment"]
    }
    current_norm_squared = moment[0]
    chi = Fraction(data["chi"])
    normalized_moment = {
        order: value / current_norm_squared for order, value in moment.items()
    }
    for order in range(4 * pair_count + 1):
        if order % 2:
            normalized_moment[order] = Fraction(0)
        elif order not in normalized_moment:
            raise ValueError(f"Input lacks exact moment of order {order}")

    rows = []
    kernel = Fraction(1)
    even_value_squared = Fraction(1)
    for index in range(pair_count):
        even_value_squared *= beta[2 * index] / beta[2 * index + 1]
        kernel += even_value_squared
        upper = 1 / kernel
        rows.append(
            {
                "pair_count": index + 1,
                "lanczos_count": 2 * (index + 1),
                "p_even_at_zero_squared_exact": str(even_value_squared),
                "kernel_at_zero_exact": str(kernel),
                "normalized_atom_upper_exact": str(upper),
                "normalized_atom_upper": float(upper),
                "invariant_current_norm_squared_upper_exact": str(
                    current_norm_squared * upper
                ),
                "invariant_current_over_chi_upper_exact": str(
                    current_norm_squared * upper / chi
                ),
                "invariant_current_over_chi_upper": float(
                    current_norm_squared * upper / chi
                ),
            }
        )

    # Monic polynomials P_(n+1) = x P_n - beta_n P_(n-1), with
    # norm squared h_n = beta_1 ... beta_n for a normalized measure.
    previous = [Fraction(0)]
    current = [Fraction(1)]
    norm_squared = Fraction(1)
    kernel_polynomial = [Fraction(0)]
    for degree in range(2 * pair_count + 1):
        polynomial_add_scaled(
            kernel_polynomial, current, current[0] / norm_squared
        )
        if degree == 2 * pair_count:
            break
        following = [Fraction(0)] + current
        if degree:
            polynomial_add_scaled(following, previous, -beta[degree - 1])
        previous, current = current, following
        norm_squared *= beta[degree]

    assert kernel_polynomial[0] == kernel
    residual_polynomial = [coefficient / kernel for coefficient in kernel_polynomial]
    assert residual_polynomial[0] == 1

    # Evaluate the residual norm using the original exact moments, rather
    # than the product formula used to compute the bound.
    residual_norm = sum(
        (
            left * right * normalized_moment[i + j]
            for i, left in enumerate(residual_polynomial)
            for j, right in enumerate(residual_polynomial)
        ),
        Fraction(0),
    )
    assert residual_norm == 1 / kernel
    for power in range(1, 2 * pair_count + 1):
        orthogonality = sum(
            (
                coefficient * normalized_moment[degree + power]
                for degree, coefficient in enumerate(residual_polynomial)
            ),
            Fraction(0),
        )
        assert orthogonality == 0

    # q(x) = 1 - x a(x), so the residual is j - L a(L)j.
    corrector_polynomial = [-value for value in residual_polynomial[1:]]
    result = {
        "input_file": args.input.name,
        "input_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "current_norm_squared_exact": str(current_norm_squared),
        "chi_exact": str(chi),
        "bound": rows,
        "optimal_residual_polynomial_ascending_exact": [
            str(value) for value in residual_polynomial
        ],
        "corrector_polynomial_ascending_exact": [
            str(value) for value in corrector_polynomial
        ],
        "verification": {
            "constant_coefficient_is_one": True,
            "moment_evaluation_matches_product_bound": True,
            "all_normal_equations_exactly_zero": True,
            "highest_saved_moment_used": 4 * pair_count,
        },
        "meaning": (
            "Rigorous upper bound on the atom at zero of the normalized infinite-volume "
            "current spectral measure, conditional only on correctness of the saved exact "
            "moments. No zero-atom or diffusion conclusion follows from a finite bound. "
            "The invariant-current-over-chi convention includes no pi or temperature factor."
        ),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "lanczos_count": 2 * pair_count,
                "normalized_atom_upper": rows[-1]["normalized_atom_upper"],
                "invariant_current_over_chi_upper": rows[-1][
                    "invariant_current_over_chi_upper"
                ],
                "verification": "PASS: exact polynomial norm and normal equations",
                "output": str(args.output),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
