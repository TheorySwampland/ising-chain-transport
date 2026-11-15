# The short-channel update in the physical balanced bath

Date: 2026-11-15. Status: exact finite-rank physical-bath formula and sufficient selected conditions for diffusive-scale memory stability. The conditions are not proved for the chain. The cosine vertex and moving energy projection are retained throughout.

## Physical family and memory

Use the balanced generator, physical current, and moving density

\[
\widehat L_k=L_0+sC+t\mathsf F_\Sigma,
\qquad s=2\sin(k/2),\quad t=\cos(k/2)-1,
\]

\[
j=g(YZ-ZY),\qquad
E_k=ZZ+\cos(k/2)(gX+hZ),
\quad e_k=\|E_k\|^2=1+(g^2+h^2)\cos^2(k/2).
\tag{1}
\]

The exact identity \(\widehat L_kE_k=-sj\) is unchanged. Let \(Q_k=I-|E_k\rangle\langle E_k|/e_k\). Define the two isometries

\[
Ue_i=p_i/\sqrt2,\qquad Ve_i=q_i/\sqrt2,
\]

\[
p_1=XIZ-ZIX,\ p_2=XZZ-ZZX,
\qquad q_1=XIY+YIX,\ q_2=XZY+YZX.
\]

Their ranges are mutually orthogonal and orthogonal to \(E_k\) for every \(k\). Since \(CU=gV\) and \(CV=gU\), the exact local component is

\[
C_b=g(UV^\dagger+VU^\dagger).
\]

Remove only this component from the physical bath:

\[
\boxed{
K_*(k)=Q_k[L_0+s(C-C_b)+t\mathsf F_\Sigma]Q_k\big|_{Q_k\mathcal H},
\quad K(k)=K_*(k)+sC_b.}
\tag{2}
\]

The compression is self-adjoint on its natural domain: \(E_k\) is local and the removed one-dimensional off-diagonal coupling is bounded. Neither \(Q_k\) nor the cosine term is replaced by its zero-momentum value. Because \(C_bE_k=0\), the baseline full generator also has the same density-current coupling \(-sj\).

For \(\eta>0\), let

\[
R_*=(\eta-iK_*)^{-1},\quad R=(\eta-iK)^{-1},
\qquad m_*=\langle j,R_*j\rangle,\quad m=\langle j,Rj\rangle.
\]

Both current scalars are positive and real. The exact physical memory functions are

\[
\mathcal M_*=m_*/e_k,\qquad \mathcal M=m/e_k,
\qquad \Delta\mathcal M=(m-m_*)/e_k.
\tag{3}
\]

For example the density resolvent is \(e_k/[\eta+s^2\mathcal M(k,\eta)]\). Thus comparison of the two current scalars, with this susceptibility factor, compares the physical memories directly.

## Dressed finite data

Put \(F=(U,V):\mathbb C^4\to Q_k\mathcal H\), and define

\[
G=F^\dagger R_*F,
\qquad a=U^\dagger R_*j,\qquad b=V^\dagger R_*j.
\]

All these quantities depend on \((k,\eta)\). They are dressed by the remaining physical momentum dependence in (2).

Let \(S\) be linear \(Y\) parity. It anticommutes with \(K_*\), while it fixes \(E_k,U\) and negates \(V,j\). Consequently \(SR_*S=R_*^\dagger\), and

\[
\boxed{
G=\begin{pmatrix}P&Z\\-Z^\dagger&Q\end{pmatrix},
\qquad P>0,\quad Q>0,
\qquad j^\dagger R_*F=(-a^\dagger,b^\dagger).}
\tag{4}
\]

The finite matrices \(P,Q\) are strictly positive at every \(\eta>0\); no uniform lower bound is claimed. They are compressions of \(\eta(\eta^2+K_*^2)^{-1}\) to the two same-parity source spaces.

The physical real structure simplifies (4). Let \(D\) denote coefficient conjugation in the Hermitian Pauli basis and \(\mathscr R\) reflection. The antiunitary \(\Theta=\mathscr RD\) anticommutes with \(K_*\) and therefore commutes with its resolvent. It negates \(U,j\) and fixes \(V,E_k\). Hence

