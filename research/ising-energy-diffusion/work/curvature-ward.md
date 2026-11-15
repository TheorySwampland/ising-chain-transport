# Current Ward identity for momentum curvature

Date: 2026-11-15. Status: exact identities and an explicit high-frequency cancellation; the low-frequency estimate needed for diffusion remains unproved. The entry and current status were reread before this batch. This note develops the combined quadratic coefficient in [momentum-curvature.md](momentum-curvature.md), retaining both momentum vertices.

## Result

Use the fixed density and its current

\[
q_x=Z_xZ_{x+1}+gX_x+hZ_x,
\qquad j_x=-2gZ_{x-1}Y_x,
\qquad \partial_tq_x=j_x-j_{x+1}.
\]

Write \(M_0(\eta)=M_q(0,\eta)\), and let \(\mathcal C_2(\eta)\) be the coefficient of \(k^2\) in \(M_q(k,\eta)\). Define the unprojected current's second spatial moment

\[
J_2(t)=\sum_xx^2\tau\bigl(\alpha_t(j_x)j_0\bigr).
\]

Then the exact identity is

\[
\boxed{
\mathcal C_2(\eta)
=\frac{M_0(\eta)^2}{\eta}
-\frac1{2\chi}\int_0^\infty e^{-\eta t}J_2(t)\,dt.}
\tag{1}
\]

The term \(M_0^2/\eta\) subtracts the current response that propagates through the conserved energy mode. It is not an arbitrary counterterm. Equation (1) rewrites the combined two-\(V_1\) and one-\(V_2\) expression as a physical current-spreading observable, without discarding either vertex.

All identities below hold at each fixed \(\eta>0\). Locality gives finite spatial moments at each finite time; it also bounds their growth polynomially in time after summing inside the ballistic cone, with exponentially decaying tails outside. Thus their Laplace transforms and the required momentum derivatives exist at every positive \(\eta\).

## Unprojected current response

Put

\[
f(k,t)=\frac1\chi\sum_xe^{-ikx}\tau\bigl(\alpha_t(q_x)q_0\bigr),
\qquad
T(k,\eta)=\frac1\chi\int_0^\infty e^{-\eta t}
\sum_xe^{-ikx}\tau\bigl(\alpha_t(j_x)j_0\bigr)\,dt.
\]

The static density covariance is \(\chi\delta_{x0}\), so \(f(k,0)=1\). Time-reversal symmetry gives \(\partial_tf(k,0)=0\). Applying continuity to the first density and stationarity to the second gives the exact discrete Laplacian identity

\[
\partial_t^2 C_q(x,t)
=C_j(x-1,t)-2C_j(x,t)+C_j(x+1,t).
\tag{2}
\]

Let \(a(k)=4\sin^2(k/2)\). After spatial Fourier and time Laplace transforms, (2) becomes

\[
\eta^2\widehat f(k,\eta)-\eta=-a(k)T(k,\eta).
\]

Combining this with the exact memory formula

\[
\widehat f(k,\eta)=\frac1{\eta+a(k)M_q(k,\eta)}
\]

gives

\[
\boxed{
T(k,\eta)=\frac{\eta M_q(k,\eta)}{\eta+a(k)M_q(k,\eta)}.}
\tag{3}
\]

At zero momentum, \(T(0,\eta)=M_0(\eta)\). Expansion at fixed positive \(\eta\) gives

\[
T(k,\eta)=M_0(\eta)
+k^2\left[\mathcal C_2(\eta)-\frac{M_0(\eta)^2}{\eta}\right]
+O_\eta(k^4).
\]

Its coefficient of \(k^2\) is also \(-\widehat J_2(\eta)/(2\chi)\), proving (1). No expansion on the diffusive scale has been used.

Equation (3) also clarifies the expected unprojected response: if diffusion holds, then along \(\eta=k^2z\),

\[
T(k,k^2z)\longrightarrow\frac{zD}{z+D}.
\tag{4}
\]

Thus the unprojected current response itself should not approach the zero-momentum value \(D\) uniformly on that scale. The conserved-energy contribution in (3) must first be removed.

## Fourth spatial moment

Define normalized moments and their one-sided Laplace transforms by

\[
m_n(t)=\frac1\chi\sum_xx^n C_q(x,t),
\qquad \widehat m_n(\eta)=\int_0^\infty e^{-\eta t}m_n(t)\,dt.
\]

