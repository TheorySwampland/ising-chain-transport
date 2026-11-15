# Explicit support bound for a residual certificate

The full projected Ising generator has a uniformly bounded coupling between successive Pauli-span shells, even though its within-shell norm grows with span. The inter-shell norm is exactly $\beta=2\sqrt2$. This gives an explicit local primal-dual family with uniformly vanishing defects on the joint scale, at support $R=O(k^{-2}\log(1/|k|))$. Its primal value is not known to approach a finite positive constant, so this construction does not prove diffusion. Its generic tensor rank is also exponentially large in $R$.

## Exact outward coupling

Let $\mathcal H_r$ be the anchored Pauli-word space of span at most $r$, and let $E_r$ be the orthogonal projection onto exact span $r$. Write $\delta_k^{\rm raw}=i[H,\cdot]_k$. Its only span-increasing terms come from the two exterior Ising bonds:

$$
V_r(k)=E_{r+1}\delta_k^{\rm raw}E_r
=e^{-ik}V_r^{\rm left}+V_r^{\rm right}.
\tag{1}
$$

Each exterior operation adds a $Z$ endpoint and applies $C_Z=i[Z,\cdot]$ to the old endpoint. It vanishes on $Z$ and maps $X\mapsto-2Y$, $Y\mapsto2X$. All onsite fields and interior bonds preserve or reduce the span. A reduction removes at most one endpoint, so the generator is block tridiagonal in exact span.

Let $A=\operatorname{span}\{X,Y\}$. Split the input according to its two endpoints: $AA$, $AZ$, $ZA$, and $ZZ$. On $AA$, the two exterior images have different endpoint types and are orthogonal. Their combined squared norm is eight times the input norm. On $ZZ$, both operations vanish. Inputs of types $AZ$ and $ZA$ each have one exterior image, of norm twice the input norm, and their images can overlap only in the $ZZ$ output sector. There Cauchy–Schwarz bounds the squared norm by eight times the sum of the two input squared norms. These sectors are orthogonal to the $AA$ images. Therefore, uniformly in $k$,

$$
\boxed{\|V_r(k)\|=2\sqrt2=: \beta.}
\tag{2}
$$

Equality follows from any $AA$ basis word, including $X$ at span one. Neither $g$ nor $h$ enters this coupling.

The complete squared singular spectrum is also elementary. Overlapping $AZ/ZA$ images pair one input of each type, and each resulting Gram block has diagonal entries four and off-diagonal modulus four. Its eigenvalues are zero and eight. Unpaired one-sided inputs give eigenvalue four. The multiplicities are

| Span $r$ | Eigenvalue $0$ | Eigenvalue $4$ | Eigenvalue $8$ |
| --- | ---: | ---: | ---: |
| 1 | 1 | 0 | 2 |
| 2 | 3 | 0 | 6 |
| $r\ge3$ | $2\cdot4^{r-2}$ | $2\cdot4^{r-2}$ | $5\cdot4^{r-2}$ |

Momentum changes phases inside the two-dimensional Gram blocks without changing these eigenvalues.

## Energy projection and finite section

Use the fixed $q$, $Q$, source $u=|ZY\rangle$, and factor $c=4g^2/\chi$ from the [finite-momentum certificate](finite-momentum-certificate.md). The projected generator is $\delta_k=Q\delta_k^{\rm raw}Q$ on $Q\mathcal H$. Group $Q\mathcal H_2$ into one initial block, followed by the exact-span blocks $r\ge3$. Since $q\in\mathcal H_2$, this grouping preserves the block-tridiagonal structure and the bound (2). The finite-rank projection changes only the initial block and cannot increase any exterior coupling norm.

For $R\ge2$, let $P_R$ project onto $Q\mathcal H_R$ and set

$$
\delta_{k,R}=P_R\delta_kP_R,
\qquad B_R=(1-P_R)\delta_kP_R.
$$

The finite matrix $\delta_{k,R}$ is skew-adjoint. The operator $B_R$ acts only on the exact-span-$R$ component and has norm at most $\beta$; its image has exact span $R+1$.

Define the finite-section resolvent vectors and trials

$$
x_+=(\eta-\delta_{k,R})^{-1}u,
\qquad x_-=(\eta+\delta_{k,R})^{-1}u,
$$

$$
a_R=\frac{x_--x_+}{2},\qquad
b_R=\frac{x_-+x_+}{2},\qquad
m_R=\Re\langle u,x_+\rangle.
\tag{3}
$$

Their interior defects vanish exactly. When the full generator is restored, the two defects are precisely $-B_Ra_R$ and $B_Rb_R$. Thus

$$
P_{k,\eta}(a_R)=m_R+\eta^{-1}\|B_Ra_R\|^2,
$$

$$
D_{k,\eta}(b_R)=m_R-\eta^{-1}\|B_Rb_R\|^2,
$$

$$
\boxed{
\Gamma_{k,\eta}(a_R,b_R)
=\frac{\|B_Rx_+\|^2+\|B_Rx_-\|^2}{2\eta}.
}
\tag{4}
$$

These are rigorous full-residual enclosures, not an assumption that compression preserves the physical response. They also show

