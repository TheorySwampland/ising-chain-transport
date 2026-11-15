# Smaller-momentum support continuation

At $t=\tan(k/2)=1/4$ and $z=1$, the selected raw-bond-32 tensor pair now gives

$$
\boxed{M_q(k,4/17)\in[0.54960103,\ 1.34479860]}
$$

with support twelve and complete support-thirteen residuals. The [exact certificate](tensor-support-continuation-quarter-span-twelve-certificate.json) and saved archive readback passed. The width is 6.26% below the complete support-eight minimum, but the interval remains broad. This is a finite-momentum support improvement, not a small-momentum limit or a current-atom result.

## Normalization

Every row in this note concerns the fixed-density memory function from the [finite-momentum certificate](finite-momentum-certificate.md):

$$
q=|ZZ\rangle+\frac75|X\rangle+\frac{1809}{2000}|Z\rangle,
\qquad Q=1-\frac{|q\rangle\langle q|}{\chi},
\qquad u=|ZY\rangle,
$$

$$
\delta_k=Qi[H,\cdot]_kQ,
\qquad
M_q(k,\eta)=\frac{4g^2}{\chi}\Re\langle u,(\eta-\delta_k)^{-1}u\rangle.
$$

Here $\chi=15112481/4000000$ and $4g^2/\chi=31360000/15112481$. At the chosen rational tangent,

$$
e^{ik}=\frac{15+8i}{17},\qquad
d(k)=\frac4{17},\qquad \eta=d(k)z=\frac4{17}.
$$

The energy projection, momentum phases, and physical prefactor are retained exactly in the certificates. These finite-$k$ bounds do not estimate the invariant weight of the zero-momentum current, whose source and normalization belong to a separate criterion.

## Continuation rule

The starting point is the selected [support-eight, cap-32 quarter-momentum pair](tensor-two-core-optimizer-quarter-span-eight-cap-thirty-two-certificate.json). The [existing two-core optimizer](tensor-two-core-optimizer.md) appends two exact identity sites, keeping that physical pair as a fallback. Primal and dual trials are refined independently, with two bidirectional sweeps, a raw bond cap of 32, at most 160 CG iterations per block, and a 300-second budget per trial. A truncated candidate is retained only after improving the actual full-residual objective.

Support ten was certified before the conditional second continuation began. Its interval improved both endpoints of the complete support-eight benchmark. The same rule then extended the selected support-ten pair to support twelve. The batch therefore contains the two continuations $8\to10$ and $10\to12$ at one fixed momentum, frequency, and rank cap.

The cap applies to the unprojected tensor train. The fixed energy subtraction can increase the physical Schmidt rank; it is still performed exactly. Complete exterior supports are eleven and thirteen, respectively, and no boundary row is discarded.

## Result

Displayed endpoints are rounded outward to eight decimal places. Linked files contain exact rational endpoints, separate defect norms, and certificate metadata.

| Trial space or selected pair | Memory interval | Width, approximately | Source |
| --- | --- | ---: | --- |
| Complete support eight | $[0.53401833,1.38228879]$ | $0.8482704434$ | [Reference](joint-memory-certificate-span-eight.json) |
| Support-eight tensor seed, cap 32 | $[0.51115562,1.42811887]$ | $0.9169632356$ | [Certificate](tensor-two-core-optimizer-quarter-span-eight-cap-thirty-two-certificate.json) |
| Support ten, cap 32 | $[0.54399247,1.35607160]$ | $0.8120791198$ | [Certificate](tensor-support-continuation-quarter-span-ten-certificate.json) |
| Support twelve, cap 32 | $[0.54960103,1.34479860]$ | $0.7951975646$ | [Certificate](tensor-support-continuation-quarter-span-twelve-certificate.json) |

Support ten narrows the actual tensor seed by 11.44% and the complete support-eight benchmark by 4.27%. Support twelve gives a further 2.08% reduction relative to support ten, totaling 6.26% below the complete support-eight benchmark. Both continuations raise the lower endpoint and lower the upper endpoint.

The [exact normal-residual calculation](tensor-rank-bound-quarter-normal.json) bounds the complete support-eight minimum width by

$$
[0.8482704434244622,\ 0.8482704434244747].
$$

Thus the narrower intervals cannot be explained solely by more accurate optimization within support eight. They demonstrate a genuine longer-support benefit for this full-residual variational enclosure. The same statement does not establish optimality at support ten or twelve, or at raw bond 32.

## Solver limitation

The support-ten and support-twelve runs recorded 123.3 and 284.7 seconds of total optimization time. Each independent trial completed within its five-minute budget; no timeout occurred. The selected physical objective improved monotonically, with the earlier pair preserved as fallback.

CG reached its iteration cap in 29 of 72 support-ten blocks and 32 of 88 support-twelve blocks. SVD truncation minimizes coefficient error rather than the certificate's graph norm, and rejected or backtracked proposals remain recorded. Consequently the smaller second improvement is evidence about this rank cap and solver budget, not a proof of physical saturation, a fixed-rank optimum, or an obstruction to diffusion.

The two-core implementation and its prior algebra checks were reused unchanged. The selected cores were rounded to 28-bit dyadics, then projected, acted on, and contracted independently with integer/rational arithmetic. Both exact first-order gap identities and both archive readbacks passed. The largest floating-versus-dyadic primal or dual discrepancy in this batch was $8.55\times10^{-11}$. The exact enclosures remain valid independently of numerical solver convergence.

The [support certificate index](tensor-support-physical-certificate.json) links both exact result files and archives. Numerical cores, identity-padded initial pairs, and full optimization histories are saved under the corresponding stems: [support-ten history](tensor-support-continuation-quarter-span-ten.json), [support-ten cores](tensor-support-continuation-quarter-span-ten.npz), [support-twelve history](tensor-support-continuation-quarter-span-twelve.json), and [support-twelve cores](tensor-support-continuation-quarter-span-twelve.npz). Each `-seed.npz` retains its fallback independently of the selected result.

## Reproduction

The first continuation is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_two_core_optimizer.py \
    --seed-npz research/ising-energy-diffusion/work/tensor-two-core-optimizer-quarter-span-eight-cap-thirty-two.npz \
    --span 10 --max-bond 32 --sweeps 2 --cg-maxiter 160 --seconds-per-role 300 \
    --output research/ising-energy-diffusion/work/tensor-support-continuation-quarter-span-ten.json
```

After certifying the first pair, the second continuation is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_two_core_optimizer.py \
    --seed-npz research/ising-energy-diffusion/work/tensor-support-continuation-quarter-span-ten.npz \
    --span 12 --max-bond 32 --sweeps 2 --cg-maxiter 160 --seconds-per-role 300 \
    --output research/ising-energy-diffusion/work/tensor-support-continuation-quarter-span-twelve.json
```

For each stem, use the [exact core-archive workflow](tensor-certificate.md) with its `.npz`, matching `.json`, and `--bits 28`. The saved certificate can also be recomputed from its exact `.trial.json.gz` archive.

## Remaining issue

The smaller-momentum interval improves with support, but its width is still about $0.7952$. Changing support at this one finite momentum does not establish a common positive primal limit as $k\to0$, defects $o(|k|)$ along a controlled tensor family, or uniformity over scaled frequencies. Additional rank cost, coupled optimization, and the actual required support remain distinct unresolved factors. The separate zero-current-atom question is not decided by these finite-momentum memory bounds.
