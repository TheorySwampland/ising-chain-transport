# A nonvanishing contact correction with no bath invariant

Date: 2026-11-15. Status: a fixed bounded-operator comparison strengthening [bounded-source-stability.md](bounded-source-stability.md). Its zero-momentum continuum bath is purely absolutely continuous and has no invariant vector. After the prescribed density embedding, the full zero-momentum kernel is exactly the energy direction. The same nonzero diffusive-path contact correction survives. This is not the Ising generator and does not refute the target diffusion proposition.

## Result

There is a fixed family with all of the following properties:

* The continuum bath generator has no point spectrum, and the full density-embedded generator has no zero mode except the prescribed energy vector.
* The normalized input and output sources are atomless, with \(\mu_U(\epsilon)=\mu_V(\epsilon)=\arctan(1/\epsilon)\to\pi/2\).
* The initial current response has a finite strictly positive limit.
* The remainder annihilates both source maps exactly, and the balanced symmetry, vertex norm, moving-density norm, and continuity identities are retained.
* On \(\eta=s^2z\), restoring the finite-rank contact still changes the current response by

\[
\boxed{
\Delta m\longrightarrow
-\frac{(J_f^2\pi/8)\Omega^2}{z(z^2+\Omega^2)},
\qquad \Omega^2=\frac{g^2\pi^2}{8}.}
\tag{1}
\]

The limit is uniform for \(z\) in each compact positive interval. The constants satisfy \(J_f,J_c>0\) and \(J_f^2/2+J_c^2=2g^2\), as in the preceding comparison.

The construction replaces each hidden zero mode by a fixed continuum of frequencies \(\pm x^p\), with \(p>2\), for example \(p=4\). These frequencies are nonzero almost everywhere. At the relevant \(x\asymp s\), however, they are smaller than the bath regularizer \(s^2z\). Absence of a bath invariant projection therefore does not exclude the resonance mechanism.

The finite density-complement block retains two harmless nonzero eigenvalues. Thus the claim of purely absolutely continuous spectrum concerns the continuum bath before that finite block is added. The full statement needed here is that its zero-frequency kernel is exactly the conserved density.

## Fixed continuum operator

Use Lebesgue measure on \(x\in(0,1)\), and fix

\[
y=x^p,\qquad p>2.
\]

The first fibre has even-\(Y\) basis \((u,z_u)\) and odd-\(Y\) basis \((r_u,w_u)\). Reflection is odd on \(u,r_u\) and even on \(z_u,w_u\). Its zero-momentum edges are

\[
L_0u=ixr_u,\qquad L_0r_u=-ixu,
\]

\[
L_0z_u=iyw_u,\qquad L_0w_u=-iyz_u.
\tag{2}
\]

The remainder vertex has only \(C_*r_u=z_u\), \(C_*z_u=r_u\) in this fibre. In particular \(C_*u=0\).

The second fibre has even-\(Y\) basis \((a,b,t,e_z)\) and odd-\(Y\) basis \((v,w,d,z)\). Reflection is even on \(a,b,v,w\), and odd on \(t,e_z,d,z\). Its zero-momentum edges are

\[
L_0a=ixv,\quad L_0v=-ixa,\qquad
L_0b=ixw,\quad L_0w=-ixb,
\]

\[
L_0t=ixd,\quad L_0d=-ixt,\qquad
L_0e_z=iyz,\quad L_0z=-iye_z.
\tag{3}
\]

The real symmetric remainder retains precisely the three edges

\[
C_*:\quad a\leftrightarrow z,\qquad
b\leftrightarrow z,\qquad t\leftrightarrow w
\tag{4}
\]

with coefficient one, and annihilates the newly added partner \(e_z\). It also annihilates \(v\).

Use the fixed normalized constant functions \(U(x)=u\), \(V(x)=v\), and the global finite-rank contact

\[
C_b=g(|U\rangle\langle V|+|V\rangle\langle U|).
\tag{5}
\]

It is not a fibrewise coupling. The full vertex \(C=C_*+C_b\) satisfies \(CU=gV\), \(CV=gU\), and the remainder annihilates both source vectors.

