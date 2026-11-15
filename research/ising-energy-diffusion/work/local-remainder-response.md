# Response after the local source extension

Date: 2026-11-15. Scope: the same two saved span-eight joint first correctors used in [the preceding remainder calculation](relative-remainder-response.md). Only their response trials are optimized. The controlled subspace is enlarged to include the five local sources

$$
F=\operatorname{span}\{Y,\ YZ+ZY,\ XY+YX,\ ZYZ,\ YYY\}.
$$

The first four source primitives are given in [the local inverse note](local-source-inverse.md); the fifth has an [exact span-four primitive](yyy-source-inverse.md), retained in [the rational archive](yyy-inverse-check.json). Primitive coefficients are not needed for the static projection or the response certificate.

## Result

Both physical nine-vector Schur blocks have exact rank nine and nullity zero. The table gives widened displays of the exact outward response intervals. All responses are $\eta m_f(\rho)$ in the physical-current normalization. The old source is $w=(I-\Pi_{\mathcal D}-P_v)Ca$; the new source is $w_F$.

| Fixed first trial | $(\eta,\rho)$ | Old remainder $w$ | New remainder $w_F$ |
|---|---|---|---|
| Unit, span eight | $(1,1)$ | $[0.0307544195074011,\ 0.0328112435088977]$ | $[0.0153543051293863,\ 0.0170460461690964]$ |
| Curve, span eight | $(8/27,4/9)$ | $[0.0308968976085820,\ 0.0555871429080468]$ | $[0.0234766342022648,\ 0.0475625310850116]$ |

At the unit point the new upper bound is below the old lower bound, so the new source has a strictly smaller response. At the curve point the certified upper bound improves, but the intervals overlap. Neither comparison decomposes the old response into independent orthogonal contributions.

The new exact certificate gaps are approximately $0.0016917410$ and $0.0240858969$. Final floating relative normal residuals are below $1.98\times10^{-11}$; their largest coercive quadratic error estimate is $1.55\times10^{-19}$. The substantial curve-point certificate gap remains after the finite response equations are well resolved.

## Joint projection

Let $\mathcal D$ be the closed span of every contact-completed relative current $D_r$, $r\ge0$, and write

$$
w_F=(I-\Pi_{\mathcal D+F})Ca.
$$

The finite block is the nine-vector list $K=(D_0,D_1,D_2,D_3,Y,YZ+ZY,XY+YX,ZYZ,YYY)$. The separated tail $D_r$, $r\ge4$, retains its exact half-line Gram inverse. With $G_{KK}$ the finite Gram matrix, $T$ the finite-to-tail coupling, and $G_t$ the infinite tail Gram operator, the calculation solves

$$
S=G_{KK}-TG_t^{-1}T^{\mathsf T},\qquad
S\gamma=d_K-TG_t^{-1}d_t,
\qquad
\alpha=G_t^{-1}(d_t-T^{\mathsf T}\gamma).
$$

The projection is $\sum_i\gamma_iK_i+\sum_{r\ge4}\alpha_{r-4}D_r$. Every coefficient and scalar is evaluated in $\mathbb Q(\sqrt\chi)$, including the infinite alternating geometric tail. No tail cutoff or numerical rank threshold is used.

The local vectors have no direct overlap with the separated tail because their spans are at most three. They do have contact overlaps: both $D_0$ and $D_1$ have overlap $gh$ with $Y$ and $-gh$ with $ZYZ$. Consequently the projection must be joint. The vector $v=XY+YX$ is already part of this finite block and is not subtracted a second time.

## Response certificate

The exact source norm is $\|Ca\|^2-\|\Pi_{\mathcal D+F}Ca\|^2$. The finite overlap oracle always includes all nine block vectors, and includes separated $D_r$ only through $r=\operatorname{span}(t)-1$ for a finite test $t$. Its coefficient beyond the finite prefix is evaluated from the exact geometric rule.