The fixed-time expansion is

\[
f(k,t)=1-\frac{k^2}2m_2(t)+\frac{k^4}{24}m_4(t)+O_t(k^6).
\]

Expanding the exact memory denominator, including \(a(k)=k^2-k^4/12+O(k^6)\), yields

\[
\widehat m_2(\eta)=\frac{2M_0(\eta)}{\eta^2},
\qquad
\boxed{
\mathcal C_2(\eta)
=\frac{M_0(\eta)}{12}
+\frac{M_0(\eta)^2}{\eta}
-\frac{\eta^2}{24}\widehat m_4(\eta).}
\tag{5}
\]

The first term is the exact lattice correction. It is needed at this stage. On the other hand, summing (2) against \(x^2\) and \(x^4\) gives

\[
m_2''(t)=\frac{2}{\chi}J_0(t),
\qquad
m_4''(t)-m_2''(t)=\frac{12}{\chi}J_2(t),
\tag{6}
\]

where \(J_0(t)=\sum_xC_j(x,t)\). All these density moments and their first derivatives vanish initially. Consequently

\[
\eta^2\bigl[\widehat m_4(\eta)-\widehat m_2(\eta)\bigr]
=12\widehat J_2(\eta)/\chi.
\]

Substitution into (5) cancels the explicit \(M_0/12\) term and reproduces (1). This is an exact Ward cancellation, not a conjectured low-frequency cancellation between unrelated terms.

There is also a time-domain expression. With convolution on \([0,\infty)\), define

\[
E_4(t)=m_4(t)-m_2(t)-6\frac{d}{dt}(m_2*m_2)(t).
\]

Then

\[
\boxed{\mathcal C_2(\eta)=-\frac{\eta^2}{24}\widehat E_4(\eta).}
\tag{7}
\]

For the discrete heat equation, \(m_2=2Dt\) and \(m_4=12D^2t^2+2Dt\), making \(E_4=0\). Equation (7) measures the fourth-moment departure from the propagation already accounted for by the two-point memory and the lattice step.

The memory curvature is related to a Burnett correction, but is not by itself the quartic coefficient of a decay pole. If one additionally assumes an analytic continuation \(M_q(k,\eta)=D+a\eta+b k^2+\cdots\) near the origin and a simple continued pole, its location is

\[
\eta(k)=-Dk^2+\bigl(D/12+Da-b\bigr)k^4+\cdots.
\]

Thus both frequency dependence and the lattice correction enter that pole coefficient, with \(b=\mathcal C_2(0)\). Neither the analytic continuation nor existence of this pole has been established for the target chain.

## High-frequency cancellation

Let \(c=4g^2/\chi\), \(u=|ZY\rangle\), and retain the definitions of \(K_0,V_1,V_2\) in the curvature note. Direct Pauli algebra gives

\[
L_k|ZY\rangle
=-2ig|YY\rangle+2ig|ZZ\rangle-2ih|ZX\rangle
-2ie^{ik}|X\rangle-2i|ZXZ\rangle.
\tag{8}
\]

The five words are orthogonal, so \(\|L_ku\|^2=4(2g^2+h^2+2)\) is independent of momentum. Since \(J_2(0)=0\), time parity and (8) imply \(J_2''(0)=0\). Its Laplace transform therefore starts at order \(\eta^{-5}\), while \(M_0(\eta)=c/\eta+O(\eta^{-3})\). Equation (1) gives

\[
\boxed{\mathcal C_2(\eta)=\frac{c^2}{\eta^3}+O(\eta^{-5})
\qquad(\eta\to\infty).}
\tag{9}
\]

This coefficient can also be checked directly in the two-vertex expression:

\[
\|V_1u\|^2=4(1-g^2/\chi),\qquad
\langle u,\{K_0,V_2\}u\rangle=8.
\]

Thus its coefficient of \(\eta^{-3}\) is

\[
-4c(1-g^2/\chi)+4c=c^2.
\tag{10}
\]

The first summand alone has the wrong sign. Equations (9)–(10) provide a concrete normalization and sign check for finite-support curvature calculations.

## Position gauge

Some of the momentum vertex is a change of the Pauli word's anchor. Let \(N\) denote its support length, and let \(C\) extend the right boundary:

