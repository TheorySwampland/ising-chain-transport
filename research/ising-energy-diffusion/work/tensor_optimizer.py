# /// script
# dependencies = ["numpy>=2.0", "scipy>=1.14", "torch>=2.5"]
# ///
"""Choose independent complex TT trials for the fixed-q memory certificate.

The floating optimizer contracts only tensor cores and the three raw boundary
branches. Selected cores are saved for separate dyadic exact certification.
The existing exact operator and certificate modules are never altered here.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import gzip
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import minimize
import torch

from tensor_operator import CHI, G, H, PREF, commutator_matrix, anticommutator_z


torch.set_num_threads(1)
torch.set_num_interop_threads(1)
DTYPE = torch.complex128


def tensor(array):
    return torch.as_tensor(np.asarray(array, dtype=np.complex128), dtype=DTYPE)


def tt_inner(left, right):
    environment = torch.ones((1, 1), dtype=DTYPE)
    for acore, bcore in zip(left, right):
        middle = torch.einsum("ab,bsy->asy", environment, bcore)
        environment = torch.einsum("asx,asy->xy", acore.conj(), middle)
    return environment[0, 0]


def coefficient(cores, word):
    environment = torch.ones((1, 1), dtype=DTYPE)
    for site, core in enumerate(cores):
        environment = environment @ core[:, (word >> (2 * site)) & 3, :]
    return environment[0, 0]


class Objective:
    """Autograd objective including exact algebraic fixed-energy projection."""

    def __init__(self, span, t, z):
        self.span = span
        self.t, self.z = F(t), F(z)
        self.eta = float(4 * self.t * self.t * self.z / (1 + self.t * self.t))
        self.phase = complex(float((1 - self.t * self.t) / (1 + self.t * self.t)),
                             float(2 * self.t / (1 + self.t * self.t)))
        self.alpha = 2 * float(G) * (1 - self.phase.conjugate())
        self.chi, self.prefactor = float(CHI), float(PREF)
        self.identity = tensor(np.array([1, 0, 0, 0]).reshape(1, 4, 1))
        self.zcore = tensor(np.array([0, 0, 0, 1]).reshape(1, 4, 1))
        self.anchor_mask = tensor(np.array([0, 1, 1, 1]).reshape(1, 4, 1))
        self.cz = tensor(commutator_matrix(3))
        cz, az = commutator_matrix(3), anticommutator_z()
        w = np.zeros((4, 4, 4, 4), dtype=np.complex128)
        w[0, 0] = w[3, 3] = np.eye(4)
        w[0, 1], w[0, 2] = cz, az
        w[0, 3] = float(G) * commutator_matrix(1) + float(H) * cz
        w[1, 3], w[2, 3] = .5 * az, .5 * cz
        self.mpo = [tensor(w[0:1] if site == 0 else
                           w[:, 3:4] if site == span else w)
                    for site in range(span + 1)]

    def raw_action(self, cores):
        opened = []
        for site, core in enumerate([*cores, self.identity]):
            left, _, right = core.shape
            w = self.mpo[site]
            new_core = torch.einsum("aboi,lir->alobr", w, core)
            opened.append(new_core.reshape(w.shape[0] * left, 4, w.shape[1] * right))
        opened[0] = opened[0] * self.anchor_mask
        # The only shrinking branch has input Z at site zero and Cz at one.
        # Contract it directly, avoiding redundant MPO bonds in this branch.
        reduced = torch.einsum("ab,bsc->asc", cores[0][:, 3, :], cores[1])
        reduced = torch.einsum("oi,lir->lor", self.cz, reduced)
        shifted = [reduced, *cores[2:], self.identity, self.identity]
        first = torch.einsum("oi,lir->lor", self.cz, cores[0])
        exterior = [self.zcore, first, *cores[1:]]
        return [(1, opened), (self.phase, shifted), (self.phase.conjugate(), exterior)]

    def components(self, cores):
        raw = self.raw_action(cores)
        raw_norm = torch.zeros((), dtype=torch.float64)
        for i, (a, left) in enumerate(raw):
            raw_norm = raw_norm + abs(a)**2 * tt_inner(left, left).real
            for b, right in raw[i + 1:]:
                raw_norm = raw_norm + 2 * (complex(a).conjugate() * b * tt_inner(left, right)).real
        raw_source = sum(c * coefficient(v, 11) for c, v in raw)
        energy = coefficient(cores, 15) + float(G) * coefficient(cores, 1) + float(H) * coefficient(cores, 3)
        source = coefficient(cores, 11)
        projected_norm = tt_inner(cores, cores).real - abs(energy)**2 / self.chi
        subtraction = energy * self.alpha / self.chi
        derivative_norm = (raw_norm - 2 * (subtraction.conj() * raw_source).real
                           + abs(subtraction)**2 - abs(self.alpha * source)**2 / self.chi)
        derivative_source = raw_source - subtraction
        primal = self.eta * projected_norm + (1 - 2 * derivative_source.real + derivative_norm) / self.eta
        dual = 2 * source.real - self.eta * projected_norm - derivative_norm / self.eta
        return {"primal": primal, "dual": dual, "projected_norm": projected_norm,
                "derivative_norm": derivative_norm, "source": source,
                "derivative_source": derivative_source}

    def value(self, cores, role):
        values = self.components(cores)
        return values["primal"] if role == "primal" else -values["dual"]


def pack(cores):
    arrays = [core[:, 1:, :] if site == 0 else core for site, core in enumerate(cores)]
    shapes = [array.shape for array in arrays]
    vector = np.concatenate([part.ravel() for array in arrays for part in (array.real, array.imag)])
    return vector, shapes


def unpack(parameters, shapes):
    result, offset = [], 0
    for site, shape in enumerate(shapes):
        size = int(np.prod(shape))
        core = torch.complex(parameters[offset:offset + size].reshape(shape),
                             parameters[offset + size:offset + 2 * size].reshape(shape))
        offset += 2 * size
        if site == 0:
            core = torch.cat((torch.zeros((shape[0], 1, shape[2]), dtype=DTYPE), core), dim=1)
        result.append(core)
    return result


def canonicalize(cores):
    """Left QR gauge followed by a uniform distribution of total amplitude."""
    cores = [np.array(core, dtype=np.complex128, copy=True) for core in cores]
    for site in range(len(cores) - 1):
        core = cores[site][:, 1:, :] if site == 0 else cores[site]
        left, physical, right = core.shape
        q, r = np.linalg.qr(core.reshape(left * physical, right))
        core = q.reshape(left, physical, q.shape[1])
        if site == 0:
            core = np.concatenate((np.zeros((1, 1, core.shape[2]), dtype=complex), core), axis=1)
        cores[site] = core
        cores[site + 1] = np.einsum("ab,bsc->asc", r, cores[site + 1])
    norm = np.linalg.norm(cores[-1])
    if norm:
        factor = norm**(1 / len(cores))
        cores = [core * factor for core in cores]
        cores[-1] /= norm
    return cores


def tt_svd(dense, span, bond):
    """Small-support warmstart only; physical axes are ordered site zero first."""
    array = dense.reshape((3,) + (4,) * (span - 1), order="F")
    left, cores = 1, []
    for site in range(span - 1):
        physical = 3 if site == 0 else 4
        matrix = array.reshape(left * physical, -1)
        u, s, vh = np.linalg.svd(matrix, full_matrices=False)
        retained = min(bond, len(s))
        core = u[:, :retained].reshape(left, physical, retained)
        if site == 0:
            core = np.concatenate((np.zeros((1, 1, retained), dtype=complex), core), axis=1)
        cores.append(core)
        array = (s[:retained, None] * vh[:retained]).reshape((retained,) + (4,) * (span - site - 1))
        left = retained
    cores.append(array.reshape(left, 4, 1))
    return canonicalize(cores)


def archive_seed(path, t, z, bond):
    from joint_memory_certificate import decode_vector, numerical_vector
    with gzip.open(path, "rt") as stream:
        archive = json.load(stream)
    selected = next((entry for entry in archive["trial"] if F(entry["t"]) == F(t) and F(entry["z"]) == F(z)), None)
    if selected is None:
        raise ValueError("Warmstart archive has no entry at the requested t,z")
    span = archive["span"]
    pair = {role: tt_svd(numerical_vector(decode_vector(selected[role]), 3 * 4**(span - 1)), span, bond)
            for role in ("primal", "dual")}
    return pair, selected["certificate"]


def extend_cores(cores, span, bond, seed=331, noise=1e-3):
    """Pad an existing physical trial, opening new channels by a small perturbation."""
    if span < len(cores):
        raise ValueError("Requested support cannot shorten the seed")
    ranks = [1] + [min(bond, 3 * 4**site, 4**(span - site - 1)) for site in range(span - 1)] + [1]
    current_ranks = [1] + [core.shape[2] for core in cores]
    if span == len(cores) and current_ranks == ranks:
        return canonicalize(cores)
    padded = [np.array(core) for core in cores]
    identity = np.array([1, 0, 0, 0], dtype=complex).reshape(1, 4, 1)
    padded.extend(identity.copy() for _ in range(span - len(cores)))
    rng = np.random.default_rng(seed)
    result = []
    for site, core in enumerate(padded):
        array = np.zeros((ranks[site], 4, ranks[site + 1]), dtype=complex)
        if core.shape[0] > ranks[site] or core.shape[2] > ranks[site + 1]:
            raise ValueError("The requested bond must accommodate every seed core")
        array[:core.shape[0], :, :core.shape[2]] = core
        # The seed already has O(1) physical weight; this opens tensor tangent
        # directions without the exponentially small norm of a random product.
        array += noise * (rng.normal(size=array.shape) + 1j*rng.normal(size=array.shape))
        if site == 0:
            array[:, 0, :] = 0
        result.append(array)
    return canonicalize(result)


def scalar_optimize(cores, objective, role):
    with torch.no_grad():
        component = objective.components([tensor(core) for core in cores])
        if role == "primal":
            denominator = objective.eta**2 * component["projected_norm"] + component["derivative_norm"]
            scalar = component["derivative_source"].conj() / denominator
        else:
            denominator = objective.eta * component["projected_norm"] + component["derivative_norm"] / objective.eta
            scalar = component["source"].conj() / denominator
    result = [np.array(core, copy=True) for core in cores]
    result[-1] *= complex(scalar)
    return canonicalize(result)


def optimize(cores, objective, role, rounds, iterations, history, started):
    cores = scalar_optimize(cores, objective, role)
    best_value = float(objective.value([tensor(core) for core in cores], role).detach())
    initial = best_value
    for round_index in range(rounds):
        parameters, shapes = pack(cores)
        best = {"value": best_value, "parameters": parameters.copy()}
        latest = {}
        evaluations, iteration = 0, 0

        def function(x):
            nonlocal evaluations
            parameters = torch.tensor(x, dtype=torch.float64, requires_grad=True)
            value = objective.value(unpack(parameters, shapes), role)
            value.backward()
            result, gradient = float(value.detach()), parameters.grad.detach().numpy().copy()
            evaluations += 1
            if not np.isfinite(result) or not np.all(np.isfinite(gradient)):
                raise FloatingPointError("Nonfinite tensor objective or gradient")
            latest.update(value=result, gradient=float(np.linalg.norm(gradient)))
            if result < best["value"]:
                best.update(value=result, parameters=x.copy())
            return result, gradient

        def callback(_):
            nonlocal iteration
            iteration += 1
            row = {"role": role, "round": round_index + 1, "iteration": iteration,
                   "evaluations": evaluations, "objective": latest["value"],
                   "gradient_norm": latest["gradient"],
                   "elapsed_seconds": round(time.monotonic() - started, 3)}
            history.append(row)
            if iteration % 20 == 0:
                print(json.dumps(row), flush=True)

        before = best_value
        solution = minimize(function, parameters, jac=True, method="L-BFGS-B", callback=callback,
                            options={"maxiter": iterations, "maxls": 30, "maxcor": 20,
                                     "ftol": 1e-13, "gtol": 1e-8})
        parameters = torch.tensor(best["parameters"], dtype=torch.float64)
        cores = canonicalize([core.numpy() for core in unpack(parameters, shapes)])
        best_value = float(objective.value([tensor(core) for core in cores], role).detach())
        print(json.dumps({"role": role, "round_completed": round_index + 1,
                          "objective": best_value, "round_improvement": before - best_value,
                          "status": int(solution.status), "message": str(solution.message),
                          "elapsed_seconds": round(time.monotonic() - started, 3)}), flush=True)
        if before - best_value < 1e-11:
            break
    return cores, {"initial_after_scalar": initial, "final_objective": best_value,
                   "improvement": initial - best_value}


def check_objective(pair, objective):
    """Check the numerical shortcut and autograd on the actual warmstart."""
    from joint_memory_certificate import build_full_operator, rational_kinematics
    sine, cosine, _ = rational_kinematics(objective.t, objective.z)
    operator = build_full_operator(objective.span, sine, cosine)
    records = []
    for role, cores in pair.items():
        torch_cores = [tensor(core) for core in cores]
        vector = np.zeros(3 * 4**(objective.span - 1), dtype=complex)
        for i in range(len(vector)):
            vector[i] = complex(coefficient(torch_cores, 4 * (i // 3) + i % 3 + 1))
        q = np.zeros_like(vector)
        q[3 * (15 >> 2) + (15 & 3) - 1] = 1
        q[0], q[2] = float(G), float(H)
        projected = vector - q * np.vdot(q, vector) / float(CHI)
        derivative = operator @ vector
        source_index = 3 * (11 >> 2) + (11 & 3) - 1
        expected_p = objective.eta * np.vdot(projected, projected).real + (1 - 2 * derivative[source_index].real + np.vdot(derivative, derivative).real) / objective.eta
        expected_d = 2 * projected[source_index].real - objective.eta * np.vdot(projected, projected).real - np.vdot(derivative, derivative).real / objective.eta
        component = objective.components(torch_cores)
        error = max(abs(float(component["primal"]) - expected_p), abs(float(component["dual"]) - expected_d))
        assert error < 5e-11
        x, shapes = pack(cores)
        parameters = torch.tensor(x, dtype=torch.float64, requires_grad=True)
        value = objective.value(unpack(parameters, shapes), role)
        value.backward()
        direction = np.random.default_rng(179).normal(size=x.shape)
        direction /= np.linalg.norm(direction)
        exact = np.dot(parameters.grad.numpy(), direction)
        step = 1e-6
        plus = objective.value(unpack(torch.tensor(x + step * direction), shapes), role)
        minus = objective.value(unpack(torch.tensor(x - step * direction), shapes), role)
        estimated = float((plus - minus) / (2 * step))
        assert abs(exact - estimated) < 2e-7
        records.append({"role": role, "sparse_objective_error": error,
                        "directional_gradient_error": abs(exact - estimated)})
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--span", type=int, default=6)
    parser.add_argument("--bond", type=int, default=2)
    parser.add_argument("--t", default="1/2")
    parser.add_argument("--z", default="1")
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--iterations", type=int, default=80)
    parser.add_argument("--seed-npz", type=Path)
    parser.add_argument("--archive", type=Path, default=Path(__file__).with_name("joint-memory-certificate.trial.json.gz"))
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("tensor-optimizer.json"))
    args = parser.parse_args()
    if args.span < 2 or args.bond < 1 or F(args.z) <= 0 or not F(args.t):
        parser.error("require span>=2, bond>=1, nonzero t, positive z")
    started, history = time.monotonic(), []
    objective = Objective(args.span, F(args.t), F(args.z))
    reference = None
    if args.seed_npz:
        with np.load(args.seed_npz) as archive:
            seed_span = len([key for key in archive if key.startswith("primal_")])
            pair = {role: [archive[f"{role}_{site}"] for site in range(seed_span)] for role in ("primal", "dual")}
    else:
        pair, reference = archive_seed(args.archive, args.t, args.z, args.bond)
    pair = {role: extend_cores(cores, args.span, args.bond, seed=331 + i) for i, (role, cores) in enumerate(pair.items())}
    checks = check_objective(pair, objective) if args.check else []
    result = {}
    for role in ("primal", "dual"):
        pair[role], result[role] = optimize(pair[role], objective, role, args.rounds, args.iterations, history, started)
    final_primal, final_dual = result["primal"]["final_objective"], -result["dual"]["final_objective"]
    npz_path = args.output.with_suffix(".npz")
    np.savez_compressed(npz_path, **{f"{role}_{site}": core for role, cores in pair.items() for site, core in enumerate(cores)})
    metadata = {"t": args.t, "z": args.z, "span": args.span, "bond": args.bond,
                "eta": objective.eta, "final_primal": final_primal, "final_dual": final_dual,
                "memory_lower_numeric": objective.prefactor * max(0, final_dual),
                "memory_upper_numeric": objective.prefactor * final_primal,
                "rounds_requested": args.rounds, "iterations_per_round": args.iterations,
                "seed_npz": str(args.seed_npz) if args.seed_npz else None,
                "seed_archive": str(args.archive) if not args.seed_npz else None,
                "floating_core_archive": str(npz_path), "objective_check": checks,
                "optimization": result, "history": history,
                "full_support_reference": reference,
                "elapsed_seconds": round(time.monotonic() - started, 3),
                "scope": "Floating trial selection only; independent exact core quantization and full-residual certification required."}
    args.output.write_text(json.dumps(metadata, indent=2) + "\n")
    print(json.dumps({key: metadata[key] for key in ("span", "bond", "final_primal", "final_dual", "memory_lower_numeric", "memory_upper_numeric", "elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    main()
