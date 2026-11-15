# Response of the completed-channel remainder

Date: 2026-11-15. Status: exact fixed-source Abel enclosures from complete support-eight response trials. The two first correctors are the saved joint trials at the unit and curve points; neither is changed. This calculation isolates the remaining source after the exact infinite-channel projection in [the projection note](relative-current-projection.md). It does not identify either selected first corrector with the canonical infinite-volume corrector or establish a small-frequency law.

## Result

Set $z=Ca$, $C=(T_L-T_R)/2$, and retain the physical current normalization $j=(7/5)(YZ-ZY)$. Let $\Pi_{\mathrm{all}}$ project onto the closed span of all contact-completed relative currents $D_r$, $r\ge0$, and let $P_v$ project onto $v=XY+YX$. The primary source is

$$
w=(I-\Pi_{\mathrm{all}}-P_v)z.
$$

The same two sparse response operators also give the optional comparison source $u=(I-\Pi_{\mathrm{all}})z=w+\beta v$, where $\beta=\langle v,z\rangle/2$. The following displayed intervals are widened from the exact outward bounds saved in the data. All quantities are $\eta m_f(\rho)$; there is no susceptibility division.

The source $w$ is the remainder after these specified projections. The new [local inverse](local-source-inverse.md) controls an additional finite block containing $ZYZ$, part of which can still lie in $w$. Thus this fixed-source calculation is not a claim that every component of $w$ remains analytically uncontrolled.

| Fixed joint first trial | $(\eta,\rho)$ | Final remainder $w$ | Channel complement $u$, retaining $v$ |
|---|---|---|---|
| Unit point, span eight | $(1,1)$ | $[0.0307544195074011,\ 0.0328112435088977]$ | $[0.0586109979739620,\ 0.0610275043543840]$ |
| Curve point, span eight | $(8/27,4/9)$ | $[0.0308968976085820,\ 0.0555871429080468]$ | $[0.0404458074445286,\ 0.0664751538099922]$ |

The curve point lies on $\eta=\rho^{3/2}$. Its remainder interval is broader despite a well-resolved numerical normal equation. Exact endpoint gaps are approximately $0.0020568240$ at the unit point and $0.0246902453$ at the curve point. These are full-source certificate gaps for finite response trials, rather than solver residual estimates.

## Infinite source oracle

The completed projection has the exact representation

$$
\Pi_{\mathrm{all}}z=\sum_{i=0}^{3}c_iD_i+\sum_{r=4}^{\infty}\alpha_{r-4}D_r,
\qquad
\alpha_{N+n}=(-q)^n\alpha_N,
\quad q=\frac{\sqrt\chi-1}{\sqrt\chi+1}.
$$

The coefficients, including the infinite tail, belong to $\mathbb Q(\sqrt\chi)$, where $\chi=15112481/4000000$. For a finite test vector $t$ of span $S$ the exact oracle is

$$
\langle w,t\rangle=\langle z,t\rangle
-\sum_{i=0}^{3}c_i\langle D_i,t\rangle
-\sum_{r=4}^{S-1}\alpha_{r-4}\langle D_r,t\rangle
-\beta\langle v,t\rangle.
$$

All four contact vectors are always included. The span cutoff applies only to the separated tail: $D_r$ has minimum span $r+1$ for $r\ge4$, whereas a contact such as $D_1$ already has a one-site $Y$ component. The full source norm is

$$
\|w\|^2=\|z\|^2-\|\Pi_{\mathrm{all}}z\|^2-2\beta^2.
$$

Support-eight response trials have derivatives through span nine, so their numerical right sides require the coefficient at $r=8$, beyond the original span-eight overlap sequence. The source norm outside the span-nine right-side restriction is strictly positive: approximately $1.0235723\times10^{-9}$ at the unit point and $5.3154221\times10^{-8}$ at the curve point. These contributions remain in every exact residual norm. The finite right side is an oracle restriction, not a replacement source.

The focused oracle check verifies exact orthogonality to $v$, all four contact vectors, and separated currents through the geometric-tail region, including $D_{10}$. It also checks the exact norm of the finite oracle restriction against the full norm. The completed projection itself is reused from the prior exact rank-four Schur calculation; no finite Gram cutoff is introduced.

## Response trial and certificate

For each source, the primal trial $b$ is reflection even with even $Y$ parity, and the independent dual trial $y$ is reflection even with odd $Y$ parity. Their complete support-eight dimensions are $12543$ and $12288$. Both derivative maps retain every exterior row at support nine, of dimensions $49216$ and $49727$, respectively. No energy projection is imposed.

Writing $A$ and $B$ for these two derivative maps, the numerical equations are

$$
(\rho^2 I+A^{\mathsf T}A)b=A^{\mathsf T}s_9,
\qquad
(\rho^2 I+B^{\mathsf T}B)y=\rho s_8,
$$

