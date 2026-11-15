# Response after complete known local removal

Date: 2026-11-15. Scope: the two saved joint first correctors of spans eight and ten at the single curve point $(\eta,\rho)=(8/27,4/9)$. Both fixed sources use complete span-ten response trials. There is no new first-corrector optimization, frequency point, or support sweep.

## Result

After the same exact removal of $\mathcal D+\mathcal F_{10}$, the selected span-ten first trial has a provably larger residual Abel response than the selected span-eight first trial. The response trial support is ten for both cases, so this comparison does not mix different response cutoffs.

| Saved first-trial span | Certified $\eta m_{r_R}(\rho)$ | Full remainder norm squared | Exact response-certificate gap, displayed |
|---|---|---:|---:|
| Eight | $[0.0225205012749613,\ 0.0338505692801482]$ | $0.7496984854$ | $0.01133006801$ |
| Ten | $[0.0347076406524353,\ 0.0581910785818927]$ | $1.2926773104$ | $0.02348343793$ |

The displayed enclosures are widened from the exact outward bounds. In particular,

$$
\eta m_{r_{10}}(\rho)-\eta m_{r_8}(\rho)
>0.0008570713722872.
$$

The exact algebraic difference bounds are retained in the summary. This increase occurs while the joint first cost falls from $4.6393349465$ to $4.2024967125$ and the joint total upper bound improves. Thus the previously observed first-cost improvement does not also lower this remaining spectral cost after complete known local removal. It is a statement about these two selected sources at one point, not a claim that every improved first-corrector family must incur that tradeoff.

## Source and joint projection

Write $z_R=Ca_R$, with $C=(T_L-T_R)/2$ and $a_R$ the saved joint first trial. Let $\mathcal D$ be the closed span of all relative currents $D_r$, $r\ge0$, and use the ten-dimensional attained local source block $\mathcal F_{10}$ from [the local range note](local-source-range.md). The source studied here is

$$
r_R=(I-\Pi_{\mathcal D+\mathcal F_{10}})Ca_R.
$$

This definition differs from the earlier remainder obtained with only five controlled local sources. The old archives and source definitions are unchanged.

The finite Schur block contains $D_0,D_1,D_2,D_3$ and the ten raw local source vectors. Its fourteen coordinates retain the exact dependence

$$
D_0=gh(Y-ZYZ)-\frac{g^2}{2}(XYZ+ZYX).
$$

The exact range solver finds rank thirteen and nullity one. The source projection is unique even though its coordinate representation has a free variable. All finite-to-tail Gram terms are retained, and the separated $D_r$, $r\ge4$, use the exact half-line inverse and its infinite alternating geometric tail. This is one joint projection, not a succession of noncommuting source deletions.

## Static local remainder

The only possible span-at-most-three coefficients after the projection are

$$
q_1=XIY+YIX,\qquad q_2=XZY+YZX.
$$

The remaining excluded local word $XYX$ has exactly zero coefficient in $Ca_R$ and every projecting vector. Defining raw-pair coefficients $\beta_i=\langle q_i,r_R\rangle/2$, the source splits as

$$
r_R=\beta_1q_1+\beta_2q_2+r_{R,\ge4},
\qquad
\|r_{R,\ge4}\|^2=\|r_R\|^2-2\beta_1^2-2\beta_2^2.
$$

The first coefficient is unchanged by projection. Both $D_1$ and $D_2$ contain $(g^2/2)q_2$, giving

$$
\beta_2(r_R)=\beta_2(Ca_R)-\frac{g^2}{2}(c_{D_1}+c_{D_2}).
$$

The reported coefficients use this complete joint projection. Ignoring the $D_2$ contribution would give the wrong local remainder. Although the three terms above are orthogonal in the static Pauli norm, they need not be orthogonal for the Abel kernel. In particular, removing the local $q_2$ term leaves overlaps $\langle D_1,r_{R,\ge4}\rangle=\langle D_2,r_{R,\ge4}\rangle=-g^2\beta_2$; the span-at-least-four component is not itself the full channel-orthogonal remainder.

