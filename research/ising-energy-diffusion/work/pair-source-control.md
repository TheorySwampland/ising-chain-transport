# Uniform control of an odd source in the pair sector

Date: 2026-11-15. Status: exact reflection identity, bounded packet map, and uniform-in-time overlap bound. These results do not establish decay of the pair propagator or the low-frequency curvature estimate. This note uses the infinite-volume, zero-momentum fluctuation Hilbert space and the pair conventions of [multipacket-coupling.md](multipacket-coupling.md).

## Result

Let

\[
q_x=Z_xZ_{x+1}+gX_x+hZ_x,
\qquad a_x=(gX_x+hZ_x)/2,
\qquad e_x=q_x+a_{x+1}-a_x,
\]

and let the symmetric total-current vector be

\[
j=g(|YZ\rangle-|ZY\rangle),\qquad \|j\|^2=2g^2.
\]

For a finitely supported pair packet \(f\) on \(r\ge4\), write

\[
\mathcal E f=\frac1\chi\sum_{r\ge4}f_rq_0q_r.
\]

Then, for every real time,

\[
\boxed{
\bigl|\langle\mathcal E f,e^{itK_0}j\rangle\bigr|
\le
\sqrt{\frac{g^2+h^2}{\chi}}\,
\|\nabla^\dagger f\|_2\,\|j\|.
}
\tag{1}
\]

Here \(\nabla\) maps sequences indexed by \(r\ge3\) to sequences indexed by \(r\ge4\),

\[
(\nabla F)_r=F_r-F_{r-1},
\qquad
(\nabla^\dagger f)_r=f_r-f_{r+1},\quad r\ge3,
\tag{2}
\]

with \(f_3=0\) and zero extension beyond the support of \(f\). This boundary term is part of the estimate.

In particular, a normalized smooth pair packet of relative size \(L\) has only \(O(L^{-1})\) overlap with the full evolved symmetric current, uniformly for all times. The statement concerns the complete evolution and is not limited to any fixed Krylov order.

## Reflection algebra

Let \(\mathscr R\) be bond reflection \(x\mapsto1-x\). In the zero-momentum fluctuation space a common translation is the identity. Reflection acts as

\[
\mathscr R e_x=e_{-x},\qquad
\mathscr R a_x=a_{1-x},\qquad
\mathscr R j=-j.
\]

The energy vector \(q=|ZZ\rangle+g|X\rangle+h|Z\rangle\) is reflection even in this quotient. Consequently the projection \(Q\) away from \(q\), its generator \(K_0=L_0|_{Q\mathcal H}\), and the resolvent of \(K_0\) all commute with reflection.

Take any reflection-odd vector \(\psi\in Q\mathcal H\). Products with separation at least three have disjoint supports. Reflection, a common translation, and commutation of these separated factors give

\[
\langle e_0e_r,\psi\rangle=0,\qquad
\langle a_0a_r,\psi\rangle=0,
\tag{3}
\]

and

\[
\langle e_0a_{r+1},\psi\rangle
=-\langle a_0e_r,\psi\rangle.
\tag{4}
\]

For example, reflection sends \(a_0e_r\) to \(a_1e_{-r}\); translating by \(r\) gives \(e_0a_{r+1}\), which proves (4).

Set \(F_r=\langle a_0e_r,\psi\rangle\) for \(r\ge3\). Expanding \(q_x=e_x+a_x-a_{x+1}\), and translating the terms whose left factor starts at site one, gives for \(r\ge4\)

\[
\begin{aligned}
q_0q_r={}&e_0e_r+a_0e_r-a_0e_{r-1}
+e_0a_r-e_0a_{r+1}\\
&+2a_0a_r-a_0a_{r-1}-a_0a_{r+1}
\end{aligned}
\tag{5}
\]

as an identity in the zero-momentum quotient. The last line and the first term have zero overlap with \(\psi\) by (3). Equation (4) turns the two remaining right-field terms into \(-F_{r-1}+F_r\). Therefore

\[
\boxed{
\langle q_0q_r,\psi\rangle=2(F_r-F_{r-1}),\qquad r\ge4.
}
\tag{6}
\]

The restriction \(r\ge4\) ensures that every separated product appearing after the shift, including the term at \(r-1\), remains in the stated support range. No contact term has been dropped.

## Bounded packet map

Define

\[
\mathcal A F=\sum_{r\ge3}F_r a_0e_r.
\]

Let \(s_a=\tau(a_0^2)=(g^2+h^2)/4\). Each word in \(a_0e_r\) has its leftmost nonidentity at site zero, so in the fluctuation inner product only the zero common translation can contribute. The product trace then factorizes across the left field and the distant energies:

\[
\langle a_0e_r,a_0e_s\rangle
=s_a\,\tau(e_re_s),\qquad r,s\ge3.
\tag{7}
\]

The convolution operator with kernel \(\tau(e_re_s)\) has Fourier multiplier

\[
s(p)=1+(g^2+h^2)\cos^2(p/2)\le\chi.
\]

Restriction to the half-line does not increase its norm. Hence

\[
\boxed{\|\mathcal A\|^2\le s_a\chi.}
\tag{8}
\]

If \(\Pi_-\) is the odd reflection projection, (6) is the bounded-operator identity

\[
\boxed{
\mathcal E^\dagger\Pi_-
=\frac2\chi\nabla\mathcal A^\dagger\Pi_-.
}
\tag{9}
\]

Taking an inner product against \(f\), moving the difference to \(f\), and using (8) proves

