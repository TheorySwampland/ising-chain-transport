# Tensor certificate

[tensor_certificate.py](tensor_certificate.py) evaluates the [finite-momentum primal-dual enclosure](finite-momentum-certificate.md) directly on complex tensor trains, using exact integer contractions and rational scalars. Together with [tensor_operator.py](tensor_operator.py), this removes enumeration of the $3\,4^{R-1}$ anchored Pauli coefficients from finite-support certification. Physically optimized pairs and subsequent single-core and two-core refinements are certified below. These finite samples do not construct an all-scale small-momentum family or prove a diffusion limit.

## Representation

A support-$R$ tensor train uses the alphabet $I,X,Y,Z$ at each site, with site zero first and all shorter words padded by identities on the right. The first core's identity slice vanishes, so each nonzero anchored word has exactly one representation. A core is

$$
C_j(p)=\frac{A_j(p)+iB_j(p)}{d_j},
\qquad A_j(p),B_j(p)\in\mathbb Z^{r_{j-1}\times r_j},
\qquad d_j\in\mathbb N.
$$

The backend also accepts a finite lazy sum of such trains with Gaussian-rational coefficients. It keeps these summands separate rather than introducing a large direct-sum bond. The operator uses an open-chain commutator MPO of bond dimension four, exact anchor shifts with $e^{\pm ik}$, the left exterior bond, and the fixed $q$ projection. Consequently its output has support bound $R+1$, including the exterior residual.

`quantize_cores` rounds numerical complex cores to dyadic entries without changing their bonds. This selects a particular exact trial; no closeness estimate to the original numerical tensor is needed to certify the selected trial. The subsequent projection, generator action, and contraction use exact arithmetic. There is no SVD truncation in the certificate path.

## Contraction

For two trains, strip off their scalar core denominators and initialize $E_0=(1)$. Their complex integer environment obeys

$$
E_j=\sum_{p=0}^{3}(A_j(p)+iB_j(p))^\dagger E_{j-1}
(\widetilde A_j(p)+i\widetilde B_j(p)).
$$

The final scalar divided by $\prod_j d_j\widetilde d_j$ is their exact inner product. The implementation performs this recurrence using two Python-integer arrays for the real and imaginary parts. Gaussian-rational summand coefficients are applied after each pair contraction. A per-certificate cache reuses conjugate and repeated pair contractions.

The code first projects the two independently supplied trials to $Q\mathcal H$, then constructs $\delta_ka$ and $\delta_kb$ at full support. Exact norms and mixed inner products of $a,b,\delta_ka,\delta_kb$, together with the source coefficients at $ZY$, give

$$
P=\eta\|a\|^2+\eta^{-1}\|u-\delta_ka\|^2,
\qquad
D=2\operatorname{Re}\langle u,b\rangle-\eta\|b\|^2-\eta^{-1}\|\delta_kb\|^2.
$$

The two independently evaluated defect norms satisfy the exact equality

$$
P-D=\eta^{-1}\bigl(\|u-\delta_ka-\eta b\|^2+\|\delta_kb+\eta a\|^2\bigr).
$$

The code also checks the complex skew-adjointness identity on the two trials and the exact energy orthogonality of both trials and both derivatives. Rational $t\ne0$ supplies $e^{ik}=(1-t^2+2it)/(1+t^2)$ and rational $\eta=4t^2z/(1+t^2)$. Returned exact rational endpoints therefore enclose the physical memory response at those parameters. Displayed finite binary64 endpoints are rounded outward; exact endpoints remain available if a value overflows binary64. The optional complex-response phase center and squared error bound are retained as well.

## Cost

For at most $s$ summands and maximum bond $D$ after the single operator application, contraction requires $O(s^2RD^3)$ integer arithmetic operations and an $O(D^2)$ working environment per pair, besides $O(sRD^2)$ stored cores and scalar caches. This is an arithmetic-operation estimate: integer bit lengths grow with support and core precision, so bit complexity is not constant per operation. The MPO increases each individual bond by at most four; the projection adds only rank-one density terms. No $4^R$ array is allocated in production.

This removes the coefficient-enumeration obstruction when trial bonds and summand counts stay controlled. Finding trials with small defects, and proving that their needed bonds remain manageable as $t\to0$, are separate unresolved tasks. Repeated uncompressed operator application may still cause bond or summand growth.

## Check

The retained [result](tensor-certificate-span64.json) contains two exact comparisons against the existing sparse certificate, using complex trials at support three and four, bonds two and three, and positive and negative rational momenta. All eleven shared exact scalar quantities agree; the full residual supports are four and five. The complete complex cross inner products also agree. Only this small reference check enumerates words.

