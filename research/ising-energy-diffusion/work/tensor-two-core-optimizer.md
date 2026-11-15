# Two-core tensor update

The [two-core optimizer](tensor_two_core_optimizer.py) gives a stronger certified finite-momentum interval at $t=\tan(k/2)=1/2$, $z=1$, and $\eta=4/5$:

$$
\boxed{M_q(k,\eta)\in[0.59508433,\ 0.62022259].}
$$

The selected trials have support ten and raw tensor bond cap 32. Their [exact certificate](tensor-two-core-optimizer-span-ten-cap-thirty-two-certificate.json) and archive readback retain all support-eleven residual rows. The width is about 21.03% smaller than the complete support-eight reference. This is an improved finite-parameter response enclosure, not a diffusion limit.

The focused comparison starts from the same final support-eight, bond-sixteen pair. Two-core updates capped at sixteen barely improve it, while allowing cap 32 reduces its width by 37.07%. A single $t=1/4$ case and one support-ten continuation complete this batch. No rank or momentum grid was run.

## Linear block representation

Merge adjacent cores into

$$
\Theta_{a,s,t,b}=\sum_c A_{a,s,c}B_{c,t,b}.
$$

With the surrounding cores fixed in mixed canonical gauge, the represented vector is linear in $\Theta$. Rather than introduce a second implementation of the physical generator, the code replaces the first core of the block by an identity tensor

$$
L_{a,s,(a',s')}=\delta_{a,a'}\delta_{s,s'},
$$

and puts $\Theta$ into one variable core

$$
K_{(a,s),t,b}=\Theta_{a,s,t,b}.
$$

At the first site, $s$ has only the three nonidentity values; the identity slice is restored as zero in the stored core. The embedding is an exact isometry of the merged coefficient space. It therefore reuses the [corewise Hessian/CG machinery](tensor-core-optimizer.md) and the same [fixed-$q$ full-residual objective](tensor-optimizer.md).

The primal and dual merged blocks are optimized independently. Their local unconstrained problems are convex quadratics, with the shared matrix $\eta T^\dagger T+\eta^{-1}C^\dagger C$, where $T=QV$ and $C=QA_kQV$ for the two-core embedding $V$. The retained implementation uses matrix-free Hessian products, a $10^{-10}$ diagonal regularization, relative CG tolerance $10^{-8}$, and at most 160 iterations. Several blocks reach that iteration cap; their CG proposals are not asserted to be exact local optima.

## Split and acceptance

After a CG proposal, reshape the merged block as a matrix and take its SVD. The forward split stores $U_r$ and $\Sigma_rV_r^\dagger$, moving the center to the right. The backward split stores $U_r\Sigma_r$ and $V_r^\dagger$, moving it left. The retained rank is at most the chosen cap.

SVD minimizes ordinary coefficient error, not the graph norm in the response certificate. Consequently the split is accepted only if the actual complete objective improves by more than $10^{-12}$ after truncation. If the full proposal fails, the code tries mixtures of the old block and CG proposal with coefficients $1/2,1/4,\ldots,1/128$. If all fail, it restores the original physical pair and moves only its gauge center. Independent best primal and dual snapshots are preserved throughout.

The histories separately record the untruncated proposal cost, every post-truncation cost, discarded singular norm, accepted step, and CG status. The original numerical seed is also saved. Neither a failed local solve nor a poor truncation can replace the best selected trial.

The cap applies to the raw anchored train $v$. The physical vector is $Qv=v-q\langle q,v\rangle/\chi$, whose Schmidt rank can be larger by the rank of $q$ at a cut. The [independent rank bound](tensor-rank-bound.md) explicitly accounts for this difference; the cap must not be identified with the rank of the projected physical vector.

## Controlled comparison

At $t=1/2$, both support-eight runs start from the identical [final single-core pair](tensor-core-optimizer-span-eight-bond-sixteen.npz), whose certified interval is approximately $[0.57821905,0.63724680]$. Each new run uses two bidirectional sweeps. Displayed endpoints below are rounded outward to six decimal places.

| $t$ | Support | Raw bond cap | Certified memory interval | Exact result |
| --- | ---: | ---: | --- | --- |
| $1/2$ | 8 | 16 | $[0.578222,0.637240]$ | [Certificate](tensor-two-core-optimizer-span-eight-cap-sixteen-certificate.json) |
| $1/2$ | 8 | 32 | $[0.589145,0.626292]$ | [Certificate](tensor-two-core-optimizer-span-eight-cap-thirty-two-certificate.json) |
| $1/4$ | 8 | 32 | $[0.511155,1.428119]$ | [Certificate](tensor-two-core-optimizer-quarter-span-eight-cap-thirty-two-certificate.json) |
| $1/2$ | 10 | 32 | $[0.595084,0.620223]$ | [Certificate](tensor-two-core-optimizer-span-ten-cap-thirty-two-certificate.json) |

The cap-sixteen update reduces width by only 0.0181%, whereas cap 32 reduces it by 37.07% from the same seed. This demonstrates useful permitted rank growth under this particular update-and-truncation procedure. It does not establish that the selected cap-sixteen train is globally optimal.

