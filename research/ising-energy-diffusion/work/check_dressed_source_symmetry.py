# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "sympy"]
# ///
"""Exact finite-matrix identities and numerical illustration of the proved limit."""

from pathlib import Path
import json

import numpy as np
import sympy as sp

names = ["e", "b", "A", "z0", "y", "v0", "v1", "t", "u", "d", "w"]
vec = {name: sp.eye(11)[:, index] for index, name in enumerate(names)}
B, c, s, J, g, a, au, om, od, kap, ku, eta = sp.symbols(
    "B c s J g a au om od kap ku eta", positive=True, real=True
)


def edge(x, y, value):
    """Hermitian edge with operator action x -> value*y."""
    return value * vec[y] * vec[x].T + sp.conjugate(value) * vec[x] * vec[y].T


L0 = (
    edge("e", "y", -sp.I * sp.sqrt(B) * od)
    + edge("b", "y", sp.I * od)
    + edge("A", "v1", sp.I * om)
    + edge("t", "d", sp.I * a)
    + edge("u", "w", sp.I * au)
)
F = edge("e", "y", -sp.I * sp.sqrt(B) * od)
U = vec["u"]
V = (vec["v0"] + vec["v1"]) / sp.sqrt(2)
Vp = (vec["v0"] - vec["v1"]) / sp.sqrt(2)
Cb = g * (U * V.T + V * U.T)
Crest = (
    edge("e", "d", -J)
    + kap * (vec["t"] * Vp.T + Vp * vec["t"].T)
    + edge("w", "z0", ku)
)
C = Crest + Cb
E = vec["e"] + c * sp.sqrt(B) * vec["b"]
chi = 1 + B * c**2
current = J * vec["d"]
Lrest = L0 + s * Crest + (c - 1) * F
Lfull = Lrest + s * Cb
S = sp.diag(1, 1, 1, 1, -1, -1, -1, 1, 1, -1, -1)
R = sp.diag(1, 1, 1, 1, 1, 1, 1, -1, -1, -1, -1)
nplus = vec["z0"] + sp.I * s * ku / au * U
nminus = (
    vec["v0"] - sp.I * kap * s / (a * sp.sqrt(2)) * vec["d"]
    - J * kap * s**2 * c * sp.sqrt(B) / (a * sp.sqrt(2) * od * chi) * vec["y"]
)
tau = sp.I * J * kap * s**2 / (a * sp.sqrt(2) * chi)

identities = {
    "L0_self_adjoint": L0 - L0.H,
    "F_self_adjoint": F - F.H,
    "C_self_adjoint": C - C.H,
    "density_continuity": Lfull * E + s * current,
    "density_norm": (E.H * E)[0] - chi,
    "source_U": C * U - g * V,
    "source_V": C * V - g * U,
    "rest_annihilates_U": Crest * U,
    "rest_annihilates_V": Crest * V,
    "input_gap": L0**2 * U - au**2 * U,
    "current_gap": L0**2 * current - a**2 * current,
    "initial_coefficient": (U.H * L0 * current)[0],
    "even_zero_mode": Lrest * nplus,
    "odd_compressed_zero_mode": Lrest * nminus - tau * E,
    "odd_energy_orthogonality": (E.H * nminus)[0],
}
for label, matrix in [("L0", L0), ("F", F), ("C", C)]:
    identities[f"Y_{label}"] = S * matrix * S + matrix
    sign = -1 if label == "C" else 1
    identities[f"reflection_{label}"] = R * matrix * R - sign * matrix
    sign = 1 if label == "C" else -1
    identities[f"conjugation_{label}"] = sp.conjugate(matrix) - sign * matrix

indices = [names.index(name) for name in ["u", "w", "z0"]]
small = Lrest.extract(indices, indices)
Pexact = (eta * sp.eye(3) - sp.I * small).inv()[0, 0]
identities["dressed_input_formula"] = Pexact - (
    (eta**2 + s**2 * ku**2) / (eta * (eta**2 + au**2 + s**2 * ku**2))
)

checks = {}
for name, expression in identities.items():
    entries = expression if isinstance(expression, sp.MatrixBase) else [expression]
    checks[name] = all(sp.simplify(value) == 0 for value in entries)
assert all(checks.values()), checks

fixed = {
    g: sp.Rational(7, 5),
    B: sp.Rational(7, 5)**2 + sp.Rational(1809, 2000)**2,
    J: sp.sqrt(2) * sp.Rational(7, 5),
    a: 1, au: 1, om: 1, od: 1, kap: 1, ku: 1,
}
rows = []
for svalue in [0.1, 0.03, 0.01]:
    cvalue = np.sqrt(1 - svalue**2 / 4)
    sub = fixed | {s: svalue, c: cvalue}
    bvalue = float(fixed[B])
    energy_perp = (
        cvalue * np.sqrt(bvalue) * np.array(vec["e"], dtype=complex).ravel()
        - np.array(vec["b"], dtype=complex).ravel()
    ) / np.sqrt(1 + bvalue * cvalue**2)
    columns = [energy_perp] + [
        np.array(vec[name], dtype=complex).ravel() for name in names if name not in {"e", "b"}
    ]
    basis = np.column_stack(columns)
    kr = basis.conj().T @ np.array(Lrest.subs(sub), dtype=complex) @ basis
    kf = basis.conj().T @ np.array(Lfull.subs(sub), dtype=complex) @ basis
    jc = basis.conj().T @ np.array(current.subs(sub), dtype=complex).ravel()
    uc = basis.conj().T @ np.array(U, dtype=complex).ravel()
    vc = basis.conj().T @ np.array(V, dtype=complex).ravel()
    for zvalue in [0.7, 1.3, 2.0]:
        etavalue = svalue**2 * zvalue
        rr = np.linalg.inv(etavalue * np.eye(10) - 1j * kr)
        rf = np.linalg.inv(etavalue * np.eye(10) - 1j * kf)
        c0 = float(fixed[J]**2 / 2)
        omega2 = float(fixed[g]**2 / 2)
        p = float(np.real(uc.conj() @ rr @ uc))
        q = float(np.real(vc.conj() @ rr @ vc))
        beta = float(np.imag(vc.conj() @ rr @ jc))
        mr = float(np.real(jc.conj() @ rr @ jc))
        mf = float(np.real(jc.conj() @ rf @ jc))
        update = -svalue**2 * float(fixed[g]**2) * p * beta**2 / (
            1 + svalue**2 * float(fixed[g]**2) * p * q
        )
        assert abs((mf - mr) - update) < 1e-9
        rows.append({
            "s": svalue, "z": zvalue,
            "rest_response": mr, "rest_limit": c0 / zvalue,
            "full_response": mf, "full_limit": c0 * zvalue / (zvalue**2 + omega2),
            "dressed_P": p, "dressed_P_limit": 1 / zvalue,
            "scaled_beta": svalue * beta,
            "scaled_beta_limit": float(fixed[J]) / (2 * zvalue),
            "selected_B": beta**2 / q, "selected_B_limit": c0 / zvalue,
            "contact_update_error": abs((mf - mr) - update),
        })

output = Path(__file__).with_name("dressed-source-symmetry-check.json")
output.write_text(json.dumps({"exact_identity": checks, "numerical_illustration": rows}, indent=2) + "\n")
print(f"{len(checks)} exact identities passed; {len(rows)} finite-matrix illustrations written to {output.name}")
