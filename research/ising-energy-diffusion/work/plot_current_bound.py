# /// script
# dependencies = ["matplotlib>=3.9", "numpy>=2.0"]
# ///
"""Plot exact positive-frequency bounds and illustrative spectral completions."""

from fractions import Fraction
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    unit = Path(__file__).resolve().parent.parent
    data = json.loads((unit / "work/current-moment.json").read_text())
    beta = np.array([float(Fraction(value)) for value in data["lanczos_beta_exact"]])
    mass = float(Fraction(data["moment"][0]["moment_exact"]) / Fraction(data["chi"]))
    assert len(beta) % 2 == 0
    z = np.geomspace(0.001, 10, 600)

    def response(coefficients: np.ndarray, tail: np.ndarray) -> np.ndarray:
        result = tail.copy()
        for coefficient in coefficients[::-1]:
            result = 1 / (z + coefficient * result)
        return mass * result

    lower = response(beta[:-1], 1 / z)
    upper = response(beta, 1 / z)
    assert np.all(lower <= upper)
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
    fig, ax = plt.subplots(figsize=(8.5, 5.4), layout="constrained")
    ax.fill_between(z, lower, upper, color="#cbd5e1", alpha=0.7, label=f"Rigorous bound from {len(beta)} exact coefficients")
    ax.loglog(z, lower, color="#475569", linewidth=1)
    ax.loglog(z, upper, color="#475569", linewidth=1)
    ratio = np.prod(beta[1::2] / beta[0::2])
    for target, color in ((0.2, "#7c3aed"), (1.447, "#d97706"), (5.0, "#047857")):
        tail_coupling = mass * ratio / target
        tail = 2 / (z + np.sqrt(z * z + 4 * tail_coupling * tail_coupling))
        value = response(beta, tail)
        assert np.all(value >= lower * (1 - 1e-12))
        assert np.all(value <= upper * (1 + 1e-12))
        ax.loglog(z, value, color=color, linewidth=2, label=f"Synthetic tail: zero-frequency response {target:g}")
    ax.set(xlabel="Laplace frequency z", ylabel="Current resolvent divided by susceptibility",
           title="The same 28 exact coefficients allow different low-frequency limits",
           xlim=(z[0], z[-1]), ylim=(0.001, 1000))
    ax.grid(alpha=0.18, which="major")
    ax.legend(loc="upper right", fontsize=9, framealpha=0.96)
    fig.supxlabel("Synthetic tails illustrate missing information; they are not predictions for the Ising chain.", fontsize=9)
    destination = unit / "output/current-bound.png"
    destination.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(destination, dpi=180)
    print(destination)


if __name__ == "__main__":
    main()