As before, add an independent continuum pair \((t_c,d_c)\), with \(L_0t_c=ixd_c\), \(L_0d_c=-ixt_c\), reflection odd, opposite \(Y\) parities, and zero remainder vertex. Define

\[
j_f(x)=J_f\sqrt{x}\,d,\qquad
j_c(x)=J_cd_c,\qquad j=j_f+j_c.
\tag{6}
\]

All operators and vectors are fixed. The physical deformation multiplies the fixed vertex by \(s=2\sin(k/2)\); no frequency or source vector is adjusted as a function of \(s\).

## No zero-momentum bath atom

At \(s=0\), every continuum fibre is a direct sum of nonzero two-dimensional pairs with frequencies \(\pm x\) or \(\pm x^p\). Multiplication by either function on \((0,1)\) has no eigenvalue: each level set has measure zero. The pushforward of Lebesgue measure under either map is absolutely continuous. Hence the direct-integral bath generator is purely absolutely continuous and has zero kernel.

The added frequencies do not change the initial source or current spectral measures. Explicitly,

\[
\mu_U(\epsilon)=\mu_V(\epsilon)
=\int_0^1\frac{\epsilon}{\epsilon^2+x^2}\,dx
=\arctan(1/\epsilon),
\tag{7}
\]

\[
m_j(0,\eta)
=\frac{J_f^2\eta}{2}\log(1+\eta^{-2})
+J_c^2\arctan(1/\eta)
\longrightarrow D_0:=\frac{\pi J_c^2}{2}>0.
\tag{8}
\]

The new slow directions have an explicitly nonuniform continuum density. A normalized constant vector on one of the new \(x^p\) pairs has full window mass

\[
\nu([-r,r])=r^{1/p},\qquad 0\le r\le1,
\tag{9}
\]

and Abel response

\[
\int_0^1\frac{\epsilon}{\epsilon^2+x^{2p}}\,dx
\sim
\epsilon^{1/p-1}\int_0^\infty\frac{du}{1+u^{2p}}.
\tag{10}
\]

This response diverges, although its atom weight is zero. The example removes hidden invariants, not the accumulation of slow continuum states.

## Positive comparison of the squared chiral blocks

Remove \(C_b\) temporarily and write the baseline continuum generator as \(L_0+sC_*\). Its block from odd to even \(Y\) parity in the first fibre is

\[
M_+(x,s)=
\begin{pmatrix}-ix&0\\s&-iy\end{pmatrix}.
\tag{11}
\]

For the second fibre it is

\[
M_-(x,s)=
\begin{pmatrix}
-ix&0&0&s\\
0&-ix&0&s\\
0&s&-ix&0\\
0&0&0&-iy
\end{pmatrix},
\tag{12}
\]

with columns \((v,w,d,z)\).

Let superscript \(0\) denote the preceding comparison with the \(y\)-edge omitted. Extra uncoupled coordinates may be retained when comparing matrices. On the source parity blocks,

\[
\boxed{
M_+M_+^\dagger
=M_+^0(M_+^0)^\dagger+y^2|z_u\rangle\langle z_u|,
}
\]

\[
\boxed{
M_-^\dagger M_-
=(M_-^0)^\dagger M_-^0+y^2|z\rangle\langle z|.
}
\tag{13}
\]

The same-parity blocks of \((\eta-iL)^{-1}\) are the positive Abel operators

\[
G_+=\eta(\eta^2+M_+M_+^\dagger)^{-1},\qquad
G_-=\eta(\eta^2+M_-^\dagger M_-)^{-1}.
\]

Positive inverse monotonicity gives the global, all-\(x\) tail control

\[
\boxed{0\preceq G_+\preceq G_+^0,\qquad
0\preceq G_-\preceq G_-^0.}
\tag{14}
\]

No uniform approximation of \(x^p\) by zero on the whole integration interval is used.

Both matrices (11) and (12) are invertible for \(x>0\). Thus the baseline continuum generator has no exact zero mode even at fixed nonzero \(s\). The earlier kernel projections become narrow low-frequency continuum contributions.

## Scaling limit with the tail retained