Both response trials have span eight; their derivatives retain the full exterior span nine. The primal and independent dual equations use the same operators as the preceding response calculation, warm-started from its exact archived rational trials. The selected dyadic trials are checked to improve both the primal and dual objectives for the new source. No derivative of the infinite source is used.

The exact certificate evaluates

$$
\eta D\le\eta m_{w_F}(\rho)\le\eta P,
\qquad
P-D=\frac{\|w_F-\delta b-\rho y\|^2+\|\delta y+\rho b\|^2}{\rho}.
$$

The first defect remains nonlocal. Its norm uses the full exact source norm and finite oracle queries. There is no susceptibility division, no energy projection, and no change to the saved first trial.

## Static norm and Pauli weight

The nested controlled subspaces make the following Hilbert-norm comparison exact. Both added-channel corrections retain their infinite tail in this calculation.

| Point | Old $\|w\|^2$ | New $\|w_F\|^2$ | Additional captured norm squared | Fraction of old remainder captured |
|---|---:|---:|---:|---:|
| Unit | $0.4448485152$ | $0.1778114555$ | $0.2670370597$ | $60.02876\%$ |
| Curve | $1.9159155363$ | $1.0528312945$ | $0.8630842418$ | $45.04814\%$ |

All $D_r$ have Pauli weight at most four and every local vector in $F$ has weight at most three. Thus the weight-at-least-five coefficients still equal those of $Ca$ exactly, while the complementary low-weight norm is obtained by exact subtraction from the full radical norm.

| Point | Weight $\le4$ norm squared in $w_F$ | Weight $\ge5$ norm squared, unchanged from $Ca$ | Weight $\ge5$ fraction in $w_F$ |
|---|---:|---:|---:|
| Unit | $0.1464862913$ | $0.03132516417$ | $17.61707\%$ |
| Curve | $0.7450823699$ | $0.3077489246$ | $29.23060\%$ |

The recorded static split still leaves most norm at weight at most four. It does not isolate a dynamical low-weight sector or assign the Abel response to either weight range. The source norm beyond the span-nine numerical right side remains nonzero, approximately $1.0235723\times10^{-9}$ and $5.3154221\times10^{-8}$, and remains included in every certificate.

## Artifact and reproduction

The new implementation is [local_remainder_solver.py](local_remainder_solver.py), using the arbitrary finite-block Schur helper [local_remainder_projection.py](local_remainder_projection.py) and the unchanged exact response certificate. The exact archives include the fixed first trial, physical finite source, all nine block vectors, exact Schur data, projection coefficients and infinite-tail rule, response trials, and fingerprints of the prior data and warm-start archive.

* Unit point: [result](local-remainder-unit.json), [numerical trial](local-remainder-unit.npz), [exact trial and source oracle](local-remainder-unit-trial.json.gz).
* Curve point: [result](local-remainder-curve.json), [numerical trial](local-remainder-curve.npz), [exact trial and source oracle](local-remainder-curve-trial.json.gz).
* [Two-case exact scalar index and comparison](local-remainder-summary.json).

Both exact response pairs were saved, reloaded with their self-contained infinite source oracles, and certified again identically. The focused checks include exact orthogonality to all nine finite vectors and separated-tail probes through $D_{10}$, the nonzero omitted-from-right-side source norm, and improvement over both warm-start trial objectives on the new source. The cases ran sequentially in $4.048$ and $3.779$ seconds, including projection, assembly, certification, and readback, with peak resident memory below $270$ MB and one BLAS thread. No extra source case, first-corrector optimization, support extension, or frequency point was run.

From the repository root, replace `<case>` with `unit` or `curve`:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/local_remainder_solver.py \
  --case <case> --output research/ising-energy-diffusion/work/local-remainder-<case>.json
```

The index alone can be regenerated without another solve:

```sh
uv run research/ising-energy-diffusion/work/local_remainder_solver.py --summarize-existing
```
