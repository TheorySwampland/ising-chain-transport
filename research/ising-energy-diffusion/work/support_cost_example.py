"""Exact finite-dimensional check of the half-line local-certificate optimum."""

from fractions import Fraction as F
import json
from pathlib import Path

from translation_charge_family import solve


def chebyshev_u(order, x):
    if order == -1:
        return F(0)
    previous, current = F(0), F(1)
    for _ in range(order):
        previous, current = current, 2 * x * current - previous
    return current


def check(size, eta, beta):
    # K is rectangular: the final exterior row is retained before K* K.
    generator = [[F(beta) if abs(row - column) == 1 else F(0)
                  for column in range(size)] for row in range(size + 1)]
    normal = [[sum(generator[row][a] * generator[row][b] for row in range(size + 1))
               + (eta * eta if a == b else 0)
               for b in range(size)] for a in range(size)]
    unit = lambda index: [F(column == index) for column in range(size)]
    dual = eta * solve(normal, unit(0))[0]
    primal = 1 / eta
    if size >= 2:
        primal -= beta * beta / eta * solve(normal, unit(1))[1]
    x = 1 + eta * eta / (2 * beta * beta)
    odd, even = size // 2, (size + 1) // 2
    predicted_p = (1 - chebyshev_u(odd - 1, x) / chebyshev_u(odd, x)) / eta
    predicted_d = eta / (beta * beta) * chebyshev_u(even - 1, x) / (chebyshev_u(even, x) - chebyshev_u(even - 1, x))
    assert primal == predicted_p and dual == predicted_d and primal > dual > 0
    return {"support_dimension": size, "eta": str(eta), "beta": str(beta),
            "optimal_primal_exact": str(primal), "optimal_dual_exact": str(dual),
            "minimum_gap_exact": str(primal - dual), "exact_normal_equation_check": True}


if __name__ == "__main__":
    result = {"row": [check(size, eta, F(1)) for size in range(1, 11)
                       for eta in (F(1, 2), F(1, 10))],
              "scope": "Abstract bounded half-line model, not the physical Ising generator."}
    destination = Path(__file__).with_name("support-cost-example-check.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"exact_checks": len(result["row"]), "output": str(destination)}))