\[
C|uX\rangle=2i|uYZ\rangle,\qquad
C|uY\rangle=-2i|uXZ\rangle,\qquad C|uZ\rangle=0.
\]

All length-changing terms of \(L_0\) are \(B+B^\dagger+C+C^\dagger\). With \(A=(N-1)/2\),

\[
i[A,L_0]=\frac i2(B-B^\dagger+C-C^\dagger).
\tag{11}
\]

The unitary change \(L_k^{\mathrm{center}}=e^{ikA}L_ke^{-ikA}\) assigns the Fourier phase to the center of each word. Its first derivative is

\[
\left.\partial_kL_k^{\mathrm{center}}\right|_0
=i(B^\dagger-B)+i[A,L_0]
=\frac i2(B^\dagger-B+C-C^\dagger).
\tag{12}
\]

So the anchor-dependent part is an explicit commutator, but an infinite-rank difference of the left and right boundary motions remains. This change also transforms the energy vector, current vector, and projection; moving only the generator would change the scalar response incorrectly.

There is no diagonal Pauli-word position gauge that removes all momentum from the full generator. For example the nonzero edges in the cycle

\[
X\longrightarrow ZY\longrightarrow ZZ\longrightarrow YZ\longrightarrow X
\]

carry a net translation phase \(e^{-ik}\): the first edge extends the left boundary, the middle two use the transverse field, and the last contracts the right boundary. Diagonal gauge phases telescope to one around any closed cycle, so this nontrivial phase cannot be eliminated. This statement concerns diagonal word gauges for the full generator; it is not a claim excluding every nondiagonal conjugate-operator construction for the compressed bath.

## Low-frequency meaning

If \(M_0(\eta)\to D\), the quadratic term is negligible on the diffusive path precisely when

\[
\eta\mathcal C_2(\eta)\longrightarrow0.
\tag{13}
\]

By (1), this is equivalent to the specific Abelian cancellation

\[
\frac{\eta}{2\chi}\widehat J_2(\eta)\longrightarrow D^2.
\tag{14}
\]

For example, \(J_2(t)\to2\chi D^2\), with a bound sufficient for its Abel limit, would imply (14). Equivalently, (7) shows that \(E_4(t)=o(t^2)\) is sufficient for (13). These are new dynamical requirements; neither follows from the already computed zero-momentum current moments.

Condition (13) alone is still insufficient for diffusion. At fixed positive frequency write the exact even Taylor expansion

\[
M_q(k,\eta)=M_0(\eta)+k^2\mathcal C_2(\eta)
+\frac{k^4}{6}\int_0^1(1-s)^3
\partial_k^4 M_q(sk,\eta)\,ds.
\tag{15}
\]

For example, in addition to (13), the concrete uniform remainder estimate

\[
\eta^2\sup_{|p|\le a\sqrt\eta}
\left|\partial_p^4M_q(p,\eta)\right|\longrightarrow0
\quad\text{for each }a>0
\tag{16}
\]

would imply the joint limit by substituting \(\eta=k^2z\) into (15). Bounds only at \(p=0\), or constants depending arbitrarily on \(\eta\), do not suffice. Likewise, matching finitely many spatial moments does not control the full scaling function.

There is an exact even-resolvent form that can be used when ordinary Taylor remainders become singular. Put \(b=\cos k-1\), \(s=\sin k\),

\[
R_b=(\eta-iK_0-ibV_2)^{-1},\qquad
\overline R_k=(R_k+R_{-k})/2.
\]

The two resolvent equations at \(k\) and \(-k\) imply

\[
\boxed{\overline R_k
=R_b-s^2R_bV_1R_bV_1\overline R_k.}
\tag{17}
\]

No Neumann-series convergence is asserted in (17). The scalar memory equals \(c\langle u,\overline R_ku\rangle\) by evenness. This keeps repeated pairs of \(V_1\) insertions intact while retaining the full cosine term in \(R_b\); it offers a resummation form if a uniform fourth-derivative bound is inaccessible.

## Continuation

The concrete next target is (14), together with control of the higher-order remainder or of (17). The exact Ward identity makes the necessary quadratic cancellation physically identifiable and gives the high-frequency check (9). It does not establish the Abelian current-spreading limit or a uniform higher-order estimate for this Ising chain.