The first interior primal proposal illustrates the distinction. Both runs have the same starting cost $0.3070912005$ and the same untruncated CG proposal cost $0.3049930267$. Full-step SVD truncation to rank sixteen raises the cost to $0.3093891850$, worse than the starting point. Truncation to rank 32 instead gives $0.3052313017$, a substantial improvement. The cap-sixteen run accepts only a $1/64$ mixture, with cost $0.3070911244$. Thus truncation quality is visibly relevant; a rejected capped proposal is not a proof of fixed-rank impossibility.

Across the cap-sixteen and cap-32 support-eight runs, respectively 26 and 19 full-step truncated proposals worsened the current objective. Backtracking and rejection preserved monotonicity. Ten and 21 of their 56 CG solves reached the iteration cap. Both truncation and incomplete quadratic optimization must therefore remain separate from any physical limitation claim.

## Momentum and support continuation

The single $t=1/4$ case starts from the [complete support-eight archive](joint-memory-certificate-span-eight.trial.json.gz), compressed to bond sixteen and scalar-rescaled, then allows two-core growth to cap 32. Its width drops by about 44.48% from that numerical seed. The result remains broader than the complete support-eight enclosure $[0.53401834,1.38228878]$. This finite smaller-momentum test does not establish uniformity as $t\to0$.

The support-ten continuation starts from the selected $t=1/2$ support-eight cap-32 pair and appends two exact identity sites. No random perturbation is needed: a merged two-core solve can open new bond directions directly. The support-eight trial remains an exact fallback. Two sweeps reduce width by a further 32.33% relative to that seed.

The resulting interval improves both endpoints of the complete support-eight reference $[0.59179290636,0.62362693659]$. More strongly, its width $0.0251382511$ is below the [certified minimum complete-support-eight variational width](tensor-rank-bound.md), approximately $0.03183403023$. Within this certificate scheme, the gain cannot be explained solely by a better support-eight solver: the longer support is useful. This comparison does not assert an information-theoretic lower bound for other methods of determining the response.

The selected support-ten pair stores 81,584 real/imaginary core integers after rounding, while its complete output basis would contain $3\cdot4^{10}=3,145,728$ anchored words. Optimization and certification use cores throughout; dense vectors appear only in the small-support archive initialization.

## Check and artifact

The identity embedding was checked against the original objective. Across the four retained runs its largest discrepancy was $1.86\times10^{-14}$. Middle-block checks of the Hessian symmetry, quadratic prediction, and mixed-gauge norm had errors below $1.7\times10^{-15}$, $9.4\times10^{-15}$, and $1.8\times10^{-15}$, respectively. A focused preliminary check also reconstructed all seven two-core blocks of the common support-eight seed in both SVD directions without truncation.

All four selected pairs were rounded to 28-bit dyadic cores, projected, acted on, and contracted by the independent integer backend. Their exact first-order gap identities and exact archive readbacks passed. The largest discrepancy between a floating and selected dyadic primal or dual value was $6.96\times10^{-11}$. These exact finite bounds do not rely on CG convergence, on SVD optimality in the graph norm, or on nonlinear global convergence.

The four optimization runs took approximately 32.5, 91.4, 73.2, and 116.8 seconds. Every independent trial stayed below its five-minute budget; none timed out. The largest merged block contained 16,384 complex variables, but no dense Hessian was allocated. The [two-core certificate index](tensor-two-core-physical-certificate.json) links every exact result and trial archive. Numerical cores, preserved seeds, and full block histories share each optimizer stem with suffixes `.npz`, `-seed.npz`, and `.json`; for example, the final [support-ten history](tensor-two-core-optimizer-span-ten-cap-thirty-two.json) and [cores](tensor-two-core-optimizer-span-ten-cap-thirty-two.npz) are retained.

## Reproduction

The controlled cap-sixteen run is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_two_core_optimizer.py \
    --seed-npz research/ising-energy-diffusion/work/tensor-core-optimizer-span-eight-bond-sixteen.npz \
    --max-bond 16 --sweeps 2 --cg-maxiter 160 --seconds-per-role 300 --check \
    --output research/ising-energy-diffusion/work/tensor-two-core-optimizer-span-eight-cap-sixteen.json
```

Use the identical seed and budget with `--max-bond 32` for the controlled rank-growth comparison. The quarter-momentum case replaces the seed argument with `--archive research/ising-energy-diffusion/work/joint-memory-certificate-span-eight.trial.json.gz --initial-bond 16 --t 1/4 --z 1` and uses cap 32.

The final support continuation is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_two_core_optimizer.py \
    --seed-npz research/ising-energy-diffusion/work/tensor-two-core-optimizer-span-eight-cap-thirty-two.npz \
    --span 10 --max-bond 32 --sweeps 2 --cg-maxiter 160 --seconds-per-role 300 --check \
    --output research/ising-energy-diffusion/work/tensor-two-core-optimizer-span-ten-cap-thirty-two.json
```

Use the [exact core-archive workflow](tensor-certificate.md) to certify each final `.npz` with its matching `.json` metadata. All earlier numerical and exact artifacts remain unchanged.

## Remaining issue

The practical tensor route now improves the strongest retained finite-momentum interval at one parameter point. It still has no controlled all-scale rank bound, no common limiting primal value, and no demonstration that both defects are $o(|k|)$ along a tensor family. The fixed-support Schmidt-tail lower bounds prove some representational cost but do not determine the best capped optimizer. Further algorithmic progress must distinguish better graph-norm truncation, more accurate coupled solves, and additional rank capacity; none of those distinctions by itself proves or refutes diffusion.