\[
\boxed{P,Q\text{ are real symmetric},
\qquad Z=iT,\quad b=i\beta,
\qquad T,a,\beta\text{ are real}.}
\tag{5}
\]

Reflection alone relates \(k\) to \(-k\), rather than commuting with the nonzero-momentum bath. Thus \(P,Q,a\) are even in \(k\), while \(T,\beta\) are odd. At \(k=0\), \(T=\beta=0\). Their fixed-positive-\(\eta\) vanishing does not give a bound on the joint path \(\eta\asymp s^2\).

For interpretation, the baseline canonical corrector and symmetric resolvent part are

\[
a_{*,\eta}=-iK_*(\eta^2+K_*^2)^{-1}j,
\qquad x_{*,\eta}=\eta(\eta^2+K_*^2)^{-1}j.
\]

Then \(a=-U^\dagger a_{*,\eta}\) and \(i\beta=V^\dagger x_{*,\eta}\). The new \(V\) form factor is a same-parity current component; it is not part of the zero-momentum canonical corrector coefficient.

## Four-dimensional update

Let \(\lambda=sg\) and \(X=\begin{pmatrix}0&I\\I&0\end{pmatrix}\). The exact finite-rank identity is

\[
\boxed{
R=R_*+i\lambda R_*FX(I-i\lambda GX)^{-1}F^\dagger R_*.}
\tag{6}
\]

Write the dressed current form factors as \(U^\dagger Rj=x\) and \(V^\dagger Rj=iy\). They are real in these coordinates and satisfy

\[
\boxed{
\begin{pmatrix}A&\lambda P\\-\lambda Q&A^{\mathsf T}\end{pmatrix}
\binom{x}{y}=\binom a\beta,
\qquad A=I+\lambda T.}
\tag{7}
\]

The current update is

\[
\boxed{\Delta m:=m-m_*=\lambda(a^{\mathsf T}y+\beta^{\mathsf T}x).}
\tag{8}
\]

No expansion in \(s/\eta\), and no assumption that \(A\) is invertible, enters these identities.

## Positive Schur form

Define the two positive matrices

\[
H=A^{\mathsf T}P^{-1}A+\lambda^2Q,
\qquad K_f=AQ^{-1}A^{\mathsf T}+\lambda^2P,
\]

and vectors

\[
d=A^{\mathsf T}P^{-1}a-\lambda\beta,
\qquad e=AQ^{-1}\beta+\lambda a.
\]

For nonzero \(\lambda\), positivity follows from the terms \(\lambda^2Q\) and \(\lambda^2P\), even if \(A\) is singular. At \(\lambda=0\), \(A=I\), so positivity still holds. Eliminating one block of (7) gives

\[
\boxed{x=H^{-1}d,\qquad y=K_f^{-1}e,}
\]

\[
\boxed{
\Delta m=a^{\mathsf T}P^{-1}a-d^{\mathsf T}H^{-1}d
=e^{\mathsf T}K_f^{-1}e-\beta^{\mathsf T}Q^{-1}\beta.}
\tag{9}
\]

In particular

\[
-\beta^{\mathsf T}Q^{-1}\beta\le\Delta m\le a^{\mathsf T}P^{-1}a.
\tag{10}
\]

Unlike the isolated zero-momentum update, the sign of the dressed correction is not fixed. The lower bound is consistent with positivity of the full scalar: the compression of \(\operatorname{Re}R_*\) to \((V,j)\) is

\[
\begin{pmatrix}Q&i\beta\\-i\beta^{\mathsf T}&m_*\end{pmatrix}\ge0,
\qquad \boxed{\beta^{\mathsf T}Q^{-1}\beta\le m_* .}
\tag{11}
\]

This controls the magnitude of a possible negative correction by the selected baseline current response, but does not force that correction to vanish.

## Selected approximation cost

The positive Schur form supplies a sufficient condition more useful than bounding the inverse of the full four-dimensional update matrix. Put

\[
B=\beta^{\mathsf T}Q^{-1}\beta,
\]

