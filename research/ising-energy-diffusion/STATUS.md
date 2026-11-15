# Research status

Updated 2026-11-15. The exploration is active. The specified diffusion proposition remains unresolved; no proof or counterexample has been obtained. The integrated result is in [the report](output/report.md).

## Current result

* The [exact memory reduction](work/memory-kernel.md) makes the target equivalent to $M(k,k^2z)\to D\in(0,\infty)$ for every $z>0$. The [Ward identity](work/curvature-ward.md) identifies the quadratic cancellation $\mathcal C_2=M_0^2/\eta-\widehat J_2/(2\chi)$ and specifies a sufficient uniform higher-order remainder bound.
* [Finite-frequency certificates](work/curvature-certificate.md) prove positivity of the combined curvature at $\eta=3$ and $10$. Near zero, the certified intervals are too broad; stable trial values are not convergence evidence. [Exact current moments](work/current-moment.md) provide 28 Lanczos coefficients but cannot determine the zero-frequency response from a finite prefix.
* [Slow energy products](work/resonance-criterion.md) rule out a bath gap and the proposed bounded-factorization/uniform-LAP proof strategy. [Triple packets](work/slow-sector.md) leave this obstruction in the current's reflection sector. [Static coupling](work/multipacket-coupling.md) has an exact cubic momentum factor, but no dynamical decay exponent follows from it.
* [Odd-source control](work/pair-source-control.md) bounds the overlap of the full evolved symmetric current with smooth pair packets by $O(L^{-1})$ at every time. The physical center-motion vertex produces an even source outside this bound. [Passivity](work/pair-energy-bound.md) controls the pair response in an intrinsic dissipation metric, but ordinary control still needs improved coercivity or endpoint suppression.
* [Cluster propagation](work/cluster-propagation.md) is controlled by locality only on the scale $\eta L$, not the needed scale $\eta L^2$. Independent packet diffusion cannot be assumed. The [exact gauge identity](work/pair-energy-bound.md) gives a uniform $O(k^2)$ density-correlation difference and an explicit $O(\eta)$ zero-momentum Abel-response difference.
* The [Drude criterion](work/drude-criterion.md) proves that the target requires zero invariant current weight, without a Green–Kubo assumption. An explicit [local corrector](work/local-current-corrector.md) certifies $w_0<0.2655927718460583$; the support-ten primitive and support-eleven residual are saved. This finite bound does not prove $w_0=0$ or diffusion.

## Continuation

* On resumption, read [ENTRY.md](ENTRY.md) in full, then this status and the relevant route note.
* For the main pair route, target the reflection-even source produced by physical center motion. Preserve the Ward subtraction and both momentum vertices; establish propagation or dissipation-metric endpoint control beyond the locality time scale.
* A complementary route is an explicit all-support current-corrector construction. Residual convergence would prove zero invariant current weight; the stronger scale bounds stated in the corrector note would bound the Abel response. Finite numerical improvement is not such a construction.
* Keep the required joint limit separate from zero-momentum Green–Kubo convergence, a zero-atom theorem, and finite-order spatial moments. Each is weaker than the target.
* Do not repeat finite-charge searches: the existing theorem covers every fixed finite range. The focused [source search](work/drude-criterion.md) found no applicable quasilocal or susceptibility-Hilbert exclusion. Hokkyo's corrected v3 excludes Ising bonds from its injectivity assumption.
* Do not reuse the disproved full-bath factorization estimate. A genuine Mourre argument uses different assumptions and remains open. Strictly local, trace-stationary, exactly energy-conserving Lindblad noise is excluded under the periodic assumptions in the [transport-criterion note](work/transport-criterion-literature.md).

## Execution

All retained calculations have completed: exact moments, modular local-charge ranks, pair/triple algebra, contact polynomial, finite-frequency curvature, Christoffel current-atom bound, and local-corrector bounds through support ten. The largest primitive was saved and its exact residual verified without rerunning the optimization. Reproduction commands and exact data are linked from each note. No research computation remains running at this checkpoint.