where $s_R$ denotes the finite oracle coordinate vector. This only differentiates the finite trials; $\delta w$ is never required. Jacobi-preconditioned CG solves mass-scaled normal operators bounded below by $I$. Final floating relative residuals are below $1.98\times10^{-11}$; the largest floating quadratic error estimate in the mass-scaled objective is $5.23\times10^{-19}$. These diagnostics are separate from the exact response certificate.

After rounding the actual Pauli coefficients to $44$ dyadic bits, the exact backend evaluates

$$
P=\rho\|b\|^2+\frac{\|w\|^2-2\langle w,\delta b\rangle+\|\delta b\|^2}{\rho},
\qquad
D=2\langle w,y\rangle-\rho\|y\|^2-\frac{\|\delta y\|^2}{\rho}.
$$

It checks the identity

$$
P-D=\frac{\|w-\delta b-\rho y\|^2+\|\delta y+\rho b\|^2}{\rho}.
$$

The first defect is nonlocal. Its norm uses the full source norm and finite oracle overlaps, while the second defect is a finite vector with its full exterior support. All arithmetic in the resulting certificate is exact in $\mathbb Q(\sqrt\chi)$, with rational outward display intervals.

## Pauli-weight content

Every $D_r$ has Pauli weight at most four, including the entire separated tail; $v$ has weight two. Thus the coefficients of $w$ at weight at least five are exactly those of the original finite source $Ca$. The split is an exact static statement.

| Point | $\|Ca\|^2$ | Weight $\ge5$ norm squared, unchanged in $w$ | $\|w\|^2$ | Weight $\le4$ norm squared in $w$ | Weight $\ge5$ fraction in $w$ |
|---|---:|---:|---:|---:|---:|
| Unit | $0.9830495120$ | $0.03132516417$ | $0.4448485152$ | $0.4135233510$ | $7.04176\%$ |
| Curve | $3.1980590570$ | $0.3077489246$ | $1.9159155363$ | $1.6081666117$ | $16.06276\%$ |

The saved data contain the exact rational contribution of every weight in $Ca$, the exact radical low-weight remainder norm, and the unchanged high-weight norm. Most of the static remainder norm is still in weight at most four. Pauli-weight sectors are not asserted to be invariant under the generator, so these norm fractions do not decompose the Abel response.

## Comparison scope

The contact inverse in [the local source note](local-source-inverse.md) gives the sharper component bound

$$
\eta m_{\beta v}(\rho)\le\eta\rho\beta^2N_v,
\qquad
N_v=\frac{594931438135361}{1810305073382400}.
$$

Combining this with the existing completed-channel primitive bound and the newly certified $w$ response still requires a positive-kernel triangle. Alternatively, combine the completed channel with the directly certified $u$ response. Neither triangle improves the retained direct $Ca$ certificate at these two points. The exact scalar comparisons are in [the summary](relative-remainder-summary.json). Static orthogonality does not permit adding these component responses, and the difference between the $u$ and $w$ bounds is not itself a contact response certificate.

The calculation provides finite-point response control for the actual completed orthogonal remainder of two saved selected first trials. It neither controls a family as $\rho\downarrow0$ nor proves that high Pauli weight is the only remaining obstruction.

## Artifact and reproduction

The implementation is [relative_remainder_solver.py](relative_remainder_solver.py), using [relative_remainder_certificate.py](relative_remainder_certificate.py). Its inputs are the existing projection record, contact archive, and fixed first-trial archive; each is fingerprinted. Every response archive additionally contains the fixed first trial, finite source, contact vectors, exact projection coefficients and geometric rule, exact source norm, and both rational response trials. Reconstructing the oracle from this self-contained record reproduces every exact certificate after reload.

* Unit point: [result](relative-remainder-unit.json), [numerical trial](relative-remainder-unit.npz), [exact trial and oracle](relative-remainder-unit-trial.json.gz).
* Curve point: [result](relative-remainder-curve.json), [numerical trial](relative-remainder-curve.npz), [exact trial and oracle](relative-remainder-curve-trial.json.gz).
* [Two-case index and component comparison](relative-remainder-summary.json).

All four source-response pairs passed exact archive readback. The two sequential cases took $4.254$ and $4.610$ seconds, including assembly, both source variants, certification, and readback, with peak resident memory below $271$ MB and one BLAS thread. No additional support, frequency, or first-corrector optimization was performed.

From the repository root, either case is reproduced by replacing `<case>` with `unit` or `curve`:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/relative_remainder_solver.py \
  --case <case> --include-reduced \
  --output research/ising-energy-diffusion/work/relative-remainder-<case>.json
```

The scalar-only summary can be regenerated without another solve:

```sh
uv run research/ising-energy-diffusion/work/relative_remainder_solver.py --summarize-existing
```

The later [local source extension](local-remainder-response.md) jointly projects out the full relative-current channel and the five controlled local sources, including $YYY$. It uses the same first trials and preserves these earlier source definitions and archives. The enlarged source has a provably smaller response at the unit point; at the curve point the two certified intervals overlap.