\[
\boxed{
\begin{aligned}
E_0&=\min_{u\in\mathbb R^2}
\left\{\|P^{-1/2}(a-Au)\|^2
+\lambda^2\|Q^{1/2}u\|^2\right\}\\
&=\lambda^2a^{\mathsf T}K_f^{-1}a\ge0.
\end{aligned}}
\tag{12}
\]

Completing the square in (9) gives the exact variational formula

\[
\Delta m=\min_u\left\{
\|P^{-1/2}(a-Au)\|^2+
\lambda^2\|Q^{1/2}u\|^2+2\lambda\beta^{\mathsf T}u
\right\}.
\]

Equivalently, \(\Delta m+B\) is the minimum of

\[
\|P^{-1/2}(a-Au)\|^2+
\|\lambda Q^{1/2}u+Q^{-1/2}\beta\|^2.
\]

The lower bound is therefore \(-B\). At the minimizer defining \(E_0\), the squared second-term norm without \(\beta\) is at most \(E_0\), so Cauchy–Schwarz gives

\[
\boxed{
-B\le\Delta m\le E_0+2\sqrt{BE_0},
\qquad
|\Delta m|\le(\sqrt B+\sqrt{E_0})^2.}
\tag{13}
\]

These bounds retain current-source information and require no uniform estimate on the bath or the full finite matrix inverse.

Two explicit trial bounds make (12) actionable. The trial \(u=a\) gives

\[
\boxed{
E_0\le\lambda^2\left[
a^{\mathsf T}Qa+(Ta)^{\mathsf T}P^{-1}(Ta)\right].}
\tag{14}
\]

If \(A\) is invertible at the parameters under consideration, the trial \(u=A^{-1}a\) gives

\[
\boxed{E_0\le\lambda^2\|Q^{1/2}A^{-1}a\|^2.}
\tag{15}
\]

Only this selected inverse direction is needed in (15); a norm bound on \(A^{-1}\) is unnecessary. Equation (12), unlike (15), remains valid through singular values of \(A\).

There is a weaker condition when the selected baseline current response is bounded. Let

\[
x_0=H^{-1}A^{\mathsf T}P^{-1}a,
\qquad B_{\mathrm{eff}}=\lambda^2\beta^{\mathsf T}H^{-1}\beta\le B.
\]

Expanding (9) gives the exact cancellation formula

\[
\boxed{\Delta m=E_0+2\lambda\beta^{\mathsf T}x_0-B_{\mathrm{eff}}.}
\tag{15a}
\]

The vector \(x_0\) minimizes (12), so \(\lambda^2x_0^{\mathsf T}Qx_0\le E_0\). Therefore

\[
\boxed{|\Delta m|\le E_0+B_{\mathrm{eff}}+2\sqrt{BE_0}.}
\tag{15b}
\]

This retains the actual negative term instead of replacing it by the larger bound \(B\). If \(A\) is invertible, positivity of \(H\) also gives the selected estimate

\[
\boxed{
B_{\mathrm{eff}}
\le\lambda^2\|P^{1/2}A^{-\mathsf T}\beta\|^2.}
\tag{15c}
\]

Again only the displayed inverse direction is needed. For example, a small \(P\) can suppress this term even when \(B\) has a nonzero limit.

## Diffusive-scale sufficient condition

All quantities in the following statement are evaluated in the baseline physical bath (2), at \(\eta=s^2z\). For each compact interval \(0<z_0\le z\le z_1<\infty\), suppose

\[
\boxed{
\sup_{z\in[z_0,z_1]}B(k,s^2z)\longrightarrow0,
\qquad
\sup_{z\in[z_0,z_1]}E_0(k,s^2z)\longrightarrow0.}
\tag{16}
\]

Then (3) and (13), with \(e_k\ge1\), prove

\[
\boxed{
\sup_{z\in[z_0,z_1]}
|\mathcal M(k,s^2z)-\mathcal M_*(k,s^2z)|\longrightarrow0.}
\tag{17}
\]

For example it is enough to combine \(B\to0\) with the explicit selected condition

\[
\eta\left[
a^{\mathsf T}Qa+(Ta)^{\mathsf T}P^{-1}(Ta)\right]\longrightarrow0
\tag{18}
\]

