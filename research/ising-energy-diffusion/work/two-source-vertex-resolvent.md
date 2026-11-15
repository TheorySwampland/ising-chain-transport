# Resolvent of the isolated two-source vertex

Date: 2026-11-15. Status: an exact finite-rank bath-response formula using the actual Ising zero-momentum generator and the two unresolved short source pairs. It gives a sufficient diffusive-scale stability condition for this isolated vertex. The other momentum-dependent bath channels of the physical chain are not included in that deformation.

## Actual local channel

Use the physical current $j=g(YZ-ZY)$ and define

$$
p_1=XIZ-ZIX,\quad p_2=XZZ-ZZX,\qquad
q_1=XIY+YIX,\quad q_2=XZY+YZX.
$$

Each pair is orthogonal with squared norm two. The isometries $U,V:\mathbb C^2\to\mathcal H$, with $Ue_i=p_i/\sqrt2$ and $Ve_i=q_i/\sqrt2$, obey

$$
CU=gV,\qquad CV=gU.
\tag{1}
$$

Thus their four-dimensional direct sum reduces $C$, with local component $C_b=g(UV^\dagger+VU^\dagger)$. The $p_i$ have even $Y$ parity and odd reflection; the $q_i$ have odd $Y$ parity and even reflection. Both spaces are energy orthogonal. The [source classification](local-source-range.md) and [adjoint classification](adjoint-short-source-range.md) exclude a nonzero finite-local inverse for either relevant pair. They do not determine the spectral measures.

Let $K=L_0|_{q^\perp}$ be the energy-removed zero-momentum bath, where $q=ZZ+gX+hZ$, and set

$$
R_0(\eta)=(\eta-iK)^{-1},\qquad
P_\eta=U^\dagger R_0(\eta)U,\quad Q_\eta=V^\dagger R_0(\eta)V,
$$

$$
a_\eta=-\delta(\eta^2-\delta^2)^{-1}j,\qquad
\alpha_\eta=U^\dagger a_\eta,\qquad \delta=iK.
\tag{2}
$$

This is the canonical first corrector, distinct from the jointly optimized first trials in the numerical remainder comparison.

## Exact finite matrix formula

Switch on only this local bath component:

$$
K_s^b=K+sC_b,\qquad
m_j^b(s,\eta)=\langle j,(\eta-iK_s^b)^{-1}j\rangle.
\tag{3}
$$

For every real $s$ and $\eta>0$, the scalar is real and

$$
\boxed{
m_j^b(s,\eta)-m_j(\eta)
=s^2g^2\alpha_\eta^\dagger Q_\eta^{1/2}
\left(I+s^2g^2Q_\eta^{1/2}P_\eta Q_\eta^{1/2}\right)^{-1}
Q_\eta^{1/2}\alpha_\eta\ge0.}
\tag{4}
$$

Both $P_\eta,Q_\eta$ are positive definite two-dimensional matrices. No expansion in $s/\eta$ is used.

Reflection gives $U^\dagger R_0V=0$ and $V^\dagger R_0j=0$. Linear $Y$ parity anticommutes with $K$, so the same-parity matrix elements are

$$
P_\eta=U^\dagger\frac{\eta}{\eta^2+K^2}U,\qquad
Q_\eta=V^\dagger\frac{\eta}{\eta^2+K^2}V.
\tag{5}
$$

The opposite-parity current matrix elements satisfy

$$
U^\dagger R_0j=-\alpha_\eta,\qquad
j^\dagger R_0U=\alpha_\eta^\dagger.
\tag{6}
$$

Eliminating the even-reflection sector of $\eta-iK_s^b$ adds $s^2g^2UQ_\eta U^\dagger$ to the odd-reflection inverse denominator. Its finite-rank inverse is

$$
R_{\rm odd}^b=R_{\rm odd}^0-s^2g^2R_{\rm odd}^0UQ_\eta^{1/2}
(I+s^2g^2Q_\eta^{1/2}P_\eta Q_\eta^{1/2})^{-1}
Q_\eta^{1/2}U^\dagger R_{\rm odd}^0.
$$

Inserting (6) proves (4). The opposite signs in (6) make the current scalar increase. This sign uses the specific reflection and $Y$ sectors.

## Diffusive-scale condition

For the canonical local descendant $z_\eta=gV\alpha_\eta$, (4) gives

$$
\boxed{0\le m_j^b(s,\eta)-m_j(\eta)
\le s^2g^2\alpha_\eta^\dagger Q_\eta\alpha_\eta
=s^2m_{z_\eta}(\eta).}
\tag{7}
$$

Consequently

