# Energy inequality for the pair resolvent

Date: 2026-11-15. Status: exact passivity bounds, an explicit limitation, and an actual current-gauge estimate. The diffusion proposition remains unresolved. This batch reread the entry and current status, and starts from the pair identity in [multipacket-coupling.md](multipacket-coupling.md).

## Result

The two gradient factors in the pair self-energy do yield a uniform bound, but in the dissipation metric supplied by the complementary bath. Let

\[
R_F=(\eta-iK_{F,k})^{-1},\quad
G=\mathcal U^\dagger R_F\mathcal U,\quad
H=\operatorname{Re}G,\quad
A=\eta+d^2D_k^\dagger G D_k,
\qquad d=2g/\sqrt\chi.
\]

Then

\[
\boxed{
\left\|d^2H^{1/2}D_kA^{-1}D_k^\dagger H^{1/2}\right\|\le1.}
\tag{1}
\]

No regularity of the central bath or absence of its slow modes is assumed. Converting (1) to an ordinary gradient-resolvent bound requires a lower bound on \(H\), not an upper limiting-absorption bound. Finite local bandwidth gives a lower bound proportional to \(\eta\), which is exactly the marginal order for an \(\eta\)-weighted curvature estimate. An explicit passive model below shows why the two gradients alone cannot improve that order.

There is nevertheless useful source-specific control without improved coercivity: a source \(K_{F,0}v\) whose primitive satisfies \(\mathcal U^\dagger v=0\) has a pair-mediated resolvent correction bounded by \(\eta\|v\|^2\). This applies to the actual density-gauge current difference.

## Intrinsic bound

At positive \(\eta\), the self-adjointness of \(K_{F,k}\) gives

\[
H=\eta\mathcal U^\dagger R_F^\dagger R_F\mathcal U
=\eta\mathcal U^\dagger R_FR_F^\dagger\mathcal U\ge0.
\tag{2}
\]

Put \(X=dH^{1/2}D_k\). Then

\[
\operatorname{Re}A=\eta+X^\dagger X=:E.
\]

Since \(A=E+i\operatorname{Im}A\),

\[
A^{-1}=E^{-1/2}(1+iC)^{-1}E^{-1/2},
\qquad C=E^{-1/2}(\operatorname{Im}A)E^{-1/2}=C^\dagger.
\]

Both \((1+iC)^{-1}\) and \(XE^{-1/2}\) are contractions. Thus \(\|XA^{-1}X^\dagger\|\le1\), proving (1). This argument retains the imaginary part of the memory operator and needs no commutativity between \(G\) and the gradients.

If one can prove the coercivity estimate

\[
\operatorname{Re}G(k,\eta)\ge\gamma(\eta)I,
\tag{3}
\]

then (1) immediately implies

\[
\boxed{\|D_kA^{-1}D_k^\dagger\|
\le\frac1{d^2\gamma(\eta)}.}
\tag{4}
\]

This is a lower spectral-weight requirement on the bath channel. It is distinct from the full-bath uniform upper bound already excluded by the energy-pair Weyl sequence.

## What locality supplies

The current-energy isometry \(\mathcal U\) uses two separated packets of fixed local complexity. Its span can be arbitrarily long, but each constituent Pauli word has at most four nonidentity factors. A commutator with the local Hamiltonian acts only near those occupied sites. Consequently

\[
\sup_k\|K_{F,k}\mathcal U\|\le C_U<\infty.
\tag{5}
\]

For example, writing \(s=1+|g|+|h|\), a conservative explicit bound is

\[
C_U\le\frac{\sqrt2\,8(2+|g|+|h|)s}{\sqrt\chi}.
\tag{6}
\]

To obtain it, each occupied site contributes at most \(2(|g|+|h|)\) in absolute onsite commutator coefficients, and at most two neighboring bonds contribute \(2\) each. There are at most four occupied sites. Each fixed output word pattern defines an isometric shift of the separation coordinate; summing its coefficients gives the displayed bound for one channel, and combining the two channels costs \(\sqrt2\). Compression to the energy-orthogonal and pair-complement spaces cannot increase the norm. The bound is deliberately loose; its finite, momentum-independent character is the relevant point.

For any unit channel vector \(w\), Cauchy–Schwarz with the positive operator \(\eta^2+K_{F,k}^2\) gives

\[
\langle w,Hw\rangle
=\eta\langle\mathcal Uw,(\eta^2+K_{F,k}^2)^{-1}\mathcal Uw\rangle
\ge\frac{\eta}{\eta^2+\|K_{F,k}\mathcal Uw\|^2}.
\]

Hence the actual Ising chain satisfies

\[
\boxed{H\ge\frac{\eta}{\eta^2+C_U^2}I.}
\tag{7}
\]

