# Joint curve certificate at larger support

Date: 2026-11-15. Scope: one complete support-ten continuation at the existing curve point $(\eta,\rho,\lambda)=(8/27,4/9,1)$. The four numerical trials are warm-started from the saved support-eight joint pair in [the original joint calculation](joint-descendant.md). This batch adds no frequency point, sequential baseline solve, or tensor-rank sweep.

## Result

The exact four-trial certificate tightens the enclosure of the same full-space joint minimum:

| Complete trial support | Certified $J_{\min}(8/27,4/9,1)$ | Exact certificate gap, displayed |
|---|---|---:|
| Eight | $[2.5519001562,\ 4.7123203621]$ | $2.1604202058$ |
| Ten | $[2.9087684946,\ 4.2961038844]$ | $1.3873353897$ |

The displayed intervals are widened from the exact saved outward endpoints. The upper endpoint improves by $0.4162164777$, and the independently chosen dual raises the lower endpoint by $0.3568683384$. Together these reduce the width by $0.7730848161$, or $35.7840\%$. Both selected endpoints improve; global optimality of the finite or infinite trial problem is not asserted.

The primal cost improvement comes from its initial component, while the selected descendant contribution increases:

| Support | Initial primal cost | Weighted descendant primal cost | Joint primal cost |
|---|---:|---:|---:|
| Eight | $4.6393349465$ | $0.07298541554$ | $4.7123203620$ |
| Ten | $4.2024967125$ | $0.09360717185$ | $4.2961038843$ |

The initial decrease $0.4368382340$ outweighs the descendant increase $0.0206217563$. The optimized first source changes: $\|Ca\|^2$ grows from $3.1980590570$ to $4.1104618057$. Therefore the fixed-source remainder responses previously obtained from the span-eight first trial cannot be assigned to this new first trial.

## Observable and support

The source is the physical current $j=(7/5)(YZ-ZY)$, the generator is the full zero-momentum commutator $\delta=i[H,\cdot]$, and the balanced vertex is $C=(T_L-T_R)/2$. The common target is the full-space joint variational minimum of

$$
J(a,b)=\eta\|a\|^2+\frac{\|j-\delta a\|^2}{\eta}
+\eta\rho\|b\|^2+\frac{\eta}{\rho}\|Ca-\delta b\|^2.
$$

The independent dual uses both $x$ and $y$:

$$
D(x,y)=2\langle j,x\rangle-\eta\|x\|^2-\frac{\rho}{\eta}\|y\|^2
-\frac{\|\delta x+Cy\|^2}{\eta}
-\frac{\|\delta y\|^2}{\eta\rho}.
$$

No susceptibility division, finite-momentum memory prefactor, or energy projection is used. All four trials have complete span at most ten in their exact reflection and $Y$-parity sectors. Every commutator retains the exterior support eleven.

## Defect interpretation

The exact certificate writes $J-D$ as four nonnegative contributions. Grouping the first two equations gives

$$
G_{\rm first}=\eta\left\|a+\frac{\delta x+Cy}{\eta}\right\|^2
+\frac{\|j-\delta a-\eta x\|^2}{\eta},
$$

$$
G_{\rm descendant}=\eta\rho\left\|b+\frac{\delta y}{\eta\rho}\right\|^2
+\frac{\eta}{\rho}\left\|Ca-\delta b-\frac{\rho}{\eta}y\right\|^2.
$$

The second group is exactly the selected descendant pair gap for source $Ca$, multiplied by $\eta$, with dual trial $y/\eta$. The first group contains $Cy$ and is therefore a coupled first-equation defect, not the ordinary current-only pair gap. The source $Ca$ changes when $a$ is reoptimized, so descendant-only intervals at the two supports concern different selected sources.

| Support | Coupled first-equation gap | Selected descendant gap | First-equation share of total gap |
|---|---:|---:|---:|
| Eight | $2.0987021694$ | $0.06171803640$ | $97.1432\%$ |
| Ten | $1.3311352039$ | $0.05620018584$ | $95.9491\%$ |

The first-equation block accounts for $99.2863\%$ of the gap reduction and still accounts for most of the remaining width. This supports an initial-side support bottleneck at this selected curve point, with the explicit coupled-block qualification above. It does not demonstrate descendant growth in a small-frequency family.

## Added high-weight coefficient

The exact data split each of the four trials and $Ca$ by support and Pauli weight. The following are squared coefficient norms; the old-support columns refer to the reoptimized support-ten trial, rather than the old support-eight trial.