Take \(s>0\), \(\eta=s^2z\), and \(x=s\xi\). For either positive block write \(A_0=\eta^2+H_0\), where \(H_0\) is the old squared block. The resolvent identity and \(A_0,A_0+y^2P\succeq\eta^2 I\) imply

\[
\left\|
\eta^2(A_0+y^2P)^{-1}-\eta^2A_0^{-1}
\right\|
\le\frac{y^2}{\eta^2}
=\frac{s^{2p-4}\xi^{2p}}{z^2}.
\tag{15}
\]

For each fixed \(\xi\), this tends to zero because \(p>2\). The old squared blocks have a fixed rescaled kernel at \(x=s\xi\), while their nonzero frequencies have order \(s\). Therefore

\[
\eta G_+(s\xi,s,s^2z)\longrightarrow
|n_+(\xi)\rangle\langle n_+(\xi)|,
\qquad
n_+(\xi)=\frac{\xi z_u+iu}{\sqrt{1+\xi^2}},
\tag{16}
\]

\[
\eta G_-(s\xi,s,s^2z)\longrightarrow
|n_-(\xi)\rangle\langle n_-(\xi)|,
\qquad
n_-(\xi)=
\frac{\xi^2z-i\xi(v+w)-d}{1+\xi^2}.
\tag{17}
\]

These are limits of regularized responses, not invariant projections of the new generator.

Define the integrated source responses \(P=\langle U,R_*U\rangle\), \(Q=\langle V,R_*V\rangle\), and \(m_f=\langle j_f,R_*j_f\rangle\), where \(R_*=(\eta-i(L_0+sC_*))^{-1}\). Their positive diagonal integrands give

\[
sP=\frac1z\int_0^{1/s}
\langle u,\eta G_+(s\xi)u\rangle\,d\xi,
\]

\[
sQ=\frac1z\int_0^{1/s}
\langle v,\eta G_-(s\xi)v\rangle\,d\xi,
\]

\[
m_f=\frac{J_f^2}{z}\int_0^{1/s}
\xi\langle d,\eta G_-(s\xi)d\rangle\,d\xi.
\tag{18}
\]

Extend each integrand by zero outside \((0,1/s)\). Fatou's lemma and (16)–(17) give the respective lower limits

\[
\frac1z\int_0^\infty\frac{d\xi}{1+\xi^2}
=\frac{\pi}{2z},
\]

\[
\frac1z\int_0^\infty\frac{\xi^2\,d\xi}{(1+\xi^2)^2}
=\frac{\pi}{4z},
\qquad
\frac{J_f^2}{z}\int_0^\infty\frac{\xi\,d\xi}{(1+\xi^2)^2}
=\frac{J_f^2}{2z}.
\tag{19}
\]

The old full integrals have exactly these limits, including their complementary nonzero-frequency terms, as established in the preceding note. Inequality (14) bounds each new integral by its old counterpart. Thus the lower and upper limits agree:

\[
\boxed{
sP\longrightarrow\frac{\pi}{2z},\qquad
sQ\longrightarrow\frac{\pi}{4z},\qquad
m_f\longrightarrow\frac{J_f^2}{2z}.}
\tag{20}
\]

This squeeze controls every large-\(\xi\) tail without dropping it. Uniformity for \(z\in[z_0,z_1]\subset(0,\infty)\) follows by a compactness argument: along any sequence \(s_n\to0\), a subsequence of \(z_n\) converges; (15) is uniform on the compact \(z\) interval, and the same Fatou/upper-limit argument applies to that subsequence.

For the current-output form, write \(\langle V,R_*j_f\rangle=i\beta\). The same-parity difference \(G_-^0-G_-\) is positive. Cauchy–Schwarz for this positive form gives

\[
\boxed{
|\beta^0-\beta|^2
\le(Q^0-Q)(m_f^0-m_f).}
\tag{21}
\]

Equation (20) gives \(Q^0-Q=o(s^{-1})\) and \(m_f^0-m_f=o(1)\). Consequently

\[
\sqrt{s}(\beta-\beta^0)\longrightarrow0,
\qquad
\boxed{\sqrt{s}\beta
\longrightarrow\frac{J_f\pi\sqrt2}{8z}.}
\tag{22}
\]

The independent current block has response tending to \(D_0\). The complete baseline current response therefore obeys

