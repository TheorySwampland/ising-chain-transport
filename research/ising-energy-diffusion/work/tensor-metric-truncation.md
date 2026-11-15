# Graph-metric truncation repair

Repairing truncated two-core proposals in the actual certificate objective improves the selected $t=1/4,z=1$ memory interval at unchanged support twelve and raw bond cap 32:

$$
\boxed{M_q(k,4/17)\in[0.55484617,\ 1.33527687].}
$$

The [exact selected certificate](tensor-metric-truncation-sweep-certificate.json) and archive readback passed. The width is 1.86% smaller than the [previous same-support, same-cap pair](tensor-support-continuation-quarter-span-twelve-certificate.json). A controlled central-block probe identifies a concrete loss from ordinary coefficient-norm SVD truncation, and one subsequent repaired sweep gives the improved bound. The interval remains broad; neither fixed-rank globality nor a diffusion limit is established.

## Metric and comparison

The quantity remains the fixed-density memory function, with $q=|ZZ\rangle+g|X\rangle+h|Z\rangle$, $Q=1-|q\rangle\langle q|/\chi$, $u=|ZY\rangle$, and physical prefactor $4g^2/\chi$. At $t=1/4,z=1$, $\eta=4/17$. These are the [finite-momentum memory conventions](tensor-support-continuation.md), separate from the zero-momentum current-atom criterion.

With surrounding cores fixed in mixed canonical gauge, let $Vx$ denote the state represented by a merged two-core block. Set

$$
T=QV,\qquad C=Qi[H,\cdot]_kQV,\qquad
H_{\mathrm{loc}}=\eta T^\dagger T+\eta^{-1}C^\dagger C.
$$

For either independent trial, the minimized local cost is

$$
F(x)=\mathrm{constant}+x^\dagger H_{\mathrm{loc}}x-2\Re(b^\dagger x),
$$

where $F=P$ for the primal and $F=-D$ for the dual. Every application of $C$ keeps the full support-thirteen output.

Ordinary SVD truncation minimizes the coefficient error $\|y-\widehat x\|^2$ of a proposed merged block $\widehat x$. Its relevant graph error is instead

$$
E_H(y)=\eta\|T(y-\widehat x)\|^2
+\eta^{-1}\|C(y-\widehat x)\|^2.
$$

For an imperfect CG proposal, with complex gradient $\gamma=2(H_{\mathrm{loc}}\widehat x-b)$, the exact comparison is

$$
F(y)-F(\widehat x)
=E_H(y)+\Re\langle\gamma,y-\widehat x\rangle.
$$

The [implementation](tensor_metric_truncation.py) records the graph error, raw coefficient error, and residual linear term separately. It checks their sum against the actual objective difference. This separates truncation loss from remaining merged-solve error, without using a small unweighted gradient as an objective-error certificate.

## Repair procedure

The probe selects the central pair, sites five and six in zero-based indexing, in each trial. It constructs a merged CG proposal using the [existing linear identity embedding](tensor-two-core-optimizer.md). A legacy-budget solve is retained, followed when needed by a tighter solve of the same quadratic. Both ordinary SVD and the repair start from the same final proposal.

The SVD pair has raw bond 32. Repair alternates convex solves for its two factors using the actual full objective, with QR moves confined to this pair. The surrounding cores therefore remain fixed throughout each comparison. The probe uses three rounds, or six factor updates. The subsequent single bidirectional sweep uses two rounds per block. Each selected block must improve the full objective; the old pair remains a fallback.

This is an alternating rank-constrained optimization method, not an exact weighted low-rank projection. Some CG solves in the sweep reach their caps, and the factors can have nonglobal stationary points. Exact certification applies to the selected cores independently of either issue.

## Controlled central-block result

The ordinary SVD candidates worsen both starting costs. Repair converts both into improving steps. All costs below are unprefactored, and smaller is better, including the row labeled $-D$.

| Cost | Old block | Merged CG proposal | Ordinary SVD | Repaired rank-32 pair |
| --- | ---: | ---: | ---: | ---: |
| $P$ | $0.648062603$ | $0.646010946$ | $0.648379326$ | $0.647743582$ |
| $-D$ | $-0.264854437$ | $-0.265889415$ | $-0.264668087$ | $-0.265006716$ |

The mechanism is visible directly in the error metrics:

| Trial | Raw error squared, SVD → repair | Graph error squared, SVD → repair | Graph-loss reduction |
| --- | --- | --- | ---: |
| Primal | $1.98898\times10^{-5}\to2.79108\times10^{-5}$ | $0.00236838\to0.00173264$ | $26.84\%$ |
| Dual | $9.88836\times10^{-6}\to1.70205\times10^{-5}$ | $0.00122133\to0.00088270$ | $27.73\%$ |

