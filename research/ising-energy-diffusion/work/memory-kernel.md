# Exact reduction to a projected current resolvent

Date: 2026-11-15. Status: analytic derivation and conditional theorem; the required long-time estimate is unproved for the specified Hamiltonian. This note addresses the fixed proposition in [the input](../input/64-ising-energy-diffusion.md), using the infinite-volume dynamics throughout. It does not replace the target with a finite-volume or stochastic problem.

## Result

Write

\[
s(k)=S(k,0)=1+(g^2+h^2)\cos^2(k/2),\qquad q(k)=4\sin^2(k/2).
\]

There is an exact projected current resolvent \(M(k,z)\), defined below, such that

\[
\int_0^\infty e^{-zt}\frac{S(k,t)}{s(k)}\,dt
=\frac{1}{z+q(k)M(k,z)},\qquad z>0.
\tag{1}
\]

The target diffusion proposition is equivalent to the existence of one \(D\in(0,\infty)\) for which

\[
\boxed{\lim_{k\to0}M(k,k^2z)=D\quad\text{for every }z>0.}
\tag{2}
\]

Positive-real resolvent convergence in (2) suffices for convergence at every rescaled time; an additional time-domain inversion or equicontinuity assumption is unnecessary. The missing input is the joint small-momentum, small-frequency limit in (2). Existence of the zero-momentum Green–Kubo limit alone does not establish it.

## Current

Since the symmetric densities commute at separations greater than one,

\[
\partial_t e_x=j_x-j_{x+1},\qquad
j_x=i[e_{x-1},e_x]
=g\bigl(Y_xZ_{x+1}-Z_{x-1}Y_x\bigr).
\tag{3}
\]

The longitudinal field cancels from this density convention's current. Pauli orthogonality gives

\[
\sum_xe^{-ikx}\tau(j_xj_0)=2g^2,
\qquad
\sum_xe^{-ikx}\tau(e_xj_0)=0.
\tag{4}
\]

In particular, the zero-time total-current susceptibility is \(2g^2=3.92\).

## Fluctuation space

For local traceless observables define the positive semidefinite form

\[
\langle a,b\rangle_k
=\sum_{x\in\mathbb Z}e^{-ikx}\tau\bigl(a^\dagger T^xb\bigr),
\tag{5}
\]

where \(T\) translates one site to the right and the inner product is linear in its second argument. Positivity follows by taking large-interval Fourier sums of local observables in the positive tracial inner product. Quotient by null vectors and complete. In this space \(T=e^{ik}\), \(\|e\|_k^2=s(k)\), and

\[
S(k,t)=\langle e,e^{itL_k}e\rangle_k,
\qquad L_k=[H,\cdot]_k.
\tag{6}
\]

Finite-range dynamics and locality give a strongly continuous unitary group on this space; \(L_k\) denotes its self-adjoint generator. The local commutator is its action on local vectors. This construction is at infinite volume and does not require taking a hydrodynamic limit of a finite ring.

Let

\[
P_k a=e\frac{\langle e,a\rangle_k}{s(k)},\quad
Q_k=1-P_k,\quad
K_k=Q_kL_kQ_k\big|_{Q_k\mathcal H_k}.
\tag{7}
\]

The compression is self-adjoint: because \(e\) is in the generator domain, deleting the matrix elements between its one-dimensional span and its orthogonal complement is a bounded finite-rank perturbation of \(L_k\). Equation (3) gives

\[
iL_ke=(1-e^{ik})j,\qquad P_kL_kP_k=0,\qquad Q_kj=j.
\tag{8}
\]

Define

\[
M(k,z)=\frac1{s(k)}
\langle j,(z-iK_k)^{-1}j\rangle_k,
\qquad \operatorname{Re}z>0.
\tag{9}
\]

The Schur complement of \(z-iL_k\) in the decomposition \(P_k\oplus Q_k\) gives (1): the off-diagonal factors contribute \((-i)^2=-1\), which makes the memory term positive in the denominator. Equivalently, with

\[
m_k(t)=\frac1{s(k)}\langle j,e^{itK_k}j\rangle_k,
\qquad f_k(t)=S(k,t)/s(k),
\]

one has the exact equation

\[
\dot f_k(t)=-q(k)\int_0^t m_k(u)f_k(t-u)\,du,
\qquad f_k(0)=1.
\tag{10}
\]

## Equivalence with the time limit

The spectral theorem applied to (6) supplies a probability measure \(\mu_k\) such that

\[
f_k(t)=\int_{\mathbb R}e^{i\omega t}\mu_k(d\omega),
\qquad |f_k(t)|\le1.
\tag{11}
\]

Bond reflection \(n\mapsto1-n\) maps \(e_x\) to \(e_{-x}\). Thus \(C(x,t)=C(-x,t)\). Tracial stationarity and translation invariance give \(C(x,-t)=C(-x,t)\). Consequently \(f_k(t)\) is real and even, and \(\mu_k\) is symmetric. Spectral positivity can also be obtained directly from long Fourier sums, without constructing the generator explicitly.