The same run certified an unoptimized support-64, bond-two pair, retaining support 65, in about 1.26 seconds on the current machine. It used 380 pair contractions and no Pauli-word enumeration. Its large upper bound is expected for a random pair and is not a transport estimate. The exact cores and certificate are saved in [the trial archive](tensor-certificate-span64.trial.json.gz), so verification does not depend on regeneration of numerical random cores.

Reproduce the check and scalability probe with:

```sh
uv run research/ising-energy-diffusion/work/tensor_certificate.py --check --demo-span 64 --output research/ising-energy-diffusion/work/tensor-certificate-span64.json
```

Recompute the saved exact certificate with:

```sh
uv run research/ising-energy-diffusion/work/tensor_certificate.py --verify research/ising-energy-diffusion/work/tensor-certificate-span64.trial.json.gz
```

## Physical trial

The [tensor optimizer](tensor-optimizer.md) supplies separate complex primal and dual core arrays for the actual fixed-$q$ source $u=ZY$. The certificate loader rounds every core to 28 dyadic bits, projects both trials exactly, and computes their full exterior residuals. It writes exact rational endpoints and both defect norms, saves the exact core archive, and then reads the archive back and recomputes the complete certificate. Every retained archive passed this readback.

At $z=1$, the resulting enclosures are as follows; the displayed endpoints are rounded outward.

| $t$ | Support | Maximum input bond | Certified memory interval | Exact contraction time |
| --- | --- | --- | --- | --- |
| $1/2$ | [6](tensor-optimizer-span-six-bond-two-certificate.json) | 2 | $[0.3637176363,\ 0.9807981838]$ | 0.14 s |
| $1/2$ | [6](tensor-optimizer-span-six-bond-four-certificate.json) | 4 | $[0.4615639881,\ 0.7658868057]$ | 0.21 s |
| $1/2$ | [6](tensor-optimizer-span-six-bond-eight-certificate.json) | 8 | $[0.5341387837,\ 0.6819343403]$ | 0.54 s |
| $1/2$ | [8](tensor-optimizer-span-eight-bond-sixteen-certificate.json) | 16 | $[0.5774113338,\ 0.6379690082]$ | 4.87 s |
| $1/2$ | [10](tensor-optimizer-span-ten-bond-two-certificate.json) | 2 | $[0.3642095115,\ 0.9463800589]$ | 0.21 s |
| $1/2$ | [10](tensor-optimizer-span-ten-bond-sixteen-certificate.json) | 16 | $[0.5786341267,\ 0.6367252149]$ | 7.75 s |
| $1/2$ | [12](tensor-optimizer-span-twelve-bond-four-certificate.json) | 4 | $[0.4619633571,\ 0.7655067409]$ | 0.58 s |
| $1/4$ | [6](tensor-optimizer-quarter-span-six-bond-four-certificate.json) | 4 | $[0.2460455503,\ 2.1615101076]$ | 0.21 s |

Times measure a single exact certificate on the current machine and exclude archive verification. The original six numerical pairs agree with the exact objectives of the rounded trial to within $9.3\times10^{-12}$ in absolute value. After adding the two bond-16 pairs, the maximum difference across all eight cases is $3.91\times10^{-11}$. This agreement is a diagnostic of the floating objective, not an error allowance in the enclosure: each enclosure applies directly to its exact selected dyadic pair.

At support six and bond four, additional [24-bit](tensor-optimizer-span-six-bond-four-bits24-certificate.json) and [32-bit](tensor-optimizer-span-six-bond-four-bits32-certificate.json) roundings changed either physical endpoint by less than $1.5\times10^{-10}$ relative to the 28-bit result. The maximum numerator or denominator sizes among the reported certificate scalars were 709, 807, and 903 bits for core precisions 24, 28, and 32. Their measured contraction times were 0.28, 0.21, and 0.27 seconds; these short timings do not resolve a precision scaling law. At support twelve, bond four, and core precision 28, the input stores 2608 real or imaginary core integers and the largest reported scalar has 1470 bits. Core precision is consequently not the source of the retained interval width.

The support increase at fixed bond gave only small improvements in this batch, including the bond-16 continuation from support eight to ten, whereas bond growth improved the support-six interval. The smaller momentum case remains much broader. These outcomes demonstrate useful finite-parameter trials at moderate bond, but concern selected local optimization runs; they do not establish optimality at a fixed bond or an asymptotic bond requirement.