This gives

\[
\|D_kA^{-1}D_k^\dagger\|
\le\frac{\eta^2+C_U^2}{d^2\eta}.
\tag{8}
\]

The elementary bound \(\|D_k\|^2/\eta\le8/\eta\) can be better numerically, but both have order \(\eta^{-1}\). No finite collection of upper bounds on local spectral moments upgrades (7) to nonvanishing low-frequency spectral weight.

For comparison, a lower operator bound on spectral mass of the form

\[
\mathcal U^\dagger\mathbf1_{[-\eta,\eta]}(K_{F,k})\mathcal U
\ge c\eta^\nu I
\]

would imply \(H\ge(c/2)\eta^{\nu-1}I\). The useful improvement is \(\nu<2\), rather than necessarily the stronger \(\nu=1\) associated with a positive regular spectral density. Such a lower bound has not been proved for this channel.

## Passive counterexample

The failure to improve \(\eta^{-1}\) from passivity alone is sharp. Keep any bounded nonzero gradient \(D\), and take a complementary bath with two copies of its channel space:

\[
K_F=m\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
\mathcal Uw=\frac1{\sqrt2}(w,w),\qquad m>0.
\]

Then

\[
G=\frac{\eta}{\eta^2+m^2}I,
\qquad
A=\eta\left[1+\frac{d^2}{\eta^2+m^2}D^\dagger D\right].
\]

These are realized by the self-adjoint full block generator

\[
K=\begin{pmatrix}
0&idD^\dagger\mathcal U^\dagger\\
-id\mathcal UD&K_F
\end{pmatrix}.
\tag{9}
\]

If \(\lambda_*>0\) belongs to the spectrum of \(D^\dagger D\), then

\[
\|DA^{-1}D^\dagger\|
\ge\frac1\eta
\frac{\lambda_*}{1+d^2\lambda_*/(\eta^2+m^2)}.
\tag{10}
\]

The resolvent thus diverges as \(\eta^{-1}\) despite exact gradients and passivity. The opposite bath frequencies cancel their reactive part and leave a zero band in the full generator. A fixed finite-order momentum zero in an endpoint source does not remove that zero band at every other momentum.

This model is not a counterexample to the target Ising diffusion statement. It disproves an inference from the pair Schur-complement algebra, finite bath bandwidth, and positivity alone. A propagation or channel-coercivity input is indispensable for an ordinary uniform gradient bound.

## Source estimate

Let \(a,b\) be vectors in the pair-complement space. The exact correction to the complementary resolvent caused by restoring the pair sector is

\[
\Delta_{a,b}
=-d^2\left\langle
\mathcal U^\dagger R_F^\dagger a,
D_kA^{-1}D_k^\dagger\mathcal U^\dagger R_F b
\right\rangle.
\tag{11}
\]

Equation (1) gives the source-sensitive bound

\[
|\Delta_{a,b}|
\le
\|H^{-1/2}\mathcal U^\dagger R_F^\dagger a\|
\|H^{-1/2}\mathcal U^\dagger R_F b\|.
\tag{12}
\]

Polar decomposition in (2) yields

\[
\|H^{-1/2}\mathcal U^\dagger R_F^{(\dagger)}a\|
\le\frac{\|a\|}{\sqrt\eta}.
\tag{13}
\]

This is the marginal \(\eta^{-1}\) bound for fixed endpoints. It becomes better when an endpoint is a time derivative. If \(a=K_{F,k}v\) and \(\mathcal U^\dagger v=0\), the resolvent identity cancels the instantaneous term:

\[
\mathcal U^\dagger R_FK_{F,k}v
=-i\eta\mathcal U^\dagger R_Fv,
\qquad
\mathcal U^\dagger R_F^\dagger K_{F,k}v
=i\eta\mathcal U^\dagger R_F^\dagger v.
\]

Consequently

\[
\|H^{-1/2}\mathcal U^\dagger R_F^{(\dagger)}K_{F,k}v\|
\le\sqrt\eta\|v\|.
\tag{14}
\]

For two such derivative sources,

\[
\boxed{|\Delta_{K_Fv,K_Fw}|\le\eta\|v\|\|w\|,}
\tag{15}
\]

while a cross term with an arbitrary fixed source obeys

\[
|\Delta_{K_Fv,b}|\le\|v\|\|b\|.
\tag{16}
\]

These estimates are uniform at small frequency without assuming a regular central bath. They control a specific propagated response, not merely a static contact vertex.

## Actual gauge current

At zero total momentum the onsite-assigned and symmetric currents differ by

\[
j_q-j_{\mathrm{sym}}=iK_0a_Q,
\qquad
a_Q=Q\frac{gX+hZ}{2},
\qquad
\|a_Q\|^2=\frac{g^2+h^2}{4\chi}.
\tag{17}
\]