uniformly on these paths, since \(\lambda^2=g^2\eta/z\). Alternatively, any selected trial \(u(k,\eta)\) making the two nonnegative terms in (12) vanish proves the second condition in (16).

If the baseline memory has a joint limit \(D\), (17) transfers that limit to the full physical memory. Neither the baseline limit nor (16) is established here. The criterion concerns only the finite source matrices and the dressed current form factors; it is not a full-bath limiting-absorption assumption.

When \(m_*\) is uniformly bounded on the same paths, the condition \(B\to0\) can be weakened to \(B_{\mathrm{eff}}\to0\). Indeed, (11) bounds \(B\), and (15b) shows that

\[
\boxed{
\sup_z m_*(k,s^2z)<\infty,
\qquad \sup_z E_0(k,s^2z)\to0,
\qquad \sup_z B_{\mathrm{eff}}(k,s^2z)\to0
}
\tag{18a}
\]

also suffices for (17), with the boundedness uniform for small \(k\) and \(z\in[z_0,z_1]\). In particular a finite baseline memory limit already supplies the boundedness needed here. Under invertibility of \(A\), a concrete sufficient pair is

\[
\lambda^2\|Q^{1/2}A^{-1}a\|^2\to0,
\qquad
\lambda^2\|P^{1/2}A^{-\mathsf T}\beta\|^2\to0.
\tag{18b}
\]

Thus disappearance of the whitened same-parity overlap \(B\) is sufficient but is not required by the sharper selected estimate.

## Why the cross block matters

At zero momentum, reflection forces \(T=\beta=0\). Then (9) reduces exactly to the positive isolated-channel formula in [two-source-vertex-resolvent.md](two-source-vertex-resolvent.md). At nonzero momentum the remaining vertex changes reflection parity, so neither quantity may be discarded.

There are two separate effects. The same-parity form factor \(\beta\) introduces the negative term in (9) and the interference term in the variational formula. Even bounded baseline current response only implies \(B\le m_*\), rather than \(B\to0\). The cross block \(T=-iZ\) changes \(A=I+\lambda T\) and therefore the selected input seen by the finite update. With \(\beta=0\), the correction remains positive and equals \(E_0\), but a nearly singular \(A\) can change its size substantially.

Chiral positivity supplies a useful bound, but not the needed vanishing. With \(M=(\eta^2+K_*^2)^{-1}\), a Gram matrix of \(\sqrt\eta M^{1/2}U\) and \(M^{1/2}K_*V/\sqrt\eta\) gives

\[
\begin{pmatrix}P&T\\T^{\mathsf T}&\eta^{-1}I-Q\end{pmatrix}\ge0,
\qquad
\boxed{T^{\mathsf T}P^{-1}T+Q\le\eta^{-1}I.}
\tag{19}
\]

The resulting estimate from (14) is only \(E_0\le\lambda^2\|a\|^2/\eta\). On the diffusive path, bounded \(a\) makes this an order-one bound, not a vanishing one. Thus (19) cannot replace the selected cross-block control in (18).

The sufficient conditions are not necessary: nonzero terms in the exact Schur difference may cancel. Their purpose is a robust positive estimate that can be checked on selected dressed data. Zero-momentum source regularity alone does not verify these moving-bath conditions, and no approximation to the cosine vertex or moving projection has been used to assert otherwise.

The [chiral response certificate](chiral-response-certificate.md) encloses these finite form factors through stationary residual-Gram identities. The [single physical comparison](dressed-local-vertex-computation.md) certifies a nonzero dressed current–$q_1$ overlap and bounds the contact's memory effect at one momentum, with unresolved sign. The [comparison family](dressed-source-symmetry-counterexample.md) exhibits nonvanishing dressed feedback despite a gapped input and positive initial current response; it is not the Ising generator.

The subsequent [source-specific stability theorem](dressed-source-stability.md) supplies sufficient zero-momentum source conditions for the dressed estimates, using an intermediate scale and the exact moving-projection lift. The [saved-matrix postprocessing](physical-selected-cost-certificate.md) certifies finite positive intervals for both $E_0$ and $B_{\rm eff}$ at the existing physical point without another transport solve. Neither result proves their required asymptotic vanishing for the chain.
