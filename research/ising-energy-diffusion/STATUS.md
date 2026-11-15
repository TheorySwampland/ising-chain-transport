# Research status

Updated 2026-11-15. The entry was read in full and the exploration is active. The specified diffusion proposition remains unresolved; no proof or counterexample has been obtained.

## Current result

Read [the report](output/report.md) for the integrated result and [the exact reduction](work/memory-kernel.md) for the main analytic route. Diffusion is equivalent to a finite positive limit of the projected current resolvent $M(k,k^2z)$ for every $z>0$. Momentum is a bounded perturbation in a common Pauli-word Hilbert space, but no uniform low-frequency estimate has been proved.

The [moment note](work/current-moment.md) supplies 28 exact Lanczos coefficients, positive-frequency bounds, and a proof that finite prefixes alone cannot determine the zero-frequency response. The [obstruction note](work/obstruction.md) records current identities and the existing all-finite-range conserved-charge exclusion. The [literature note](work/literature.md) records relevant methods, assumptions, and primary sources.

## Continuation

* On resumption, read [ENTRY.md](ENTRY.md) in full as required, then this status and the analytic reduction.
* Prioritize a limiting-absorption or weighted-resolvent estimate for the orthogonal operator sector under the explicit bounded momentum perturbation. Its scale must include frequency of order $k^2$.
* Retain the distinction between zero-momentum Green–Kubo convergence and the full joint limit. The former alone is insufficient.
* Treat all spectral-density, mixing, and Lanczos-tail assumptions as unproved until derived for this Hamiltonian.
* Do not repeat finite-charge searches: the cited theorem already covers every fixed finite range. Extend moments only if they discriminate a specific new analytic hypothesis.

## Execution

Exact moment generation through order 56, finite-frequency rational bounds, the independent eight-site low-order matrix check, and the support-six modular rank calculation have completed. Reproduction commands are in the corresponding notes. No background research computation remains running at this checkpoint.