Coefficient error increases while the commutator contribution decreases. The latter dominates the graph loss at this frequency. Thus the improvement is not ordinary SVD becoming more accurate in its own metric.

The legacy-budget merged solves already stopped after 125 and 133 iterations, before the cap of 160. Further same-quadratic solves took 61 and 54 iterations and changed the objective by less than $2\times10^{-14}$. The final fresh Euclidean gradients were below $9.2\times10^{-13}$, and, more directly relevant to these candidate comparisons, the residual linear terms were below $2.5\times10^{-16}$. The graph-loss comparison closes to $2.1\times10^{-14}$. These observations isolate truncation metric in this probe; they do not certify a general local or fixed-rank optimum.

The [probe history](tensor-metric-truncation-probe.json) retains all solver stages, factor solves, and metrics. Its selected pair also has an [exact response certificate](tensor-metric-truncation-probe-certificate.json).

## Same-parameter sweep

The probe's successful repair triggered one bidirectional sweep at the same momentum, frequency, support, and raw bond cap. It used 160-step merged proposals and two factor-repair rounds per block. Of 44 block comparisons, ordinary full-step SVD worsened the current cost in 28; repair made 26 of those into accepted improvements. In total, 33 blocks were accepted.

| Selected pair | Certified memory interval, outward rounded | Width, approximately |
| --- | --- | ---: |
| Original support-twelve pair | $[0.54960103,1.34479860]$ | $0.795197565$ |
| Central-block repair | $[0.54991702,1.34413660]$ | $0.794219568$ |
| One repaired sweep | $[0.55484617,1.33527687]$ | $0.780430691$ |

The central repair reduces width by 0.123%, and the probe plus sweep reduce it by 1.857% relative to the original pair. This is a modest improvement of the current bounds at fixed support and cap. It is not a controlled comparison with every alternative optimizer or evidence of a fixed-rank global optimum.

Sixteen merged solves and 29 individual factor solves in the sweep reached their iteration caps. Unlike the tightly solved central probe, its proposal residual terms are not uniformly negligible. They remain recorded separately, and every selection uses the actual objective. The positive conclusion is the improved exact interval and the controlled central metric comparison, not an attribution of every sweep improvement to a unique source.

## Check and artifact

The quadratic decomposition closed to $3.8\times10^{-14}$ across the probe and sweep. The first probe factor also passed the existing Hessian, quadratic-prediction, and mixed-gauge checks. The fixed projection, rational momentum phases, and complete exterior action were reused unchanged.

Both selected pairs were rounded to 28-bit dyadic cores and passed independent exact certification and exact archive readback. The maximum floating-versus-dyadic primal or dual discrepancy was $1.72\times10^{-10}$. These rounding comparisons are separate from the floating graph-error diagnostics; the rigorous response intervals come from the integer backend.

The probe took 16.1 seconds for the primal and 12.8 for the dual. The sweep took 108.1 and 104.0 seconds, respectively, so cumulative optimization remained below 300 seconds for each independent trial. Neither run timed out. No support, rank, or momentum grid was added.

The [metric certificate index](tensor-metric-physical-certificate.json) links both exact result files and archives. The [probe cores](tensor-metric-truncation-probe.npz), [sweep cores](tensor-metric-truncation-sweep.npz), and [sweep history](tensor-metric-truncation-sweep.json) are retained. Earlier selected pairs remain available as independent fallbacks.

## Reproduction

The central probe is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_metric_truncation.py \
    --seed-npz research/ising-energy-diffusion/work/tensor-support-continuation-quarter-span-twelve.npz \
    --mode probe --site 5 --max-bond 32 --proposal-maxiter 640 \
    --factor-maxiter 160 --repair-rounds 3 --seconds-per-role 120 --check \
    --output research/ising-energy-diffusion/work/tensor-metric-truncation-probe.json
```

The retained repaired sweep is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_metric_truncation.py \
    --seed-npz research/ising-energy-diffusion/work/tensor-metric-truncation-probe.npz \
    --mode sweep --max-bond 32 --proposal-maxiter 160 \
    --factor-maxiter 160 --repair-rounds 2 --seconds-per-role 270 \
    --output research/ising-energy-diffusion/work/tensor-metric-truncation-sweep.json
```

The sweep time cap was chosen after measuring the probe, keeping the cumulative per-trial budget below five minutes. For each selected archive, use the [exact core certificate workflow](tensor-certificate.md) with matching metadata and `--bits 28`.

## Remaining issue

Ordinary coefficient-norm truncation causes measurable loss in the present certificate objective, and a short graph-metric repair can recover some useful directions. This does not quantify the remaining representational cost or prove that further repair converges to the best raw-bond-32 state. The memory interval remains broad, and neither a uniform small-momentum tensor construction nor a common positive limiting primal value follows from this fixed-parameter experiment.