| Saved first span | $\beta_1$ on $q_1$ | $\beta_2$ on $q_2$ | $2\beta_1^2$ | $2\beta_2^2$ | $\|r_{R,\ge4}\|^2$ |
|---|---:|---:|---:|---:|---:|
| Eight | $0.05088191756$ | $0.1554241452$ | $0.005177939069$ | $0.04831332983$ | $0.6962072165$ |
| Ten | $0.06146916016$ | $0.1667805013$ | $0.007556915301$ | $0.05563147124$ | $1.2294889238$ |

Before projection, the respective $q_2$ coefficients of $Ca_R$ were $0.1430525223$ and $0.1541818415$. The joint channel subtraction therefore changes this excluded local coordinate even though it removes no $q_2$ direction as an independent controlled local source. Nonzero local coefficients do not by themselves identify an invariant component or give a bound for their separate low-frequency responses.

All controlled directions have Pauli weight at most four. The residual weight-at-least-five coefficients equal those of $Ca_R$ exactly:

| Saved first span | Residual weight $\le4$ norm squared | Residual weight $\ge5$ norm squared | Weight $\ge5$ fraction of residual norm |
|---|---:|---:|---:|
| Eight | $0.4419495608$ | $0.3077489246$ | $41.04969\%$ |
| Ten | $0.6198063893$ | $0.6728709211$ | $52.05250\%$ |

Both the low-weight and high-weight residual norms grow. The full response ordering above cannot be attributed to either static component without controlling the Abel cross terms. No component response solve was added.

## Exact response oracle

The oracle evaluates the full source norm and its overlap with any finite test. Every finite-block vector is included. A separated relative current can overlap a span-$S$ test only when $r\le S-1$, so each query is finite while the source remains infinite. The geometric coefficients beyond the source's finite overlap sequence are evaluated exactly; the full source norm includes their nonzero exterior contribution.

Both sources use the same complete even-reflection response spaces: primal even-$Y$ span ten and independent dual odd-$Y$ span ten. Every derivative retains span eleven. The first response pair is warm-started from the prior five-local-source remainder response; the second uses the first new response pair. The four physical response trials are rounded to $44$ dyadic bits and certified with the unchanged full-source two-defect identity. Neither $\delta r_R$ nor a finite approximation to the source norm is used.

The source norm outside the span-eleven numerical right side is nonzero: approximately $4.9996543\times10^{-10}$ for $a_8$ and $1.0425005\times10^{-8}$ for $a_{10}$. Both exact certificates retain it. The checks also verify the full fourteen-vector orthogonality, the rank-deficient Schur range, the complete local $q_1,q_2$ representation, and the exact absence of $XYX$.

The numerical bounds concern $\eta m_{r_R}(\rho)$, with no susceptibility division. Comparing these two values tests two different selected sources at the same frequency after the same controlled-channel removal. It does not assign their response difference to the new first trial's high-weight coefficients alone.

## Artifact and reproduction

The new script is [known_local_source_solver.py](known_local_source_solver.py). It reuses the exact rank-deficient Schur helper and response certificate. Each exact archive is self-contained: fixed first trial, physical finite source, fourteen finite vectors, full Schur data, geometric coefficient rule, source norm, response pair, and fingerprints of the source/range data. Reload reconstructs the source oracle and reproduces the exact response certificate.

All four selected response trials passed exact archive readback. The shared maps took $25.355$ seconds to build and occupy $81805316$ bytes. The two cases took $56.923$ and $84.776$ seconds excluding that shared assembly; the full sequential run took $168.407$ seconds and peaked below $1.66$ GB resident memory. Each of the four numerical normal equations converged, with final floating relative residual below $1.97\times10^{-11}$; these diagnostics are separate from the exact response gaps. One BLAS thread was used, and no process remains active.

* Saved first span eight, response span ten: [result](known-local-source-first-eight-response-ten.json), [numerical trial](known-local-source-first-eight-response-ten.npz), [exact trial and oracle](known-local-source-first-eight-response-ten-trial.json.gz).
* Saved first span ten, response span ten: [result](known-local-source-first-ten-response-ten.json), [numerical trial](known-local-source-first-ten-response-ten.npz), [exact trial and oracle](known-local-source-first-ten-response-ten-trial.json.gz).
* [Comparison index](known-local-source-summary.json).

From the repository root, the two sequential cases are reproduced by

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/known_local_source_solver.py
```

The comparison index can be regenerated without a solve:

```sh
uv run research/ising-energy-diffusion/work/known_local_source_solver.py --summarize-existing
```