The [physical certificate index](tensor-physical-certificate.json) lists all exact result and trial archive paths. To certify a new numerical archive containing `primal_0`, …, `primal_R-1` and `dual_0`, …, `dual_R-1`, with companion metadata containing `span`, `t`, and `z`, use:

```sh
uv run research/ising-energy-diffusion/work/tensor_certificate.py --from-npz <core-archive.npz> --metadata <metadata.json> --bits 28 --output <certificate.json>
```

For example, the strongest enclosure in the initial eight-pair batch can be recomputed directly from [its exact archive](tensor-optimizer-span-ten-bond-sixteen-certificate.trial.json.gz):

```sh
uv run research/ising-energy-diffusion/work/tensor_certificate.py --verify research/ising-energy-diffusion/work/tensor-optimizer-span-ten-bond-sixteen-certificate.trial.json.gz
```

## Corewise trial

The [corewise quadratic optimizer](tensor-core-optimizer.md) subsequently refined four selected pairs while holding their support and bond limits fixed. The same certificate path rounded these new cores to 28 bits and saved and read back all four exact archives. The original trial archives and [initial index](tensor-physical-certificate.json) remain unchanged; the refinements have a [separate index](tensor-core-physical-certificate.json).

| $t$ | Support | Maximum input bond | Certified memory interval | Exact contraction time |
| --- | --- | --- | --- | --- |
| $1/2$ | [6](tensor-core-optimizer-span-six-bond-four-certificate.json) | 4 | $[0.4616525244,\ 0.7655710689]$ | 0.23 s |
| $1/2$ | [6](tensor-core-optimizer-span-six-bond-eight-certificate.json) | 8 | $[0.5341652793,\ 0.6818501230]$ | 0.54 s |
| $1/2$ | [8](tensor-core-optimizer-span-eight-bond-sixteen-certificate.json) | 16 | $[0.5782190532,\ 0.6372467928]$ | 4.71 s |
| $1/4$ | [6](tensor-core-optimizer-quarter-span-six-bond-four-certificate.json) | 4 | $[0.2460824733,\ 2.1613362920]$ | 0.23 s |

Here $z=1$ throughout, and the displayed endpoints are rounded outward. The maximum absolute difference between a reported floating objective and the exact objective of its rounded trial is $1.15\times10^{-11}$ within this four-case refinement batch. All four refined pairs improve both endpoints relative to their respective starting pair, but only modestly. The earlier support-ten, bond-16 pair still gives a tighter interval than the refined support-eight pair; the smaller-momentum interval also remains broad. These results constrain what was gained by the selected local optimization steps, without establishing a fixed-bond optimum or a diffusion limit.

For example, verify the refined support-eight pair with:

```sh
uv run research/ising-energy-diffusion/work/tensor_certificate.py --verify research/ising-energy-diffusion/work/tensor-core-optimizer-span-eight-bond-sixteen-certificate.trial.json.gz
```

## Two-core trial

The [two-core optimizer](tensor-two-core-optimizer.md) next compared bond caps 16 and 32 at support eight, starting both runs from the same final single-core pair at $t=1/2,z=1$. It also selected one support-eight pair at $t=1/4$ and one support-ten continuation at $t=1/2$, both with bond cap 32. The certificate backend rounded each selected pair to 28-bit cores and independently recomputed its exact saved archive. All four readbacks passed. Their results are kept in a [separate two-core index](tensor-two-core-physical-certificate.json), preserving both earlier indices.

| $t$ | Support | Maximum input bond | Certified memory interval | Exact contraction time |
| --- | --- | --- | --- | --- |
| $1/2$ | [8](tensor-two-core-optimizer-span-eight-cap-sixteen-certificate.json) | 16 | $[0.5782229512,\ 0.6372399951]$ | 8.02 s |
| $1/2$ | [8](tensor-two-core-optimizer-span-eight-cap-thirty-two-certificate.json) | 32 | $[0.5891452320,\ 0.6262911397]$ | 26.29 s |
| $1/4$ | [8](tensor-two-core-optimizer-quarter-span-eight-cap-thirty-two-certificate.json) | 32 | $[0.5111556288,\ 1.4281188645]$ | 26.54 s |
| $1/2$ | [10](tensor-two-core-optimizer-span-ten-cap-thirty-two-certificate.json) | 32 | $[0.5950843379,\ 0.6202225890]$ | 44.51 s |

Here $z=1$ throughout and displayed endpoints are rounded outward. The largest absolute floating-versus-exact objective difference in this batch is $6.96\times10^{-11}$, attained by the quarter-momentum dual objective. This also bounds the discrepancy across all sixteen physical pairs retained in the three stages above. The exact interval is computed for the selected dyadic cores themselves; numerical rank changes and SVD splitting in the optimizer introduce no unaccounted error into that certificate. The certificate still applies the full untruncated projected generator and retains support $R+1$.