Let \(\nu_k\) be the pushforward of \(\mu_k\) under \(\omega\mapsto\omega/k^2\). Its one-sided Laplace resolvent is

\[
G_k(z)=\int\frac{\nu_k(d\omega)}{z-i\omega}
=k^2\int_0^\infty e^{-k^2zt}f_k(t)\,dt
=\frac{1}{z+[q(k)/k^2]M(k,k^2z)}.
\tag{12}
\]

If (2) holds, \(G_k(z)\to(z+D)^{-1}\) for every real \(z>0\). This implies weak convergence of \(\nu_k\) to the centered Cauchy law of scale \(D\). Here is an explicit tightness argument, so no unjustified inversion is hidden in that implication:

\[
1-z\operatorname{Re}G_k(z)
=\int\frac{\omega^2}{z^2+\omega^2}\nu_k(d\omega),
\]

and hence, for \(R\ge z\),

\[
\nu_k(|\omega|>R)
\le \left(1+\frac{z^2}{R^2}\right)
\bigl[1-z\operatorname{Re}G_k(z)\bigr].
\tag{13}
\]

The bracket tends to \(D/(z+D)\). First choose \(z\) large and then \(k\) small to obtain tightness. Every weak subsequential limit has resolvent \((z+D)^{-1}\); uniqueness of the Laplace transform and characteristic function identifies it as the Cauchy law. Therefore

\[
f_k(t/k^2)\longrightarrow e^{-D|t|}
\tag{14}
\]

for every real \(t\), in fact uniformly on compact time intervals. Substituting \(k=\varepsilon\kappa\) and \(t\mapsto\kappa^2t\), using \(s(k)/\chi\to1\), proves the requested limit for \(\kappa\ne0\). The case \(\kappa=0\) follows from conservation.

Conversely, the requested limit, evenness in \(k\), and \(|f_k|\le1\) give \(G_k(z)\to(z+D)^{-1}\) by dominated convergence. Inverting this nonzero limit in (12) and using \(q(k)/k^2\to1\) proves (2). The equivalence is exact.

The limiting Cauchy frequency law has infinite second moment. Accordingly, divergence of rescaled microscopic frequency moments and a cusp in the limiting time correlation at zero are compatible with smooth microscopic dynamics. Fixed-order short-time moments do not by themselves rule out diffusion.

## Sufficient decay assumption

At \(k=0\), \(L_0e=0\), so removing \(e\) leaves the current dynamics unchanged. Consequently

\[
m_0(t)=\frac1\chi\sum_x\tau\bigl(\alpha_t(j_x)j_0\bigr),
\quad
M(0,z)=\frac1\chi\int_0^\infty e^{-zt}
\sum_x\tau\bigl(\alpha_t(j_x)j_0\bigr)\,dt.
\tag{15}
\]

A concrete sufficient condition is the existence of \(k_0>0\) and \(F\in L^1([0,\infty))\) such that

\[
|m_k(t)|\le F(t)
\quad\text{for all }|k|<k_0,\ t\ge0,
\qquad
D:=\int_0^\infty m_0(t)\,dt>0.
\tag{16}
\]

Fixed-time continuity \(m_k(t)\to m_0(t)\) follows from the bounded momentum perturbation below, including the finite-rank projection correction. Dominated convergence then gives (2). Positivity of the resolvent makes \(D\ge0\) automatic when the integral exists, but strict positivity is an additional input. Neither the current's nonzero equal-time norm nor absence of an obvious conserved current proves \(D>0\).

A related sufficient spectral condition is that the projected-current spectral measures, normalized by \(s(k)\), have densities \(\rho_k(\omega)\) near zero that converge uniformly to a finite positive value \(\rho_*\) as \((k,\omega)\to(0,0)\). These measures are symmetric: for nonzero \(k\), (1) and the evenness of \(f_k\) make \(M(k,z)\) real for positive real \(z\), which identifies the odd spectral part as zero; the same follows directly from stationarity at \(k=0\). Thus

\[
M(k,z)=\int\frac{z}{z^2+\omega^2}\rho_k(\omega)\,d\omega,
\qquad D=\pi\rho_*.
\tag{17}
\]

Only a neighborhood of zero needs a density: the uniformly bounded spectral mass outside it contributes \(O(z)\). This local spectral regularity is also unproved for the target chain.

## Bounded momentum perturbation

There is a useful concrete realization of all the fluctuation spaces in one Hilbert space. Use the orthonormal basis of finite Pauli words whose leftmost and rightmost letters are nonidentity, anchored so the left endpoint is zero. Distinct anchored words have zero tracial overlap with every translate of one another. A translated word \(T^rw\) corresponds to \(e^{ikr}|w\rangle\).

