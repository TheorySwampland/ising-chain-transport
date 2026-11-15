# Composite-energy propagation from locality

Date: 2026-11-15. Status: rigorous pre-collision comparison and a quantitative limitation of the locality route. The result uses the exact dynamics and the product trace. It assumes neither diffusion nor Gaussian hydrodynamics.

## Result

For two or three energy clusters initially separated by a distance $d$, their projected propagation can be compared with the symmetrized tensor product of the exact single-energy response. For comparable gaps, locality gives an exponentially small error up to times of order $d$. It does not give control up to times of order $d^2$.

More precisely, for a normalized basis cluster of diameter $O(d)$, the difference of the two propagation columns has an $\ell^2$ bound of the form

$$
\|G_m(k,t)\delta_x-F_m(k,t)\delta_x\|_{\ell^2}
\le C_m\sqrt d\,e^{-c\mu d},
\qquad 0\le t\le c d/v,
\quad m=2,3.
\tag{1}
$$

Here $G_m$ is the actual composite-energy compression, $F_m$ is the independent symmetrized comparison defined below, and $v$ is a Lieb–Robinson velocity. The estimate is uniform in total momentum $k$. Both propagators are contractions. Integrating (1) and using the contraction bound for later times gives

$$
\boxed{
\eta\left\|\int_0^\infty e^{-\eta t}
[G_m(k,t)-F_m(k,t)]\delta_x\,dt\right\|
\le C_m\sqrt d\,e^{-c\mu d}+2e^{-c\eta d/v}.
}
\tag{2}
$$

Consequently this argument controls the normalized Laplace comparison when $\eta d\to\infty$. The hydrodynamic regime $\eta d^2=O(1)$ instead has $\eta d\to0$, where the second term in (2) does not become small. This is a limitation of the derived estimate, not proof that actual factorization fails on the hydrodynamic scale.

## Definition and exact multiplicativity

Use the onsite-assigned density

$$
q_x=Z_xZ_{x+1}+gX_x+hZ_x,
\qquad \chi=1+g^2+h^2.
$$

For ordered positions $x=(0,x_2,\ldots,x_m)$ whose consecutive gaps are at least four, define

$$
A_x=\chi^{-m/2}\prod_{a=1}^m q_{x_a}.
$$

These are orthonormal vectors in each momentum fluctuation space: their separated anchored Pauli clusters identify every position and local Pauli choice uniquely. Let $P_m$ be the projection onto their closed span, using $m=2$ or $3$. The composite propagator is the corresponding compression of $\alpha_t$; in matrix conventions convenient for the calculation,

$$
G_m(k,t;y,x)
=\chi^{-m}\sum_z e^{-ikz}
\tau\!\left(\alpha_t\!\left(\prod_aq_{x_a}\right)
\prod_aq_{z+y_a}\right).
\tag{3}
$$

The first configuration index is the target and the second is the source. Relabeling $k$ by $-k$ converts the phase in (3) to the earlier note's inner-product convention and does not change any norm estimate below. Unitarity gives $\|G_m(k,t)\|\le1$.

There is no approximation in the operator identity

$$
\alpha_t\!\left(\prod_aq_{x_a}\right)=\prod_a\alpha_t(q_{x_a}).
\tag{4}
$$

The evolved factors also commute with one another, since their initial factors commute and $\alpha_t$ is an automorphism. What requires control is factorization of their overlaps with the unevolved target clusters in (3). Equation (4) alone does not factor these multi-time correlations.

## Independent comparison

Put

$$
c(x,t)=\tau(\alpha_t(q_0)q_x),
\qquad
f(p,t)=\frac1\chi\sum_xe^{-ipx}c(x,t).
$$

The single-energy susceptibility Hilbert space gives $|f(p,t)|\le1$. Its convolution operator on $\ell^2(\mathbb Z)$ is therefore a contraction. Take its $m$-fold tensor product, restrict to symmetric tensors, pass to fixed total momentum, and compress to configurations with gaps at least four. The resulting contraction $F_m(k,t)$ has kernel

$$
F_m(k,t;y,x)
=\chi^{-m}\sum_z e^{-ikz}
\sum_{\pi\in S_m}\prod_{a=1}^m
c(z+y_{\pi(a)}-x_a,t).
\tag{5}
$$