| Vector | Span $\le8$, weight $\le4$ | Span $\le8$, weight $\ge5$ | Span $9$–$10$, weight $\le4$ | Span $9$–$10$, weight $\ge5$ |
|---|---:|---:|---:|---:|
| $a$ | $1.447703833$ | $0.3494768348$ | $0.0005062414150$ | $0.02744253111$ |
| $b$ | $0.3039158345$ | $0.07739131897$ | $0.0001697007228$ | $0.008186348054$ |
| $x$ | $3.834012878$ | $0.4527071976$ | $0.0003713865082$ | $0.02971769954$ |
| $y$ | $0.004085370676$ | $0.005220379406$ | $0.00001135158498$ | $0.0009924095538$ |
| $Ca$ | $3.436520586$ | $0.6118079889$ | $0.001070298893$ | $0.06106293218$ |

One exact no-solve ablation deletes only span-nine/ten coefficients of Pauli weight at least five from the selected primal pair $(a,b)$, holding every other coefficient fixed. The cost becomes

$$
J_{\rm ablated}\simeq5.264588254960036+0.1258972817490433
\simeq5.390485536709080,
$$

an increase of approximately $1.0943816524$ over the selected full pair. These additional high-weight coefficients therefore help this selected pair's cost. This is a conditional coefficient deletion, not a lower bound for an ansatz in which the remaining coefficients are reoptimized. The vertex $C$ preserves Pauli weight and span, so the new high-weight source component also lies outside the previously controlled weight-at-most-four channel; its nonzero norm alone is not a response estimate.

## Resource and certificate

The support-eight result retained only $9.16$ MB of sparse matrices. Its basis growth predicted a manageable complete support-ten calculation. The actual six CSR maps occupy $175781956$ bytes and were assembled in $34.254$ seconds. The joint primal and independent dual solves converged in $615$ and $837$ iterations, taking $7.854$ and $10.262$ seconds, respectively. The final floating relative normal residuals are below $1.97\times10^{-11}$; mass-scaled coercivity bounds the associated floating quadratic error estimates by $1.87\times10^{-19}$ and $5.11\times10^{-21}$. These are numerical solve diagnostics, separate from the exact global enclosure.

After the two solves, the actual Pauli coefficients are rounded to $44$ dyadic bits. Numerical matrices and basis dictionaries are released before exact certification. The unchanged exact backend evaluates all four full-support defects, verifies the gap identity, saves all four rational trials, and reproduces the certificate from the saved archive.

The complete trial dimensions are $(195841,197631,196352,196608)$ for $(a,b,x,y)$; the output dimensions listed by the same sector labels are $(784641,788735,785664,786688)$. All four exact trials passed archive readback, including the complete exterior support eleven. The single-thread run, including the exact ablation and readback, took $101.109$ seconds and peaked at $2601353216$ resident bytes, approximately $2.60$ GB. No fallback support or tensor calculation was needed, and no process remains active.

The subsequent [known-channel response comparison](known-local-source-isolation.md) removes the same full local/relative-current space from both first trials and uses response support ten for both. It proves that the remaining response is larger for the span-ten first trial, despite the joint cost improvement here. That ordering concerns the complete changed sources and is not an attribution to their high-weight coefficients alone.

## Artifact and reproduction

The focused wrapper is [joint_support_solver.py](joint_support_solver.py). It reuses the existing full exterior sparse action, symmetry bases, CG routine, and exact joint certificate without modifying them. The selected result is saved in [joint-support-span-ten-curve.json](joint-support-span-ten-curve.json), with the [numerical trial](joint-support-span-ten-curve.npz) and [exact four-trial archive](joint-support-span-ten-curve-trial.json.gz). The result also retains the old exact certificate, the seed archive fingerprint, exact coefficient profiles by span and Pauli weight, and the single selected-coefficient ablation.

The compact [joint-support-summary.json](joint-support-summary.json) records exact endpoint gains, the gap and cost decomposition, artifact fingerprints, and readback status.

From the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/joint_support_solver.py \
  --output research/ising-energy-diffusion/work/joint-support-span-ten-curve.json
```

The summary can be regenerated without another solve or certificate contraction:

```sh
uv run research/ising-energy-diffusion/work/joint_support_solver.py \
  --summarize-existing research/ising-energy-diffusion/work/joint-support-span-ten-curve.json
```