$$
|M_q(k,\eta)-cm_R|\le c\Gamma_{k,\eta}(a_R,b_R).
\tag{5}
$$

The existing rectangular sparse optimizer can give tighter bounds than this particular finite-section family: it directly optimizes both objectives including the exterior penalty. Equation (3) is useful here because its support rate can be proved uniformly.

## Weighted resolvent estimate

On the initial block assign weight one, and on exact span $r\ge3$ assign weight $e^{\alpha(r-2)}$. Let $W_\alpha$ be this diagonal weight on the finite trial space. The within-block generator commutes with $W_\alpha$. Combining all outward blocks into a weighted shift $V$, whose norm is at most $\beta$, gives

$$
\|W_\alpha\delta_{k,R}W_\alpha^{-1}-\delta_{k,R}\|
\le\beta[(e^\alpha-1)+(1-e^{-\alpha})]
=2\beta\sinh\alpha.
\tag{6}
$$

This estimate has no dependence on the potentially large within-shell fields. Since the unweighted resolvent norm is at most $1/\eta$, a Neumann perturbation argument gives, whenever $2\beta\sinh\alpha<\eta$,

$$
\|W_\alpha x_\pm\|
\le\frac1{\eta-2\beta\sinh\alpha}.
$$

The source lies in the weight-one initial block. In particular,

$$
\|B_Rx_\pm\|
\le\frac{\beta e^{-\alpha(R-2)}}{\eta-2\beta\sinh\alpha}.
$$

Combining with (4) proves the explicit uniform certificate bound

$$
\boxed{
\Gamma_{k,\eta}(a_R,b_R)
\le\frac{\beta^2 e^{-2\alpha(R-2)}}
{\eta(\eta-2\beta\sinh\alpha)^2}.
}
\tag{7}
$$

For example, $\alpha=\operatorname{arsinh}(\eta/(4\beta))$ yields

$$
\boxed{
\Gamma_{k,\eta}(a_R,b_R)
\le\frac{4\beta^2}{\eta^3}
\exp\!\left[-2\operatorname{arsinh}\!\left(\frac\eta{4\beta}\right)(R-2)\right].
}
\tag{8}
$$

All weighted manipulations above occur on a finite space. No unbounded-weight domain assumption is needed.

## Explicit joint-scale family

Fix a scaled-frequency interval $I=[z_-,z_+]\subset(0,\infty)$, put $d(k)=4\sin^2(k/2)$, and let $\eta_0=d(k)z_-$. For any desired physical width $\epsilon(k)>0$, choose

$$
R(k,I)=2+\left\lceil
\frac{\bigl[\log(4c\beta^2/(\epsilon(k)\eta_0^3))\bigr]_+}
{2\operatorname{arsinh}(\eta_0/(4\beta))}
\right\rceil.
\tag{9}
$$

Use this common support in (3) for every $z\in I$ and $\eta=d(k)z$. In (7), take $\alpha=\operatorname{arsinh}(\eta_0/(4\beta))$. The denominator $\eta-\eta_0/2$ is at least $\eta/2$, so

$$
\sup_{z\in I}c\Gamma_{k,d(k)z}(a_R,b_R)\le\epsilon(k),
\qquad
\sup_{z\in I}|M_q(k,d(k)z)-cm_R(k,d(k)z)|\le\epsilon(k).
\tag{10}
$$

For $\epsilon(k)=d(k)^p$, $p>0$, the support is $O(k^{-2}\log(1/|k|))$. The two squared defect norms sum to at most $d(k)z_+\epsilon(k)/c=O(d(k)^{p+1})$. Each defect is therefore $O(|k|^{p+1})=o(|k|)$, uniformly on $I$. This explicitly fulfills the defect condition in the joint variational theorem without assuming diffusion.

The missing condition is the common finite positive primal limit. Neither (7) nor (10) implies it: generally $m_R\le1/\eta$, which permits divergence on the joint scale. The original target is now equivalently the finite-matrix statement $cm_{R(k,I)}(k,d(k)z)\to D\in(0,\infty)$ uniformly on each $I$, with the deterministic support choice (9). This is a quantitative finite-section reduction, not a proof of that limit.

For rational $t=\tan(k/2)$ and rational $\eta$, (3) is an explicit Gaussian-rational linear solve. Its Pauli dimension is $3\cdot4^{R-1}-1$ after removing the energy direction. An unrestricted tensor representation can require bond of order $4^{R/2}$. The theorem gives no efficient low-rank construction. The [support-cost example](support-cost-example.md) further shows that locality and a finite positive response alone do not allow a universal support scale $o(\eta^{-1})$ for tight local primal-dual certificates.

## Check

[support_resolvent_bound.py](support_resolvent_bound.py) verifies the exact outward Gram blocks through span seven at phases $1$ and $(3+4i)/5$, using Gaussian integers. All fourteen checks reproduce the full spectrum above. Four small finite-section calculations check the interior cancellation and both boundary endpoint identities through span four, with largest floating identity error $3.6\times10^{-15}$. The [retained data](support-resolvent-bound-check.json) separate these checks from optimized physical-response evidence.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/support_resolvent_bound.py
```
