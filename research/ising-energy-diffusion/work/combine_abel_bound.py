"""Combine exact moment enclosures with sharp primal corrector upper bounds."""

from fractions import Fraction as F
import json
from math import nextafter
from pathlib import Path


def main():
    work = Path(__file__).parent
    moment = json.loads((work / "current-moment.json").read_text())
    corrector = []
    for name in ("local-current-corrector.json", "local-current-corrector-large.json"):
        corrector.extend(json.loads((work / name).read_text())["result"])
    prefactor = F(moment["g"]) ** 2 / F(moment["chi"])
    result = []
    for row in moment["abel_current_integral_over_chi_bound"]:
        eta = F(row["z"])
        candidate = [(prefactor * (eta * F(a["primitive_norm_squared_exact"])
                                  + F(a["residual_norm_squared_exact"]) / eta), a["span"])
                     for a in corrector]
        primal, span = min(candidate)
        lower = F(row["lower_exact"])
        upper = min(primal, F(row["upper_exact"]))
        assert lower <= upper
        result.append({"eta": str(eta), "lower_exact": str(lower), "upper_exact": str(upper),
                       "lower": nextafter(float(lower), float("-inf")),
                       "upper": nextafter(float(upper), float("inf")),
                       "primal_upper_exact": str(primal), "primal_span": span,
                       "improved_by_corrector": primal < F(row["upper_exact"])})
    (work / "corrector-abel-bound.json").write_text(json.dumps({
        "scope": "Exact positive-frequency symmetric-current bounds; no zero-frequency limit inferred.",
        "result": result,
    }, indent=2) + "\n")
    print(json.dumps([{k: row[k] for k in ("eta", "lower", "upper", "primal_span", "improved_by_corrector")}
                      for row in result], indent=2))


if __name__ == "__main__":
    main()
