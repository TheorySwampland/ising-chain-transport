# Tensor certificate

[tensor_certificate.py](tensor_certificate.py) evaluates the [finite-momentum primal-dual enclosure](finite-momentum-certificate.md) directly on complex tensor trains, using exact integer contractions and rational scalars. Together with [tensor_operator.py](tensor_operator.py), this removes enumeration of the $3\,4^{R-1}$ anchored Pauli coefficients from finite-support certification. It does not construct a useful small-momentum trial family or prove a diffusion limit.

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