The sum over permutations is essential. It includes exchange of identical energy factors; a direct ordered product alone is not the independent-packet comparison after the packets overlap. No Gaussian or stochastic assumption enters the definition of $F_m$: it is a comparison operator formed from the exact, still unknown, single-energy response.

Before symmetrization and restriction to ordered configurations, the relative-momentum multipliers are

$$
f(k+p,t)f(-p,t)
\quad(m=2),
$$

and

$$
f(k+p,t)f(q-p,t)f(-q,t)
\quad(m=3).
\tag{6}
$$

These products are not replaced by heat kernels anywhere in this argument.

## Local approximation

For $R\ge0$, let $\mathbb E_R$ be the product-trace conditional expectation onto $[-R,R+1]$, and set

$$
a_R(t)=\mathbb E_R\alpha_t(q_0).
$$

The standard Lieb–Robinson local-approximation estimate gives constants $C,\mu,v>0$, depending only on the fixed interaction, for which

$$
\|\alpha_t(q_0)-a_R(t)\|_\infty
\le C e^{-\mu(R-v|t|)}.
\tag{7}
$$

This use of a trace conditional expectation is covered by the local-approximation construction in [Nachtergaele–Sims–Young, arXiv:1810.02428v2, §4](https://arxiv.org/html/1810.02428v2#S4). The finite-range interaction here satisfies its locality assumptions. Only (7) is imported; the composite and scale estimates below are derived explicitly.

Let $d$ be the smallest source gap and $D=x_m$ its diameter. Choose $R$ with $2R+4\le d$. The intervals supporting $T^{x_a}a_R$ are then disjoint and separated far enough that no target density $q_{z+y_b}$ can meet two of them. Every factor has zero trace. Product-state factorization therefore shows that

$$
\tau\!\left(\prod_aT^{x_a}a_R(t)\prod_aq_{z+y_a}\right)
=\sum_{\pi\in S_m}\prod_a
\tau\!\left(T^{x_a}a_R(t)q_{z+y_{\pi(a)}}\right).
\tag{8}
$$

To justify (8), any nonzero term must match every source interval to a target density. An unmatched source or target contributes its zero mean as a disconnected factor. A target cannot bridge source intervals, and distinct targets do not overlap. With the sources and targets ordered on the line, only the order-preserving matching can actually be nonzero in this truncated geometry. Writing the full permutation sum makes the comparison consistent with (5) after the truncation is removed.

Thus the projected truncated product is exactly the symmetrized independent kernel formed from $c_R(x,t)=\tau(a_R(t)q_x)$. The next step controls the truncation in the fluctuation norm, including the translation sum.

## Fluctuation-norm error

For any centered observable $b$ supported on an interval of length $\ell$, product-trace factorization and Cauchy–Schwarz give, uniformly in $k$,

$$
\|b\|_k^2
=\sum_z e^{-ikz}\tau(b^\dagger T^zb)
\le(2\ell-1)\|b\|_2^2.
\tag{9}
$$

There are at most $2\ell-1$ potentially nonzero summands; outside the overlap interval, both centered factors have independent support. Centering a local increment can only decrease its ordinary tracial $L^2$ norm.

Define $P_n(t)=\prod_aT^{x_a}a_n(t)$. Conditional expectations are operator-norm contractions, and (7) implies

$$
\|P_n(t)-P_{n-1}(t)\|_\infty
\le C_m e^{-\mu(n-v|t|)}.
$$

The increment has support contained in an interval of length $D+2n+2$. Telescope the centered increments, use (9), and sum their exponentially decaying tail. This yields

$$
\boxed{
\left\|\alpha_t(A_x)-\chi^{-m/2}P_R(t)\right\|_k
\le C_m\sqrt{D+R+1}\,e^{-\mu(R-v|t|)}.
}
\tag{10}
$$

Both endpoints in (10) are centered: the exact product has zero trace by invariance, and the truncated product has zero trace because its source intervals are disjoint. Intermediate $P_n$ need not be centered once their supports overlap; this is why the telescoping argument centers each increment rather than incorrectly applying (9) to an uncentered tail.

Projection onto the orthonormal target-cluster basis cannot increase the norm. Thus (10) bounds the entire target-separation column error in $\ell^2$, not just a single four- or six-point correlation.

The same shell argument with $m=1$ gives

$$
\sup_p|f_R(p,t)-f(p,t)|
\le \delta_R(t),
\qquad
\delta_R(t)=C\sqrt{R+1}\,e^{-\mu(R-v|t|)}.
\tag{11}
$$

The tensor-product telescoping identity then bounds the difference between the two independent comparison operators by

$$
\|F_{m,R}(k,t)-F_m(k,t)\|
\le m\delta_R(t)[1+\delta_R(t)]^{m-1}.
\tag{12}
$$

Combining (8), (10), and (12) proves a precise general comparison. When $D\le C_0d$, take $R=\lfloor(d-4)/2\rfloor$ and $0\le t\le R/(2v)$. The powers of $\delta_R$ are absorbed into a constant, and the result reduces to (1), with positive constants independent of $d,k,t$.

## Laplace and packet scale

For every later time both $G_m$ and $F_m$ remain contractions, so their column difference is at most two. Split the Laplace integral at $T=R/(2v)$. The early part is bounded by (1), while the late part is at most $2e^{-\eta T}/\eta$. This proves (2).

The normalized sine packets used in [the slow-sector construction](slow-sector.md) are finite superpositions of such source clusters. If their gaps are of order $L$, the number of source configurations is $O(L^{m-1})$, and their $\ell^1$ coefficient norm is at most $O(L^{(m-1)/2})$. Summing the early column estimates gives

$$
\eta\left\|\int_0^\infty e^{-\eta t}(G_m-F_m)v_L\,dt\right\|
\le C_m L^{m/2}e^{-c\mu L}+2e^{-c\eta L/v}.
\tag{13}
$$

Reflection of the construction obeys the same estimate; antisymmetrization changes only the constant. Thus the limitation also applies to the reflection-odd triple packets relevant to the current sector.

The two important regimes differ:

| Regime | Time or frequency scale | What the bound proves |
| --- | --- | --- |
| Separated-cluster locality | $t\ll L$, or $\eta L\to\infty$ | Tensor-product comparison error vanishes. |
| Hydrodynamic packet scale | $t\asymp L^2$, or $\eta L^2\asymp1$ | The uncontrolled late-time term stays order one. |

For the unnormalized resolvent error to vanish, even $\eta L\to\infty$ must be strengthened enough to absorb the prefactor $1/\eta$, for example by requiring $\eta L$ to dominate $\log(1/\eta)$. Taking separation to infinity at each fixed time and then taking time to infinity cannot replace a joint estimate with $t\asymp L^2$.

## Current-resolvent consequence

There is a related quantitative reason why finite Krylov contact zeros do not immediately yield uniform low-frequency control. For any fixed local observable $b$, locality and the trivial norm bound imply

$$
\begin{aligned}
&\left\|\eta\int_0^\infty e^{-\eta t}
\bigl[\alpha_t(b)-\mathbb E_R\alpha_t(b)\bigr]dt\right\|_\infty\\
&\hspace{2em}\le C_b e^{-\mu R/2}
+2\|b\|_\infty e^{-\eta R/(2v)}.
\end{aligned}
\tag{14}
$$

This follows by the same split at $R/(2v)$. The normalized resolvent has a guaranteed localization length of order $v/\eta$, rather than $1/\sqrt\eta$. Consequently its locality-based momentum analyticity strip shrinks on the scale $\eta$, while hydrodynamic momenta are of order $\sqrt\eta$. The exact finite-order cubic form factor in [the coupling note](multipacket-coupling.md) remains valid, but this locality estimate supplies no uniform bound on its resummed quotient at those momenta.

Equation (14) concerns the full dynamics; projection-dependent finite-rank terms must still be retained when using it inside a bath resolvent. It is not a replacement for the exact curvature Ward identity.

## Limitation and continuation

The independent comparison already contains the exact unknown single-energy response $f$. Even a successful factorization theorem would not by itself determine its diffusive scaling. A proof that the relevant connected collision contribution becomes negligible, or can be consistently resummed, would be genuinely additional dynamical information.

Merely assuming that the full evolved observable remains localized on a $\sqrt t$ scale would be substantially stronger than the desired statement about its energy two-point function. It is not justified by the target proposition. A useful improvement should instead control the projected composite correlations or their connected collision kernel, while allowing the rest of the operator to spread.

No obstruction to diffusion has been established here. The negative finding is specific and quantitative: locality, automorphism multiplicativity, product-state factorization, and boundedness yield the scale $\eta L$, and do not reach the required scale $\eta L^2$. A cluster-scattering argument that invokes only these ingredients leaves the hydrodynamic-time interval uncontrolled.
