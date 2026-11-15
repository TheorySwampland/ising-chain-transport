# 64. Diffusive energy scaling in a fixed tilted-field Ising chain

[Main comparison table](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/hep-th-open-problems-significance-2026-09-28.md#problem-64) · [Research and admission record](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/hep-th-expansion-smatrix-resurgence-thermalization-2026-10-09.md)

Stable problem ID: 64. Reviewed 2026-10-09. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

**Specified proposition.** Let $\mathfrak A$ be the quasilocal spin-$1/2$ algebra on $\mathbb Z$, $\tau$ its infinite-temperature product tracial state, and $X_x,Y_x,Z_x$ the Pauli operators at site $x$. Let $\alpha_t$ be the infinite-volume Heisenberg dynamics of the bounded finite-range interaction

$$
H=\sum_{x\in\mathbb Z}\bigl(Z_xZ_{x+1}+gX_x+hZ_x\bigr),\qquad
 g=\frac75,\quad h=\frac{1809}{2000}.
$$

The displayed sum specifies the interaction and its thermodynamic-limit dynamics; it is not an operator-norm-convergent infinite sum. Set lattice spacing and $\hbar$ equal to one, and fix the symmetric energy density

$$
e_x=Z_xZ_{x+1}+\frac g2(X_x+X_{x+1})+\frac h2(Z_x+Z_{x+1}).
$$

Define

$$
C(x,t)=\tau\bigl(\alpha_t(e_x)e_0\bigr),\quad
\chi=\sum_{x\in\mathbb Z}C(x,0)=1+g^2+h^2,\quad
S(k,t)=\sum_{x\in\mathbb Z}e^{-ikx}C(x,t).
$$

Prove that there exists $D\in(0,\infty)$ such that, for every $\kappa\in\mathbb R$ and every $t>0$,

$$
\lim_{\varepsilon\downarrow0}\frac{S(\varepsilon\kappa,t/\varepsilon^2)}{\chi}
=e^{-D\kappa^2t}.
$$


**Precision A.** The deterministic Hamiltonian, state, energy density, susceptibility, thermodynamic prescription and diffusive scaling are fixed. The conclusion includes finiteness and strict positivity of $D$, without assigning it a conjectured numerical value. The Fourier sum is defined at every finite time by locality and the tracial state's clustering.

**Scope: candidate formalization; subproblem.** A linear-response, infinite-temperature diffusion limit for one isolated quantum spin chain. This is an atlas formalization of the fixed-model diffusion prediction, not a verbatim conjecture from the motivating numerical papers. There is no disorder, reservoir, stochastic noise or Floquet driving in the proposition. It does not assert nonlinear hydrodynamics from arbitrary initial profiles or transport in a general QFT.

**Existing baseline, checked 2026-10-09.** [Žnidarič, arXiv:2505.15521v3, §III.4.2, Eqs. (19)–(20) and Fig. 7](https://arxiv.org/html/2505.15521v3) studies the same Hamiltonian parameters $J=1,h_x=1.4,h_z=0.9045$. Truncated operator propagation, boundary-driven steady states and equilibrium current correlations give consistent numerical diffusion estimates. They do not prove the displayed limit with controlled removal of truncations. [Zanoci–Swingle, arXiv:2012.11601](https://arxiv.org/abs/2012.11601) provides related numerical finite-temperature transport evidence. [Ampelogiannis–Doyon, arXiv:2501.07749v3, §§1–1.1](https://arxiv.org/html/2501.07749v3), [published in 2026](https://link.springer.com/article/10.1007/s10955-026-03658-3), proves diffusion-strength lower bounds for dissipative spin chains; this is neither Hamiltonian energy transport nor a finite heat-kernel scaling limit for the specified model.

[Chalker–Hahn, arXiv:2510.02198v3, §§I, II.1–II.2 and IV.2](https://arxiv.org/html/2510.02198v3) derives a classical master-equation description in a large-local-dimension, weak-coupling random Hamiltonian ensemble. Its many-site diffusion analysis uses scaling arguments and numerical master-equation dynamics. This is an important controlled model calculation, not a proof of the fixed spin-1/2 Hamiltonian limit here.

**Pure theoretical physics: Tier 2, lower.** Establishes normal diffusion from a fixed local, isolated quantum Hamiltonian in a controlled long-time and long-distance limit. It adds transport information beyond static ETH and numerical evidence, excluding a late crossover to anomalous transport within the specified linear-response regime. Its significance for this atlas lies at the quantum-statistical-physics interface; it does not inherit the scope of hydrodynamics in general relativistic QFT.

**Mathematics: Tier 2, upper.** Gives a diffusive scaling theorem with a finite positive coefficient for a deterministic interacting quantum spin chain. This is a substantial mathematical-physics advance beyond locality bounds, finite-time numerics and externally dissipative models. No general transport method or universality theorem is presumed.

**Cross-field contribution.** Connects a finite-range quantum Hamiltonian and its equilibrium correlation function to the heat equation under an explicit scaling limit. The content is dynamical and independent of the eigenstate assertions in [#63](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/problems/63-syk-strong-subsystem-eth.md) or the spectral statistics in [#5](https://github.com/yuriever/theoretical-physics-research-atlas/blob/c239c9dc470205da00724fa3d3b5600855714993/research/problems/05-syk-sine2-universality.md).

**Limits.** The Fourier scaling statement alone does not assert pointwise real-space heat-kernel convergence; that requires additional estimates. Does not determine the numerical value of $D$, prove a Green–Kubo formula without further limit-interchange control, establish convergence of higher correlation functions, or cover finite-temperature and nonlinear transport. A finite lower bound on an integrated current correlation is not a substitute for the stated limit.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, medium confidence. Mathematics: Tier 2 lower–Tier 1 lower, medium confidence.

## Well-posedness and open-status check

**Verdict: PASS for the specified candidate formulation; supported open.** Bounded finite-range interactions define a unique standard quasilocal Heisenberg dynamics. Thus the thermodynamic limit is taken before the hydrodynamic scaling. Lieb–Robinson locality and the product trace give summable spatial tails for $C(x,t)$ at every fixed finite time. The static expression for $\chi$ follows from Pauli orthogonality: the same-site term contributes $1+(g^2+h^2)/2$, the two adjacent terms each contribute $(g^2+h^2)/4$, and all others vanish.

Each $e_x$ has zero tracial mean, so the displayed correlation is already connected. It may have either sign; no classical probability interpretation is imposed. The chosen symmetric density fixes the local energy convention. The limiting Fourier equation specifies diffusive linear-response propagation with the same $D$ at every $\kappa,t$. It is stronger than observing a linear second moment or fitting a finite-time density profile. At $\kappa=0$, conservation gives the susceptibility normalization.

The fixed couplings match the Hamiltonian transport section of Žnidarič's pinned paper, rather than its separate Floquet conventions. Boundary-driven numerical evidence is treated as evidence about the expectation of diffusion, not as a theorem about the closed chain. Similarly, the 2026 dissipative lower-bound theorem uses a mechanism explicitly distinguished from Hamiltonian energy transport in its introduction and does not supply either finiteness of $D$ or the displayed scaling function here. No assumption that “nonintegrable” automatically implies diffusion is inserted into the proposition.

Searches through **2026-10-09** for rigorous quantum Hamiltonian diffusion, the exact tilted-chain parameters and current follow-ups, together with a scope check of the locally cached OpenAI release catalog, located no proof or counterexample for this fixed target. The cited numerics and general hydrodynamic literature support the prediction. This is a bounded openness check, not an exhaustive absence theorem or a proof audit of every related transport result.