$$
\boxed{\eta m_{z_\eta}(\eta)\longrightarrow0}
\tag{8}
$$

implies $m_j^b(s,s^2z)-m_j(s^2z)\to0$ uniformly on compact positive $z$ intervals. The bound is $(1/z)\eta m_{z_\eta}(\eta)$ on that path. If also $m_j(\eta)\to\chi D\in(0,\infty)$, the isolated finite-rank bath deformation has the same joint memory limit. This does not establish the missing zero-momentum limit.

One sufficient condition for (8) is bounded $\alpha_\eta$ together with $V^\dagger P_0V=0$. Then $\eta Q_\eta\to0$ in matrix norm by spectral calculus on the finite source space. No convergence rate is needed when the coefficients are bounded. Neither condition is established here.

A quantitative version combines input coefficient regularity with output spectral regularity. Suppose the punctured input window is $O(r^\gamma)$ and first current criticality holds. The [selected coefficient bound](excluded-source-spectral-criterion.md) gives $\|\alpha_\eta\|^2=O(\eta^{\gamma-1})$ for $0<\gamma<1$, $O(\log^2(1/\eta))$ at $\gamma=1$, and $O(1)$ for $\gamma>1$. If the full output window is $O(r^\zeta)$, $0<\zeta<2$, then $\|Q_\eta\|=O(\eta^{\zeta-1})$. Hence (8) follows from $\gamma+\zeta>1$ for $\gamma<1$, or any $\zeta>0$ for $\gamma\ge1$. These are sufficient conditions, not measured or proved Ising exponents. The input invariant part is irrelevant to the canonical corrector; the output invariant part matters.

For completeness, the dyadic coefficient estimate uses the spectral cross measure between $U$ and $j$. Current criticality implies current window mass $O(r)$, so the operator norm of that cross measure on a dyadic band of size $r$ is $O(r^{(1+\gamma)/2})$. The multiplier in $a_\eta$ is bounded by $1/r$ above $\eta$ and by $r/\eta^2$ below it. Summing both geometric tails gives the three displayed coefficient rates; the invariant component contributes zero. The output response bound follows by the same split with multiplier $\eta/(\eta^2+r^2)$.

## Invariant output and the transfer curve

Conditionally suppose

$$
\alpha_\eta\to\alpha_0,\qquad P_\eta\to P_*<\infty,\qquad
\eta Q_\eta\to W:=V^\dagger P_0V.
\tag{9}
$$

On $\eta=s^2z$, continuity of the positive two-dimensional formula gives

$$
\boxed{
m_j^b(s,s^2z)-m_j(s^2z)
\longrightarrow
g^2\alpha_0^\dagger W^{1/2}
\left(zI+g^2W^{1/2}P_*W^{1/2}\right)^{-1}
W^{1/2}\alpha_0.}
\tag{10}
$$

This is nonzero when $W^{1/2}\alpha_0\ne0$ and generally depends on $z$. By contrast, bounded coefficients alone give

$$
\eta m_{z_\eta}(\eta^{2/3})
\le g^2\eta^{1/3}\|\alpha_\eta\|^2\longrightarrow0,
$$

even with $W\ne0$. Thus the same short channel can satisfy the weaker transfer-curve condition without losing its possible diffusive-scale invariant contribution. No actual Ising invariant weight is asserted.

## Scope in the full chain

The finite channel $C_b$ is an actual summand of $C$, and the zero-momentum bath is the actual bath. The physical momentum-dependent bath also contains $C-C_b$, the cosine vertex, and the moving energy projection. These alter the form factors and need not preserve the unperturbed reflection blocks used in (4). Removing $C_b$ from that family does not justify using unchanged $P_\eta,Q_\eta,\alpha_\eta$.

A full-chain application requires the corresponding dressed finite matrix elements under the remaining momentum deformation, or uniform control of their changes on $\eta\sim s^2$. The existing source-only counterexamples rule out replacing that step by zero-momentum regularity alone. The formula identifies the isolated short channel's contribution and distinguishes its diagonal diffusive condition from the weaker transfer-curve estimate. It supplies no proof or counterexample for the specified diffusion proposition.

The subsequent [physical update](physical-two-source-resolvent.md) retains those dressed matrix elements, the cosine term, and the moving projection, and gives sufficient selected Schur conditions. The [dressed resonance comparison](dressed-source-symmetry-counterexample.md) shows why those conditions do not follow from the earlier input regularity, even with a positive initial Green–Kubo value. A [single actual-chain certificate](dressed-local-vertex-computation.md) bounds the finite-point physical effect while leaving its sign unresolved.