The primitive \(a_Q\) has support at most two, so it is orthogonal to both the separated-pair range and \(\mathcal U\). Also \(K_0a_Q=K_{F,0}a_Q\), since its derivative is still a short local current. Thus (15) proves the actual estimate

\[
\boxed{
|\Delta_{j_q-j_{\mathrm{sym}},\,j_q-j_{\mathrm{sym}}}|
\le\eta\frac{g^2+h^2}{4\chi}.}
\tag{18}
\]

Since \(\|j_{\mathrm{sym}}\|^2=2g^2\), (16) gives

\[
|\Delta_{j_q,j_q}-\Delta_{j_{\mathrm{sym}},j_{\mathrm{sym}}}|
\le\sqrt{\frac{2g^2(g^2+h^2)}\chi}
+\eta\frac{g^2+h^2}{4\chi}.
\tag{19}
\]

Divide these expressions by \(\chi\) when using susceptibility-normalized current responses. In particular, changing the current gauge cannot create a new \(\eta^{-1}\) divergence in this pair-mediated zero-momentum response. This establishes part of the gauge conversion dynamically. It does not yet differentiate the response in momentum, so it does not by itself control the full curvature coefficient.

## Full gauge identity

There is a stronger identity for the full density correlations, independent of the pair elimination. Let \(F=gX+hZ\) and \(v=g^2+h^2\). In the centered-word representation, remove a common phase from the two density vectors to write

\[
E_k=|ZZ\rangle+\cos(k/2)|F\rangle,
\qquad Q_k=E_k-i\sin(k/2)|F\rangle.
\]

The combined antiunitary of reflection and microscopic complex conjugation fixes \(E_k,F\) and commutes with the centered self-adjoint generator. Its reciprocity identity gives

\[
\langle F,e^{itL_k}E_k\rangle
=\langle E_k,e^{itL_k}F\rangle.
\]

The two cross terms therefore cancel exactly:

\[
\boxed{S_q(k,t)=S_e(k,t)+\sin^2(k/2)C_F(k,t),}
\quad
C_F(k,t)=\sum_xe^{-ikx}\tau\bigl(\alpha_t(F_x)F_0\bigr).
\tag{20}
\]

Since \(|C_F(k,t)|\le v\), this improves the previously sufficient \(O(|k|)\) gauge bound to

\[
\sup_t|S_q(k,t)-S_e(k,t)|\le v\sin^2(k/2).
\tag{21}
\]

At zero momentum, reflection makes the symmetric current odd and \(iK_0a_Q\) even. Their cross correlations vanish at every time. Writing

\[
\mathcal R_F(\eta)=\langle F,(\eta-iL_0)^{-1}F\rangle,
\]

the spectral identity for a time derivative gives

\[
\boxed{
M_q(0,\eta)-M_e(0,\eta)
=\frac{\eta v-\eta^2\mathcal R_F(\eta)}{4\chi}.}
\tag{22}
\]

This is nonnegative. Removing the known energy component of \(F\) sharpens its upper bound to

\[
0\le M_q(0,\eta)-M_e(0,\eta)
\le\frac{\eta v}{4\chi^2}.
\tag{23}
\]

Indeed \(\|QF\|^2=v/\chi\), and the derivative response is bounded by \(\eta\|QF\|^2\). Thus the two zero-momentum Abel conductivities have the same finite limit whenever either limit exists, with an explicit \(O(\eta)\) error. This exact full-response identity complements the pair-specific bounds (18)–(19).

## Strength needed for curvature

The Ward identity requires \(\eta\mathcal C_2(\eta)\to0\). If a pair contribution after the Ward subtraction has the form in (11), the sufficient source condition is

\[
\eta
\|H^{-1/2}w_L(\eta)\|
\|H^{-1/2}w_R(\eta)\|\longrightarrow0,
\tag{24}
\]

with the actual propagated endpoints retained. This is weaker than a uniform operator bound on the pair resolvent. Alternatively, if \(H\ge c\eta^\alpha I\) and the ordinary endpoint norms grow as \(O(\eta^{-\beta_L})\) and \(O(\eta^{-\beta_R})\), then

\[
\alpha+\beta_L+\beta_R<1
\tag{25}
\]

is sufficient to make that contribution negligible after multiplication by \(\eta\). For bounded endpoints, any \(\alpha<1\) would suffice; uniform coercivity is unnecessary. The actual curvature contains additional propagated vertices, and no bound on their \(\beta\) exponents is asserted here.

The present unconditional estimates reach the critical exponent for generic endpoints and beat it for derivative endpoints. Further progress needs a source-specific cancellation or improved channel spectral weight. Positivity and the two gradient factors do not supply either automatically.
