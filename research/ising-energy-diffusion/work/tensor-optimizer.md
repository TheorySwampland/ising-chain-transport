# Tensor trial optimizer

The [numerical optimizer](tensor_optimizer.py) now selects independent complex tensor-train primal and dual trials for the actual fixed-density memory response. The selected cores are rounded and certified with the [exact tensor backend](tensor-certificate.md). Eight physical trial pairs, including support twelve, bond sixteen, and $t=1/4$, have been saved and recertified from their exact archives. The initial six low-bond trials improve their compressed seeds but do not beat the complete support-six enclosure. A focused bond-sixteen continuation improves on that support-six reference and shows a small benefit from extending support eight to ten; the complete support-eight enclosure remains tighter.

## Objective

Write $A_k=i[H,\cdot]_k$ for the unprojected anchored generator, and retain $q$, $Q$, $u=|ZY\rangle$, and $\chi$ from the [finite-momentum certificate](finite-momentum-certificate.md). The numerical trial $v$ is an anchored tensor train; its certified physical vector is $Qv$. Set

$$
e=\langle q,v\rangle,\qquad p=\langle u,v\rangle,\qquad
s=\langle u,A_kv\rangle,\qquad
\alpha=2g(1-\cos k+i\sin k),
$$

so that $A_kq=\alpha u$. Since $A_k$ is skew-adjoint,

$$
N(v):=\|Qv\|^2=\|v\|^2-\frac{|e|^2}{\chi},
$$

$$
B(v):=\|QA_kQv\|^2
=\|A_kv\|^2
-2\Re\left[\overline{\frac{e\alpha}{\chi}}s\right]
+\frac{|e\alpha|^2}{\chi^2}
-\frac{|\alpha p|^2}{\chi},
$$

$$
s_Q(v):=\langle u,QA_kQv\rangle=s-\frac{e\alpha}{\chi}.
$$

The optimizer therefore minimizes the two independent real objectives

$$
P(v)=\eta N(v)+\frac{1-2\Re s_Q(v)+B(v)}{\eta},
\qquad
-D(v)=\eta N(v)+\frac{B(v)}{\eta}-2\Re p.
$$

This exact algebraic simplification lets the numerical loop contract the three branches of the [raw tensor action](tensor-operator.md), instead of forming every term of the projected generator. It retains both input and output energy corrections. Every raw branch is evaluated through support $R+1$; exterior rows are never truncated. For the shrinking branch, the numerical implementation directly contracts an input $Z$ at site zero with $C_Z$ acting on site one, giving the same canonical shift with smaller intermediate bonds.

The trial selection uses complex128 PyTorch differentiation and SciPy L-BFGS-B on real and imaginary core coordinates. The first core's identity slice is excluded from the parameters. Left QR canonicalization between optimization rounds preserves the represented vector, and the total amplitude is distributed across cores to improve conditioning. No tensor truncation occurs while evaluating an objective.

## Initialization

The initial support-six primal and dual vectors come from the existing [exact full-space archive](joint-memory-certificate.trial.json.gz). TT-SVD selects a fixed maximum bond, then a complex scalar rescaling minimizes each objective along its initial one-dimensional trial space:

$$
c_a=\frac{\overline{s_Q(v)}}{\eta^2N(v)+B(v)},\qquad
c_b=\frac{\overline{p}}{\eta N(v)+B(v)/\eta}.
$$

Support extension pads a selected physical trial with identities and adds a small controlled core perturbation to open extra tangent directions. It does not start from a long random product state with exponentially small norm. The support-six dense conversion is confined to initialization and the small comparison check; the production objective and larger-support search use only cores.

## Result

All rows below use $z=1$ and $\eta=4t^2/(1+t^2)$. The core certificate uses 28 dyadic bits per real or imaginary core entry. Displayed endpoints are rounded outward to six decimal places; linked JSON files contain exact rational endpoints and both full defect norms.

| $t$ | Support | Maximum bond | Certified memory interval | Exact result |
| --- | ---: | ---: | --- | --- |
| $1/2$ | 6 | 2 | $[0.363717,0.980799]$ | [Certificate](tensor-optimizer-span-six-bond-two-certificate.json) |
| $1/2$ | 10 | 2 | $[0.364209,0.946381]$ | [Certificate](tensor-optimizer-span-ten-bond-two-certificate.json) |
| $1/2$ | 6 | 4 | $[0.461563,0.765887]$ | [Certificate](tensor-optimizer-span-six-bond-four-certificate.json) |
| $1/2$ | 12 | 4 | $[0.461963,0.765507]$ | [Certificate](tensor-optimizer-span-twelve-bond-four-certificate.json) |
| $1/2$ | 6 | 8 | $[0.534138,0.681935]$ | [Certificate](tensor-optimizer-span-six-bond-eight-certificate.json) |
| $1/4$ | 6 | 4 | $[0.246045,2.161511]$ | [Certificate](tensor-optimizer-quarter-span-six-bond-four-certificate.json) |

At $t=1/2$, the bond-two scalar-rescaled seed gives approximately $[0.25984,1.38330]$, and the optimized pair gives $[0.36372,0.98080]$. The bond-four seed improves from approximately $[0.34003,0.93662]$ to $[0.46156,0.76589]$. Thus the gradient search improves the actual response enclosure, beyond ordinary coefficient compression.