In this common basis the only commutator terms that shift the left endpoint come from the left Ising bond. Define the bounded operator \(B\) by

\[
B|Xu\rangle=2i|ZYu\rangle,\qquad
B|Yu\rangle=-2i|ZXu\rangle,\qquad
B|Zu\rangle=0,
\tag{18}
\]

where \(u\) may be empty and may contain internal identities. Left extension carries phase \(e^{-ik}\); the adjoint operation deletes the leading \(Z\) and carries phase \(e^{ik}\). All other terms preserve the left endpoint. Hence

\[
L_k=L_0+(e^{-ik}-1)B+(e^{ik}-1)B^\dagger.
\tag{19}
\]

The operator \(B/2\) is a partial isometry from words starting with \(X\) or \(Y\) to words starting with \(ZY\) or \(ZX\); those domain and range subspaces are orthogonal. Thus

\[
\boxed{\|L_k-L_0\|=4|\sin(k/2)|\le2|k|.}
\tag{20}
\]

The perturbation is bounded and analytic in momentum even though \(L_0\) itself is unbounded. In this representation

\[
|e_k\rangle=|ZZ\rangle+
\frac{1+e^{ik}}2\bigl(g|X\rangle+h|Z\rangle\bigr),
\quad
|j_k\rangle=g\bigl(|YZ\rangle-e^{-ik}|ZY\rangle\bigr).
\tag{21}
\]

These formulas make the fixed-time continuity used in (16) explicit. The extended compressed generator \(Q_kL_kQ_k\) differs from \(L_k\) by a bounded finite-rank operator of norm \(O(|k|)\), because \(L_ke_k=O(k)\).

Equation (20) does not prove the hydrodynamic limit: the ordinary resolvent bound is of order \(|k|/z^2\), which becomes useless at \(z\asymp k^2\). It does isolate the problem as the response of an embedded zero-energy conservation mode to a small bounded momentum perturbation. A limiting-absorption or weak-coupling argument would still require spectral regularity of the orthogonal current sector near zero.

## Density gauge

The asymmetric density

\[
q_x=Z_xZ_{x+1}+gX_x+hZ_x
\]

differs from the specified one by a discrete derivative:

\[
e_x=q_x+a_{x+1}-a_x,
\qquad a_x=(gX_x+hZ_x)/2.
\tag{22}
\]

In the common Hilbert space, \(q=|ZZ\rangle+g|X\rangle+h|Z\rangle\) is independent of \(k\), \(\|q\|^2=\chi\), and

\[
\|e_k-q\|=\sqrt{g^2+h^2}\,|\sin(k/2)|.
\]

Unitarity therefore gives the uniform-in-time bound

\[
\sup_{t\in\mathbb R}|S_e(k,t)-S_q(k,t)|
\le2\sqrt{\chi(g^2+h^2)}\,|\sin(k/2)|.
\tag{23}
\]

Thus the original hydrodynamic limit is exactly equivalent to the same limit for \(q_x\), including on times of order \(k^{-2}\). The gauge change is controlled without assuming diffusion. It allows a fixed energy vector and fixed projection:

\[
L_kq=2ig(e^{-ik}-1)|ZY\rangle.
\tag{24}
\]

The associated local current is \(j_x^{(q)}=-2gZ_{x-1}Y_x\), with

\[
j_x=j_x^{(q)}-\partial_ta_x.
\tag{25}
\]

Its equal-time susceptibility is \(4g^2\), rather than \(2g^2\). Mixing these current conventions in a finite-frequency calculation is an error; their common diffusion limit follows from (23), not from equality of their microscopic current autocorrelations.

## Moment identity and limitation

At every fixed finite time locality permits spatial moments and summation by parts. With

\[
M_2(t)=\sum_xx^2C(x,t),\qquad
J(t)=\sum_x\tau\bigl(\alpha_t(j_x)j_0\bigr),
\]

continuity and tracial stationarity imply

\[
M_2''(t)=2J(t),\qquad
M_2(0)=\frac{g^2+h^2}{2},\qquad M_2'(0)=0,
\]

and hence

\[
M_2(t)-M_2(0)=2\int_0^t(t-u)J(u)\,du.
\tag{26}
\]

An integrable current correlation makes the second moment grow linearly at late times. It still does not by itself prove the full Fourier scaling function: (2) requires joint control, while (26) only probes a derivative at zero momentum. Conversely, the stated Fourier scaling limit alone does not justify convergence of rescaled second moments without an additional uniform-integrability estimate.

## Next step

The exact reduction identifies a narrow analytical target: establish a finite, strictly positive limiting spectral weight of the projected current at frequency of order \(k^2\), uniformly as \(k\to0\). Finite-support current moments or a zero-momentum continued fraction can constrain this target, but cannot silently replace the uniform estimate. The bounded perturbation (19) provides a concrete route for attempting a limiting-absorption or resonance argument; it does not supply the missing decay theorem.