For the selected common seed, allowing bond 32 narrows the support-eight interval substantially, while the cap-16 update changes it very little. The support-ten continuation improves it further and gives the tightest tensor interval retained here. These are finite-support, finite-parameter comparisons: they do not prove a fixed-rank optimum, identify the required rank as momentum vanishes, or provide the common positive limiting value needed for diffusion.

Recompute the support-ten result from [its exact archive](tensor-two-core-optimizer-span-ten-cap-thirty-two-certificate.trial.json.gz) with:

```sh
uv run research/ising-energy-diffusion/work/tensor_certificate.py --verify research/ising-energy-diffusion/work/tensor-two-core-optimizer-span-ten-cap-thirty-two-certificate.trial.json.gz
```

## Support continuation

The [quarter-momentum support continuation](tensor-support-continuation.md) extends the selected support-eight, bond-32 pair first to support ten and then to support twelve, keeping $t=1/4$, $z=1$, and the bond cap fixed. All rows use the fixed-$q$ memory normalization, source $u=ZY$, and factor $4g^2/\chi$. Thus $k=2\arctan(1/4)$ and $\eta=4/17$ throughout.

| Support | Maximum input bond | Certified memory interval | Exact contraction time |
| --- | --- | --- | --- |
| [10](tensor-support-continuation-quarter-span-ten-certificate.json) | 32 | $[0.5439924731,\ 1.3560715930]$ | 46.60 s |
| [12](tensor-support-continuation-quarter-span-twelve-certificate.json) | 32 | $[0.5496010307,\ 1.3447985954]$ | 91.52 s |

Both rows improve both endpoints of the complete-support-eight enclosure $[0.534018339467,1.382288782892]$ used in the [support/rank comparison](tensor-rank-bound.md). The second continuation improves the selected support-ten pair further, although the resulting interval remains broad. These computations demonstrate additional support benefit at this fixed scaled frequency and do not establish a limit as momentum vanishes.

Both selected pairs were rounded to 28-bit cores; the full residual spaces have support eleven and thirteen, respectively. Their exact archives passed readback. The maximum absolute floating-versus-exact objective difference in this continuation batch is $8.55\times10^{-11}$. Times above measure the first exact contraction with other research work active, excluding the separate readback. The [support-continuation index](tensor-support-physical-certificate.json) records the two new result and archive paths; all earlier indices remain unchanged.

Recompute the support-twelve result from [its exact archive](tensor-support-continuation-quarter-span-twelve-certificate.trial.json.gz) with:

```sh
uv run research/ising-energy-diffusion/work/tensor_certificate.py --verify research/ising-energy-diffusion/work/tensor-support-continuation-quarter-span-twelve-certificate.trial.json.gz
```

## Metric repair

The [graph-metric truncation repair](tensor-metric-truncation.md) next selected two further pairs at the unchanged $t=1/4$, $z=1$, support twelve, and raw bond cap 32. The first updates one central block in each trial; the second applies the single subsequent sweep. Both were rounded to 28-bit cores, certified with full residual support thirteen, and saved and read back exactly.

| Selected pair | Certified memory interval | Exact contraction time |
| --- | --- | --- |
| [One block](tensor-metric-truncation-probe-certificate.json) | $[0.5499170273,\ 1.3441365950]$ | 84.12 s |
| [One sweep](tensor-metric-truncation-sweep-certificate.json) | $[0.5548461754,\ 1.3352768661]$ | 75.52 s |

These are fixed-$q$ memory enclosures at $\eta=4/17$, with displayed endpoints rounded outward. Both selected pairs improve both endpoints of the earlier support-twelve pair. The two-case maximum absolute floating-versus-exact objective difference is $1.72\times10^{-10}$, attained by the first primal objective; for the final sweep it is below $2.87\times10^{-11}$. The [metric-repair index](tensor-metric-physical-certificate.json) records the exact outputs and archives, preserving every previous index and trial.

The narrower interval comes from changing the selected cores at fixed support and rank cap. The certificate verifies those chosen vectors; it does not establish a fixed-rank optimum or a uniform small-momentum estimate. The final interval remains broad.

Recompute the final pair from [its exact archive](tensor-metric-truncation-sweep-certificate.trial.json.gz) with:

```sh
uv run research/ising-energy-diffusion/work/tensor_certificate.py --verify research/ising-energy-diffusion/work/tensor-metric-truncation-sweep-certificate.trial.json.gz
```