\[
m_*(s,s^2z)\longrightarrow D_0+\frac{J_f^2}{2z}.
\tag{23}
\]

All convergence statements are uniform on compact positive \(z\) intervals. Reflection gives the corresponding negative-\(s\) statements and the same memory limit.

## Finite contact and exact density

The input fibre remains independent of the current and output fibres. Thus the baseline forms \(a=U^\dagger R_*j\) and \(T=-iU^\dagger R_*V\) vanish exactly. Restoring (5) gives the same scalar Schur update

\[
m-m_*=-\frac{s^2g^2P\beta^2}{1+s^2g^2PQ}.
\tag{24}
\]

Substitution of (20), (22), and (23) proves (1). Both responses remain bounded on each compact positive \(z\) interval.

Add the finite density block from the preceding comparison, with \(B=g^2+h^2\), \(c=\cos(k/2)\), \(E_s=e+c\sqrt B\,b_d\), and a fixed nonzero density frequency. Its cosine vertex and density-current edge give exactly

\[
\|E_s\|^2=1+Bc^2,\qquad L_sE_s=-sj.
\tag{25}
\]

At zero momentum the kernel of this block is \(\mathbb C(e+\sqrt B\,b_d)\). All other continuum and optional gapped source blocks have zero kernel. Therefore

\[
\boxed{\ker L_0=\mathbb C q,\qquad q=e+\sqrt B\,b_d.}
\tag{26}
\]

The complementary density pair has nonzero eigenvalues, which are not claimed absent. Eliminating it gives, for either contact choice,

\[
m_{\rm physical}
=\frac{m_{\rm channel}}{1+a_dm_{\rm channel}},
\qquad a_d=O(s^4)
\quad\text{on }\eta=s^2z.
\tag{27}
\]

Since both channel responses are bounded, their limits are unchanged. The physical memory correction is (1) divided by \(\chi=1+g^2+h^2\).

The new partners have the same reflection parity and opposite \(Y\) parity as their associated old zero directions. Thus the same conjugation, reflection, and chiral identities hold. They add no vertex edge, so the bounds \(\|C\|\le2g\), \(\|F\|\le4g\) are unchanged. The source pairs and current remain orthogonal to \(E_s\), and

\[
C_{\rm rem}U=C_{\rm rem}V=0,\qquad FU=FV=0.
\]

The moving-projection lift still has \((\overline K_*(k)-L_0)U=(\overline K_*(k)-L_0)V=0\) exactly. Adding the second independent gapped input/output pair described in the preceding note gives the physical two-column contact geometry; it does not change any displayed limit or introduce a zero mode.

## The selected condition remains violated

The initial canonical source correctors lie in the original \(x\)-frequency pairs and are unchanged:

\[
A_\epsilon^U(x)=\frac{x}{\epsilon^2+x^2}r_u,\qquad
A_\epsilon^V(x)=-\frac{x}{\epsilon^2+x^2}a.
\]

The remainder maps these partner directions isometrically into the new slow continuum directions. Therefore

\[
\boxed{
\epsilon\|C_{\rm rem}A_\epsilon^U\|^2
=\epsilon\|C_{\rm rem}A_\epsilon^V\|^2
=\frac12\arctan(1/\epsilon)
-\frac{\epsilon}{2(1+\epsilon^2)}
\longrightarrow\frac{\pi}{4}.}
\tag{28}
\]

The sufficient selected little-\(o\) theorem is not contradicted. Its failure here is independent of any extra invariant vector. The mechanism uses noncompact propagation into a continuum with window exponent \(1/p\), whose frequencies become unresolved on the diffusive bath scale.

Consequently even the stronger assumptions of a unique conserved density, absence of every other zero-frequency atom, bounded atomless source responses, initial positive finite current response, exact source annihilation, balanced symmetries, and the prescribed continuity equation do not establish dressed memory stability. Additional source-dependent control of the slow continuum or its endpoint propagation is still necessary.

No numerical solve or old certificate was rerun. The proof uses a positive squared-block comparison, the prior exact integrals, and a Fatou squeeze retaining the full integration tail. It makes no claim that the actual Ising bath has the continuum structure constructed here.