The complete support-six reference remains tighter: approximately $[0.56384801,0.65179932]$ at $t=1/2$, and $[0.41694873,1.65211934]$ at $t=1/4$. The complete support-eight results are tighter still. Increasing support from six to twelve at bond four changes the selected endpoints only slightly, while increasing bond four to eight at support six gives a much larger improvement. This is evidence about these selected trials and this optimizer, not a theorem that all bond-four trials are inadequate: the nonconvex optimizer has no global optimality certificate, and several rounds stop at their iteration budget.

The six numerical searches took approximately 3–18 seconds each with one BLAS/PyTorch thread. Their [metadata and iteration history](tensor-optimizer-span-six-bond-eight.json) record the selected objective values, initialization, requested budget, and elapsed time. Each numerical archive shares the metadata stem with suffix `.npz`; for example, the best selected rank-eight cores are [saved here](tensor-optimizer-span-six-bond-eight.npz). Each exact trial archive shares its certificate stem with suffix `.trial.json.gz`.

## Moderate-rank continuation

The focused continuation starts from the actual [complete support-eight archive](joint-memory-certificate-span-eight.trial.json.gz), compresses to bond sixteen, and optimizes each independent trial for three rounds of 120 iterations. The optimized pair is preserved as the seed for a single support-ten continuation at the same bond and iteration budget. These numerical runs took 10.54 and 13.66 seconds, respectively; no earlier physical artifact was overwritten.

| $t$ | Support | Maximum bond | Certified memory interval | Exact result |
| --- | ---: | ---: | --- | --- |
| $1/2$ | 8 | 16 | $[0.577411,0.637970]$ | [Certificate](tensor-optimizer-span-eight-bond-sixteen-certificate.json) |
| $1/2$ | 10 | 16 | $[0.578634,0.636726]$ | [Certificate](tensor-optimizer-span-ten-bond-sixteen-certificate.json) |

The extension reduces the selected interval width from about $0.0605577$ to $0.0580911$, a $4.07\%$ improvement. The complete support-eight interval remains approximately $[0.59179291,0.62362694]$, with width $0.0318340$. Thus the moderate bond relieves much of the earlier approximation loss, but this support extension is not a large improvement and does not beat the best existing full-space result.

A cheap [tail diagnostic](tensor-optimizer-bond-sixteen-tail-diagnostic.json) fixes the final two input sites of the selected support-ten cores to identity and reevaluates the resulting support-eight trials, without another optimization run. The floating interval becomes approximately $[0.57771778,0.63778669]$. Most of the small improvement therefore uses the longer-support coefficients, rather than only further optimization of old-support coefficients. This diagnostic is a floating comparison, separate from the rigorous certificates above; it does not prove optimality at either support.

## Check

At support six, the projection shortcut was compared with the existing rectangular full sparse operator on the actual warmstarts, including $t=1/4$. The largest primal/dual objective discrepancy was $4.5\times10^{-15}$. A centered directional finite difference checked the automatic gradient; the largest discrepancy was $2.6\times10^{-9}$.

The initial six selected core pairs were then quantized, projected, acted on, and contracted by the independent integer backend. Their largest floating-versus-dyadic discrepancy in an unprefactored primal or dual value was $9.3\times10^{-12}$. Including the two subsequent bond-sixteen cases, the maximum discrepancy is $3.91\times10^{-11}$. The exact identity between the primal-dual gap and the sum of the two squared defects passed for all eight pairs, and every exact archive was loaded and recertified. The exact certificate is valid for its selected rounded trial regardless of optimizer convergence.

## Reproduction

The initial support-six bond-two run is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_optimizer.py \
    --span 6 --bond 2 --rounds 3 --iterations 80 --check \
    --output research/ising-energy-diffusion/work/tensor-optimizer-span-six-bond-two.json
```

Use `--bond 4 --rounds 4 --iterations 120` for the support-six bond-four case; use `--bond 8 --rounds 5 --iterations 160` for the bond-eight case. The $t=1/4$ case uses `--t 1/4 --bond 4 --rounds 6 --iterations 160`. Their metadata files record the full parameter choice.

The support-twelve continuation is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_optimizer.py \
    --span 12 --bond 4 --rounds 5 --iterations 160 \
    --seed-npz research/ising-energy-diffusion/work/tensor-optimizer-span-six-bond-four.npz \
    --output research/ising-energy-diffusion/work/tensor-optimizer-span-twelve-bond-four.json
```

Certify a selected pair with:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_certificate.py \
    --from-npz <numerical-core-archive.npz> \
    --metadata <optimizer-metadata.json> --bits 28 \
    --output <exact-certificate.json>
```

The moderate-rank seed uses `--span 8 --bond 16 --rounds 3 --iterations 120 --archive research/ising-energy-diffusion/work/joint-memory-certificate-span-eight.trial.json.gz`, with output stem `tensor-optimizer-span-eight-bond-sixteen`. Its support-ten continuation uses `--span 10 --bond 16 --rounds 3 --iterations 120 --seed-npz research/ising-energy-diffusion/work/tensor-optimizer-span-eight-bond-sixteen.npz`, with output stem `tensor-optimizer-span-ten-bond-sixteen`. The two saved metadata files record all remaining defaults.

## Remaining issue

The exponential word-basis allocation is no longer necessary for either trial selection or certification at prescribed bond rank. The unresolved problem is physical approximation quality with controlled rank growth. This batch does not establish an all-scale rank bound, a small-momentum limit, or defects $o(|k|)$. The smaller-momentum row is substantially broader. Moderate rank gives a modest positive support benefit, while leaving a substantial gap against the full-space reference. A useful next step needs a better ansatz or better-conditioned optimization; repeating fixed low-rank support growth alone is not supported by these results.
