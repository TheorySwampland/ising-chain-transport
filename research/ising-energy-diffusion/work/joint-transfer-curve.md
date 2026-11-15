# A single frequency curve for joint correctors

The [balanced representation](balanced-descendant.md) and [joint certificate](descendant-certificate.md) reduce the next sufficient transfer estimate to one frequency curve. A bound over the entire two-frequency wedge is unnecessary. Define

$$
s=2|\sin(k/2)|,\qquad
\eta=s^{3/2},\qquad \rho=s,
\qquad C=\mathsf T_-,\quad j=g(YZ-ZY),
$$

$$
\boxed{K(s)=\inf_{a,b\in D(\delta_0)}
\left[
s^{3/2}\|a\|^2+s^{-3/2}\|j-\delta_0a\|^2
+s^{5/2}\|b\|^2+s^{1/2}\|Ca-\delta_0b\|^2
\right].}
\tag{1}
$$

This is the joint cost with $\lambda=1$. A uniform bound on $K(s)$ as $s\downarrow0$ implies physical energy freezing for every time scale $T=o(s^{-7/4})$. The same selected pair at each $s$ controls all smaller times; no canonical first corrector or consistency across a second frequency variable is required. The bound on $K(s)$ is not established.

Since $K(s)\ge m_j(s^{3/2})$, such a uniform bound would also supply the initial current-criticality assumption. It does not presuppose a separate proof of that assumption.

## Exact displacement estimate

The balanced family retains the physical density exactly:

$$
E_k=ZZ+\cos(k/2)(gX+hZ),\qquad
\widehat L_kE_k=-\operatorname{sgn}(k)sj.
$$

For $0<s\le1$, its perturbation satisfies

$$
\widehat L_k-L_0=\operatorname{sgn}(k)sC+R_k,
\qquad \|R_k\|\le gs^2,
\qquad \|\widehat L_k-L_0\|\le4gs.
$$

For arbitrary graph-domain trials $a,b$, let $r=j-\delta_0a$ and $v=Ca-\delta_0b$. Two exact integrations give

$$
\begin{aligned}
\|(e^{it\widehat L_k}-I)E_k\|
\le s\big[&(2+gs^2|t|)\|a\|+|t|\|r\|\\
&+s(2+4gs|t|)\|b\|+s|t|\|v\|\big].
\end{aligned}
$$

Weighted Cauchy–Schwarz with the four terms in (1), followed by their joint infimum, proves the unconditional bound

$$
\boxed{\begin{aligned}
\sup_{|t|\le T}\|(e^{it\widehat L_k}-I)E_k\|^2
\le K(s)\big[&s^{1/2}(2+gs^2T)^2\\
&+s^{3/2}(2+4gsT)^2+2s^{7/2}T^2\big].
\end{aligned}}
\tag{2}
$$

Taking the infimum does not assume a local optimizer. For each fixed positive $s$, local Pauli trials are dense in the two graph norms, and $C$ is bounded. They therefore approximate the full infimum. The exact four-defect dual in the certificate note supplies finite upper and lower bounds on this same $K(s)$.

If $K(s)\le K_+$ for sufficiently small $s$, every term on the right of (2) tends to zero when $T=o(s^{-7/4})$. The exact susceptibility correction gives

$$
\sup_{|t|\le T}\left|\frac{S(k,t)}\chi-1\right|
\le\frac{(g^2+h^2)s^2}{4\chi}
+\frac1{\sqrt\chi}
\sup_{|t|\le T}\|(e^{it\widehat L_k}-I)E_k\|.
\tag{3}
$$

Thus the specified symmetric-density correlation has the same freezing conclusion. No replacement of $E_k$ by a fixed vector creates a time-amplified source error.

## What the curve requires

The frequency relation is

$$
\boxed{\rho=\eta^{2/3}.}
\tag{4}
$$

For $0<\eta\le1$ it lies inside the earlier sufficient wedge $\rho\ge\eta^2$, but controlling the rest of that wedge is not part of this criterion. Each bounded-cost pair obeys

$$
\|a\|=O(s^{-3/4}),\quad
\|r\|=O(s^{3/4}),\quad
\|b\|=O(s^{-5/4}),\quad
\|v\|=O(s^{-1/4}).
$$

In particular the second residual need not tend to zero in absolute norm. Its weighted cost is the relevant quantity. Requiring both residuals to vanish would impose an additional condition not used in (2).

Every uniformly bounded descendant component is harmless on this curve, even if it has an invariant part: $\eta m_w(\rho)\le(\eta/\rho)\|w\|^2=\eta^{1/3}\|w\|^2$. The [exact local inverse](local-source-inverse.md) now gives the stronger $O(\eta^{5/3})$ weighted bound for the forced bounded $XY+YX$ contact, and controls a finite local block even with growing coefficients. The larger remainder still requires a dynamical estimate.

The [contact primitive](relative-current-contact.md) and [Dirichlet Green bound](relative-current-green.md) sharpen those channel estimates. With the new local inverse included, the [stress-source normal form](stress-channel-reduction.md) gives an exact combined remaining source whose weighted Abel square root differs from the full descendant's by $O(\eta^{1/3})$ under the first critical bound. This is an equivalent source target along the curve, not a proof of its uniform boundedness. The [frequency-window reduction](corrector-frequency-window.md) gives a further selected-source localization under the same initial assumption.

For rational arithmetic one can set $s=q^2$, with rational $q>0$. Then $\eta=q^3$, $\rho=q^2$, and every joint functional and defect norm is rational for rational trials. The moderate points $q=1$ and $q=2/3$ correspond to $(\eta,\rho)=(1,1)$ and $(8/27,4/9)$. No numerical approximation of the physical momentum is needed to evaluate these zero-momentum joint costs.

The [positive Schur representation](joint-source-schur.md) gives a complementary analytic description of $K(s)$: along (4), the missing estimate is stability of a particular local-source matrix element to order $O(\eta)$ under the positive descendant penalty. It is not a uniform operator estimate on the balanced channel, which the [slow-sector construction](odd-current-slow-sector.md) excludes.

## Limitation

A finite set of exact values of $K(s)$ does not prove that it stays bounded as $s\downarrow0$. Moreover, a bounded $K(s)$ would still not imply diffusion or identify a finite positive diffusion constant. The [second-vertex comparison family](second-vertex-counterexample.md) satisfies even the stronger full two-parameter corrector condition and has nontrivial motion at the $7/4$ scale. The curve reduction removes an unnecessary parameter-uniformity burden while preserving that intrinsic limitation.
