# Research status

Updated 2026-11-15. The entry was read in full and the exploration is active. The specified diffusion proposition remains unresolved; no proof or counterexample has been obtained.

## Current result

Read [the report](output/report.md) for the integrated result and [the exact reduction](work/memory-kernel.md) for the main analytic route. Diffusion is equivalent to a finite positive limit of the projected current resolvent $M(k,k^2z)$ for every $z>0$. Momentum is a bounded perturbation in a common Pauli-word Hilbert space, but scalar zero-momentum decay does not control its effect on the bath.

The [moment note](work/current-moment.md) supplies 28 exact Lanczos coefficients, positive-frequency bounds, and a proof that finite prefixes alone cannot determine the zero-frequency response. The [obstruction note](work/obstruction.md) records current identities and the existing all-finite-range conserved-charge exclusion. The [literature note](work/literature.md) records relevant methods, assumptions, and primary sources.

The next analytic batch established explicit [energy-pair and factorization obstructions](work/resonance-criterion.md) and [reflection-odd triple-energy Weyl sequences](work/slow-sector.md). These rule out a gap in the orthogonal bath and the particular bounded-factorization/uniform-LAP proof strategy. The [Gaussian example](work/gaussian-current-counterexample.md) shows that even Gaussian current decay at zero momentum cannot replace bath-perturbation control. The [transport-criterion note](work/transport-criterion-literature.md) supplies an alternative scalar multitime sufficient condition, distinguishes the remaining Mourre route, and proves an exact local conserving-noise obstruction.

## Continuation

* On resumption, read [ENTRY.md](ENTRY.md) in full as required, then this status and the analytic reduction.
* Prioritize the combined quadratic coefficient in [momentum-curvature.md](work/momentum-curvature.md). The linear scalar term vanishes. Retain both the two-$V_1$ insertion and the one-$V_2$ cosine term; determine their low-frequency behavior and what would control the higher-order remainder.
* Do not reuse the bounded-factorization/uniform full-bath LAP strategy: the energy-pair calculation disproves its hypotheses. A current-specific estimate or a genuine Mourre/conjugate-operator argument is a different route and remains open.
* Retain the distinction between zero-momentum Green–Kubo convergence and the full joint limit. The former alone is insufficient.
* Treat all spectral-density, mixing, and Lanczos-tail assumptions as unproved until derived for this Hamiltonian.
* Do not repeat finite-charge searches: the cited theorem already covers every fixed finite range. Extend moments only if they discriminate a specific new analytic hypothesis.
* Strictly local, trace-stationary, exactly energy-conserving Lindblad noise is unavailable for this Hamiltonian under the proved periodic assumptions. A different regularization needs its own conservation and limit argument.

## Execution

Exact moment generation through order 56, finite-frequency rational bounds, the independent eight-site low-order matrix check, and the support-six modular rank calculation have completed. New exact pair and triple Pauli checks passed and are retained with scripts and rational output. Reproduction commands are in the corresponding notes. No background research computation remains running at this checkpoint.
