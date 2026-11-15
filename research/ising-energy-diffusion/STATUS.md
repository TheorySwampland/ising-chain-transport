# Research status

Updated 2026-11-15. The entry was read in full and the exploration is active. The specified diffusion proposition remains unresolved; no proof or counterexample has been obtained.

## Current result

Read [the report](output/report.md) for the integrated result and [the exact reduction](work/memory-kernel.md) for the main analytic route. Diffusion is equivalent to a finite positive limit of the projected current resolvent $M(k,k^2z)$ for every $z>0$. Momentum is a bounded perturbation in a common Pauli-word Hilbert space, but scalar zero-momentum decay does not control its effect on the bath.

The [moment note](work/current-moment.md) supplies 28 exact Lanczos coefficients, positive-frequency bounds, and a proof that finite prefixes alone cannot determine the zero-frequency response. The [obstruction note](work/obstruction.md) records current identities and the existing all-finite-range conserved-charge exclusion. The [literature note](work/literature.md) records relevant methods, assumptions, and primary sources.

The next analytic batch established explicit [energy-pair and factorization obstructions](work/resonance-criterion.md) and [reflection-odd triple-energy Weyl sequences](work/slow-sector.md). These rule out a gap in the orthogonal bath and the particular bounded-factorization/uniform-LAP proof strategy. The [Gaussian example](work/gaussian-current-counterexample.md) shows that even Gaussian current decay at zero momentum cannot replace bath-perturbation control. The [transport-criterion note](work/transport-criterion-literature.md) supplies an alternative scalar multitime sufficient condition, distinguishes the remaining Mourre route, and proves an exact local conserving-noise obstruction.

The [curvature Ward identity](work/curvature-ward.md) now identifies the precise quadratic cancellation: $\mathcal C_2=M_0^2/\eta-\widehat J_2/(2\chi)$. The [curvature certificate](work/curvature-certificate.md) proves positivity of the combined coefficient at $\eta=3$ and $10$ using exact full-generator residuals. Its low-frequency enclosures are too broad to determine a trend; do not treat the stable trial values as a convergence certificate.

The [multipacket coupling note](work/multipacket-coupling.md) proves an exact cubic momentum factor at every fixed current–three-energy Krylov order, computes a nonzero first-derivative contact vertex, and gives a gradient-factored pair self-energy. These are static or algebraic identities. Propagation, uniform control over all Krylov orders, and the current-gauge conversion remain dynamical gaps.

## Continuation

* On resumption, read [ENTRY.md](ENTRY.md) in full as required, then this status and the analytic reduction.
* Prioritize the Ward cancellation $\eta\widehat J_2/(2\chi)\to D^2$ if $M_0\to D$, together with the uniform remainder or even-resolvent resummation specified in [curvature-ward.md](work/curvature-ward.md). Quadratic control alone does not establish diffusion.
* Retain both the two-$V_1$ insertion and the one-$V_2$ cosine term. The high-frequency leading term is positive $c^2/\eta^3$ only after their cancellation.
* Use the exact pair gradient factors and cubic contact selection rule to investigate a larger slow-sector projection. Do not assign independent diffusive packet propagation or a long-time exponent from these static vertices.
* Do not reuse the bounded-factorization/uniform full-bath LAP strategy: the energy-pair calculation disproves its hypotheses. A current-specific estimate or a genuine Mourre/conjugate-operator argument is a different route and remains open.
* Retain the distinction between zero-momentum Green–Kubo convergence and the full joint limit. The former alone is insufficient.
* Treat all spectral-density, mixing, and Lanczos-tail assumptions as unproved until derived for this Hamiltonian.
* Do not repeat finite-charge searches: the cited theorem already covers every fixed finite range. Extend moments only if they discriminate a specific new analytic hypothesis.
* Strictly local, trace-stationary, exactly energy-conserving Lindblad noise is unavailable for this Hamiltonian under the proved periodic assumptions. A different regularization needs its own conservation and limit argument.

## Execution

Exact moment generation through order 56, finite-frequency rational bounds, the independent eight-site low-order matrix check, and the support-six modular rank calculation have completed. Exact pair and triple Pauli checks passed. The new curvature calculation completed at support five, seven, and eight, with exact rational residual enclosures and a passing finite-momentum check. The three-energy contact polynomial passed its exact coefficient and symmetry checks. Reproduction commands are in the corresponding notes. No background research computation remains running at this checkpoint.
