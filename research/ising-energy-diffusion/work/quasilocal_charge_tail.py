"""Exact scalar envelope for the coefficient-tail theorem; no rank search."""

from fractions import Fraction
import json
from pathlib import Path


def main():
    g = Fraction(7, 5)
    h = Fraction(1809, 2000)
    lam = 1 + g + h
    b = (1 + lam) / g
    d = 1 + b
    e = (1 + lam * d) / h
    f = 2 * (1 + lam * (d + e)) / g
    top = d + e + f
    pruning = 1 + lam * top
    base = max(Fraction(1), 1 / g, (1 + g) / h)
    assert pruning < 512
    assert base == Fraction(1600, 603)
    result = {
        "g": str(g), "h": str(h), "Lambda": str(lam),
        "stage_envelope": {"B_linear": str(b), "D_quadratic": str(d),
                           "E_cubic": str(e), "F_quartic": str(f),
                           "top_quintic": str(top)},
        "pruning_sextic_constant_exact": str(pruning),
        "pruning_sextic_constant": float(pruning),
        "pruning_constant_below_512": True,
        "span_two_base_exact": str(base),
        "scope": "Exact scalar arithmetic for the all-L polynomial envelopes proved in quasilocal-charge-tail.md; no finite-rank or singular-value calculation.",
    }
    destination = Path(__file__).with_name("quasilocal-charge-tail-check.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