\[
|\langle\mathcal E f,\psi\rangle|
\le\sqrt{\frac{g^2+h^2}{\chi}}\,
\|\nabla^\dagger f\|_2\,\|\psi\|.
\tag{10}
\]

The evolution preserves odd reflection parity and preserves the Hilbert norm. Substituting \(\psi=e^{itK_0}j\) proves (1). Thus the uniformity in time follows from an exact restriction on the odd part of the pair embedding, rather than from a decay assumption.

For an explicit smooth packet, set

\[
f_{4+\ell}=\sqrt{\frac2{L+1}}\sin\frac{\pi(\ell+1)}{L+1},
\qquad 0\le\ell<L,
\]

and set every other coefficient to zero. Then

\[
\|f\|_2=1,\qquad
\|\nabla^\dagger f\|_2
=2\sin\frac{\pi}{2(L+1)}\le\frac\pi{L+1}.
\]

The right side of (1) is consequently at most

\[
\frac\pi{L+1}\sqrt{\frac{2g^2(g^2+h^2)}\chi}.
\tag{11}
\]

## Resolvent source

For \(R=(\eta-iK_0)^{-1}\), \(\eta>0\), the vector \(Rj\) is also odd. Moreover,

\[
\|Rj\|^2=\frac{\operatorname{Re}\langle j,Rj\rangle}{\eta}.
\]

Thus the exact resolvent estimate is

\[
\boxed{
|\langle\mathcal E f,Rj\rangle|
\le\sqrt{\frac{g^2+h^2}{\chi}}\,
\|\nabla^\dagger f\|_2
\sqrt{\frac{\operatorname{Re}\langle j,Rj\rangle}{\eta}}.
}
\tag{12}
\]

No boundedness of the scalar current response is presumed in (12). If that response is bounded as \(\eta\downarrow0\), the remaining factor is at worst \(O(\eta^{-1/2})\). This still does not provide a bound for arbitrary even sources or for the pair resolvent in operator norm.

## Curvature vertex

The first momentum derivative in the fixed density gauge is

\[
V_1=Q\,i(B^\dagger-B)\,Q.
\]

Its anchor-dependent part can be separated exactly. Let \(N\) be the span of an anchored word, \(A=(N-1)/2\), and define right extension by

\[
C|uX\rangle=2i|uYZ\rangle,\qquad
C|uY\rangle=-2i|uXZ\rangle,\qquad C|uZ\rangle=0.
\]

All terms of \(L_0\) that change the span are \(B+B^\dagger+C+C^\dagger\); extension changes \(N\) by one and contraction by minus one. On the local core,

\[
i[A,L_0]=\frac i2(B-B^\dagger+C-C^\dagger).
\]

The right side is bounded. Define

\[
W=\frac i2(B^\dagger-B+C-C^\dagger),\qquad
A_Q=QAQ\big|_{Q\mathcal H}.
\]

Since \(q\) has finite support and \(L_0q=0\), compression gives a self-adjoint \(A_Q\) and the bounded commutator identity

\[
\boxed{V_1=QWQ-i[A_Q,K_0].}
\tag{13}
\]

Reflection exchanges \(B\) with \(C\), fixes \(A_Q\), and commutes with \(K_0\). Consequently \(QWQ\) is reflection odd, while \([A_Q,K_0]\) is reflection even.

The resolvent commutator formula gives

\[
[A_Q,R]=iR[A_Q,K_0]R,
\qquad
\boxed{RV_1R=R(QWQ)R-[A_Q,R].}
\tag{14}
\]

These expressions extend from the local core to bounded operators. In particular the bounded generator commutator gives the usual integrated identity for \([A_Q,e^{itK_0}]\), and its Laplace transform justifies (14) at every positive \(\eta\).

For the odd source \(Rj\), the commutator term in (13) stays odd and therefore retains the exact pair-gradient identity (9). The physical term \(QWQ\,Rj\) becomes even. Its overlap with the reflection-even energy-pair sector is not forced to contain a relative gradient. This even source is the precise part for which an additional propagation estimate is required.

The curvature calculation uses \(u=|ZY\rangle\), which is not purely odd: its odd part is \((|ZY\rangle-|YZ\rangle)/2=-j/(2g)\), and its even part is \((|ZY\rangle+|YZ\rangle)/2\). Therefore (1) or (12) must not be applied directly to all of \(Ru\). The density-gauge time derivative and the even component require the separate source bounds discussed in [pair-energy-bound.md](pair-energy-bound.md).

One can also remove the commutator part by conjugating the bath family with \(e^{ikA_Q}\). Since \(A_Qu=u/2\), this conjugation leaves the scalar \(\langle u,(\eta-iK_k)^{-1}u\rangle\) exactly unchanged. Its first vertex becomes \(QWQ\). Its second derivative, however, becomes

\[
-V_2+2i[A_Q,V_1]-[A_Q,[A_Q,K_0]].
\tag{15}
\]

All of these transformed terms must be retained in a curvature calculation. Removing the first-order commutator while keeping the old second vertex would change the response and lose its Ward cancellation.

## Scope

Equation (1) controls how the entire evolved symmetric current overlaps broad separated pair packets. It does not establish that the packets themselves diffuse, nor that their complement has a regular low-frequency response. The curvature endpoint changes reflection parity through \(W\), leaving an even source to which the bound does not apply. The result therefore supplies exact source suppression for one part of the propagation problem and identifies the remaining part explicitly.
