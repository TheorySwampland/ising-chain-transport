# Sharp source Abel bound under a bounded perturbation

Bounded zero-momentum Abel response gives a sharp linear, rather than quadratic, loss under a bounded bath perturbation. It permits source spectral mass of order $|k|$ to enter a much smaller frequency window. For the Ising energy this implies conditional tightness on the $|k|^{-3/2}$ time scale, with a bound on every limiting second moment. It does not imply diffusive-scale tightness or the required common memory limit.

## Homogeneous source criterion

Let $K_0$ be self-adjoint and let $u$ be a fixed vector. Define

$$
m_0(\rho)=\left\langle u,\frac{\rho}{\rho^2+K_0^2}u\right\rangle,
\qquad C=\sup_{\rho>0}m_0(\rho).
$$

The exact Rayleigh formula is

$$
m_0(\rho)=\sup_{\substack{v\in D(K_0)\\v\ne0}}
\frac{|\langle u,v\rangle|^2}
{\rho\|v\|^2+\rho^{-1}\|K_0v\|^2}.
$$

Taking the supremum in $\rho$ and minimizing its denominator gives

$$
\boxed{
C=\frac12\sup_{\substack{v\in D(K_0)\\v\ne0}}
\frac{|\langle u,v\rangle|^2}{\|v\|\,\|K_0v\|}.
}
\tag{1}
$$

A vector in $\ker K_0$ with nonzero source overlap makes both sides infinite; a zero numerator on that kernel contributes zero. Consequently $C<\infty$ is equivalent to the single homogeneous inequality

$$
\boxed{|\langle u,v\rangle|^2\le2C\|v\|\,\|K_0v\|.}
\tag{2}
$$

This is a condition on one source, not a coercivity estimate for every bath vector. In particular it allows arbitrarily slow vectors that are sufficiently orthogonal to the source. Boundedness only near $\rho=0$ is enough to make $C$ finite: for $\rho\ge\rho_0$, the bound $m_0(\rho)\le\|u\|^2/\rho_0$ covers the remaining range.

## Perturbed response

Let $K=K_0+E$, with bounded self-adjoint $E$ and $\|E\|\le\Delta$. The domains coincide. Put $m(\eta)=\langle u,\eta(\eta^2+K^2)^{-1}u\rangle$. Applying (2) and $\|K_0v\|\le\|Kv\|+\Delta\|v\|$ in its Rayleigh formula gives

$$
m(\eta)\le
\sup_{x\ge0}\frac{2C\eta(x+\Delta)}{\eta^2+x^2},
\qquad x=\|Kv\|/\|v\|.
$$

The maximum occurs at $x=\sqrt{\eta^2+\Delta^2}-\Delta$. Thus

$$
\boxed{
m(\eta)\le C\left[
\sqrt{1+(\Delta/\eta)^2}+\frac\Delta\eta\right].
}
\tag{3}
$$

For $\Delta\ll\eta$ the loss tends to one. For $\eta\ll\Delta$ it is of order $\Delta/\eta$, which is enough to obstruct the usual inference to the diffusive scale.

The numerical factor in (3) is sharp in the abstract class. For given $\eta,\Delta$, take

$$
K_0=\operatorname{diag}(\lambda,-\lambda),\quad
E=\operatorname{diag}(-\Delta,\Delta),\quad
u=(1,1)/\sqrt2,\quad
\lambda=\sqrt{\eta^2+\Delta^2}.
$$

Then $C=1/(2\lambda)$, and direct substitution gives equality. This finite example has a gapped unperturbed source, so it does not demonstrate a positive zero-frequency limit. The [Gaussian-source dyadic example](critical-transfer-counterexample.md) separately shows that the same divergent order can occur with a finite positive Abel limit and no source atom.

## Frequency-window broadening

Let $P_r=\mathbf1_{[-r,r]}(K)$. Every unit vector in its range satisfies $\|Kv\|\le r$. Equation (2) therefore gives

$$
\boxed{\|P_ru\|^2\le2C(r+\Delta).}
\tag{4}
$$

In particular the perturbed zero-frequency atom can be as large as $2C\Delta$. A bounded unperturbed source response does not itself reduce that error to order $\Delta^2$. The dyadic example creates an actual atom of order $k$ under an analytic perturbation of size $O(k)$, so the additive order in (4) cannot generally be improved.

For the actual projected Ising bath,

$$
\|K_k-K_0\|\le2\sqrt{d(k)},\qquad d(k)=4\sin^2(k/2),
$$

and $u=|ZY\rangle$ has norm one. Thus (4), under the unproved bounded-response assumption, gives only $O(r+|k|)$ source mass in a frequency window of radius $r$. The desired diffusive window has radius $r\asymp k^2$. This identifies a specific missing improvement: source-only criticality allows much more resonant weight than a regular joint diffusive profile.

## Conditional compactness at the critical time scale

Let $c=4g^2/\chi$, and suppose $M_q(0,\rho)=cm_0(\rho)\le D_+$ for every $\rho>0$. As noted after (2), boundedness near zero implies such a global bound after increasing the constant. This assumption remains unproved for the actual chain.

Set $s=\sqrt{d(k)}$, and rescale the normalized energy spectral measure by $s^{3/2}$. Its positive resolvent is

$$
G_k(z)=\frac1{z+s^{1/2}M_q(k,s^{3/2}z)}.
$$

Using (3) with $\Delta\le2s$ yields

$$
\begin{aligned}
1-zG_k(z)
&\le\frac{s^{1/2}}zM_q(k,s^{3/2}z)\\
&\le D_+\left(\frac{s^{1/2}}z+\frac4{z^2}\right),
\end{aligned}
\tag{5}
$$

where $\sqrt{1+r^2}\le1+r$ was used in the last step. Since the energy spectral measures are probabilities and

$$
1-zG_k(z)=\int\frac{v^2}{z^2+v^2}\,d\mu_k^{(3/2)}(v),
$$

equation (5) implies

$$
\limsup_{k\to0}\mu_k^{(3/2)}(|v|>R)\le\frac{8D_+}{R^2}.
\tag{6}
$$

Thus the rescaled measures are asymptotically tight. Every weak limiting probability measure $\nu$ has

$$
\int v^2\,d\nu(v)\le4D_+.
\tag{7}
$$

To see (7), first take a weak subsequential limit in (5) at fixed $z$, obtaining $1-zG_\nu(z)\le4D_+/z^2$. Multiply by $z^2$ and let $z\to\infty$; monotone convergence applies to $z^2v^2/(z^2+v^2)$. No convergence of the prelimit unbounded second moments is asserted.

This compactness statement strengthens the [critical freezing estimate](critical-corrector-transfer.md) by describing what can remain at the borderline scale. It does not identify a unique profile there. The sharp Gaussian comparison family has a nontrivial two-point limiting measure, while genuine diffusion would give a point mass at zero on this earlier scale. Neither (3) nor (7) controls the narrower $k^2$ frequency scale needed for the target.
