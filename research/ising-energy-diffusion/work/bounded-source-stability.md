# Bounded source response and the missing compactness condition

Date: 2026-11-15. Status: a sufficient selected-source theorem and a fixed-operator comparison showing that bounded atomless source responses alone do not imply it. The comparison preserves the balanced structural identities but is not the Ising generator. No numerical calculation is used.

## Result

Bounded, nonzero zero-momentum Abel responses of both short source pairs do **not** suffice to remove their dressed memory contribution. This remains false when the operators are fixed and bounded, the remainder annihilates both source pairs, the density moves exactly as prescribed, and even \((\overline K_*(k)-L_0)U=(\overline K_*(k)-L_0)V=0\) identically.

A weaker replacement for the vanishing-product condition is available. Let \(A_\epsilon^X\) be the zero-momentum canonical corrector of the source map \(X\in\{U,V\}\). Assume

\[
\mu_U(\epsilon),\mu_V(\epsilon)\le M_0,
\qquad
\boxed{\chi_X(\epsilon):=
\epsilon\|C_{\rm rem}A_\epsilon^X\|^2\longrightarrow0}
\tag{1}
\]

for **either** one of the two source maps. Then, uniformly for \(z\) in compact positive intervals at \(\eta=s^2z\),

\[
\boxed{|m(k,\eta)-m_*(k,\eta)|=o(1+m_*(k,\eta)).}
\tag{2}
\]

Boundedness of either current-response family consequently implies boundedness of the other and absolute convergence of their difference to zero. They then share every finite memory limit, with the common physical susceptibility normalization. This does not prove that either family is bounded.

Condition (1) allows the ordinary descendant norm to diverge, as long as its squared norm is \(o(\epsilon^{-1})\). It is therefore much weaker than the bounded-norm alternative in [dressed-source-stability.md](dressed-source-stability.md). Compactness of \(C_{\rm rem}\) on the selected source cyclic subspace implies it; annihilation of the source vectors themselves does not.

The comparison below has

\[
\mu_U(\epsilon)=\mu_V(\epsilon)=\arctan(1/\epsilon)\longrightarrow\pi/2,
\qquad
\chi_U(\epsilon),\chi_V(\epsilon)\longrightarrow\pi/4.
\tag{3}
\]

It gives a nonzero dressed memory correction and thus separates the bounded-response hypothesis from the additional selected compactness in (1).

## Selected stability theorem

Retain the physical moving-projection and cosine terms, and the notation \(P,Q,a,\beta,T\) of [physical-two-source-resolvent.md](physical-two-source-resolvent.md). The source-corrector variational bounds, with all moving-density contacts included, give trial costs

\[
E_X(s,\epsilon)\le C_z\left[
\frac{s^2}{\epsilon}+\frac{\epsilon}{s^2}
+\|C_{\rm rem}A_\epsilon^X\|^2\right],
\tag{4}
\]

under the bounded zero-momentum source responses. The constant is uniform for small \(|s|\) and \(z\) in a compact positive interval. For \(V\), this follows directly from the exact reflection-split trial in the preceding note. For \(U\), its primitive is already orthogonal to \(E_k\); the leading term is \(Q_kC_{\rm rem}A_\epsilon^U\), whose norm is at most the uncompressed one. The cosine remainder contributes to \(s^2/\epsilon\).

Choose \(\epsilon=|s|\) for the source without the little-\(o\) hypothesis. Boundedness of \(C_{\rm rem}\) gives \(E_X=O(|s|^{-1})\). For the selected source, put \(\epsilon=|s|\theta(s)\), where

\[
D(t)=\sup_{0<\epsilon\le t}\chi_X(\epsilon),
\qquad
\theta(s)=\sqrt{|s|}+\sqrt{D(|s|)}.
\tag{5}
\]

For small \(s\), \(\theta\to0\) and \(\epsilon\le|s|\). Multiplying (4) by \(|s|\) bounds it by a constant times

\[
\frac{s^2}{\theta}+\theta+
\frac{\chi_X(|s|\theta)}{\theta}\longrightarrow0.
\tag{6}
\]

Thus one of the dressed source costs is \(o(|s|^{-1})\), and the other is \(O(|s|^{-1})\).

For the current form factor, a finite contact also appears if the selected block is \(U\). It causes no extra hypothesis. Bounded source response implies

\[
\sqrt\epsilon A_\epsilon^U\rightharpoonup0,
\qquad
\epsilon\|(A_\epsilon^U)^\dagger j\|^2\longrightarrow0.
\tag{7}
\]

To see the weak convergence, the normalized correctors are bounded in norm. Their multiplier tends uniformly to zero away from the zero-frequency spectral window, and they have no invariant component. Splitting a fixed test vector into a small punctured window and its complement proves weak convergence. The finite source dimension gives the corresponding statement for every column. When \(X=U\), include the second quantity in (7) in the envelope \(D\) of (5). Then \(|s|\|(A_\epsilon^U)^\dagger j\|^2\to0\) at the chosen smaller scale as well.

The opposite-reflection source contacts vanish exactly:

\[
(A_\epsilon^U)^\dagger V=0,
\qquad (A_\epsilon^V)^\dagger U=0.
\]

Integration by parts against the dressed resolvent and the trial residual gives

\[
\|P\|\le E_U,\quad \|Q\|\le E_V,
\quad \|T\|\le\sqrt{2E_UE_V},
\]

\[
\|a\|^2\le2\|c_U\|^2+4E_Um_*,
\qquad \|\beta\|^2\le\|Q\|m_*.
\tag{8}
\]

Here \(c_U=(A_\epsilon^U)^\dagger j\), with the chosen source scale. Therefore \(s^2\|P\|\|Q\|\to0\) and \(s\|T\|\to0\). The positive finite-rank Schur matrix has \(A=I+sgT\to I\). Its selected estimates yield

\[
E_0=o(1+m_*),\qquad B_{\rm eff}=o(m_*),
\]

and, since \(B\le m_*\),

\[
|m-m_*|\le E_0+B_{\rm eff}+2\sqrt{m_*E_0}
=o(1+m_*).
\]

This proves (2). If \(m\) is bounded, the inequality \(m_*\le m+o(1+m_*)\) bounds \(m_*\); the converse is immediate. The susceptibility stays between one and \(\chi\), so the same conclusion applies to the physical memories.

For the actual source parities, \(C_bA_\epsilon^U=C_bA_\epsilon^V=0\), hence \(C_{\rm rem}A_\epsilon^X=CA_\epsilon^X\). More generally every compact perturbation of the vertex has vanishing action on the weakly convergent normalized correctors in (7). In particular every fixed finite-rank source contact already satisfies the required little-\(o\). The unresolved condition concerns the noncompact remainder acting on the selected corrector family.

## Fixed continuum comparison

The counterexample uses a direct integral over \(x\in(0,1)\), with Lebesgue measure. All source vectors below are fixed functions of \(x\), and all generator and vertex operators are fixed bounded operators. Only the prescribed scalar coefficients \(s\) and \(c-1\), with \(c=\cos(k/2)\), vary.

The first fibre block has basis \(u,r_u,z_u\), with reflection and \(Y\) parities

\[
u:(-,+),\qquad r_u:(-,-),\qquad z_u:(+,+).
\]

Define

\[
L_0u=ixr_u,\qquad L_0r_u=-ixu,
\qquad C_*r_u=z_u,\quad C_*z_u=r_u.
\tag{9}
\]

The second fibre block has even-\(Y\) basis \(a,b,t\) and odd-\(Y\) basis \(v,w,d,z\). Their reflection parities are

\[
a,b,v,w:+1,\qquad t,d,z:-1.
\]

Its nonzero zero-momentum couplings are

\[
L_0a=ixv,\quad L_0v=-ixa,
\qquad L_0b=ixw,\quad L_0w=-ixb,
\]

\[
L_0t=ixd,\quad L_0d=-ixt.
\]

The real symmetric remainder has only the edges

\[
\boxed{C_*:\quad a\leftrightarrow z,\quad
b\leftrightarrow z,\quad t\leftrightarrow w,}
\tag{10}
\]

each with coefficient one. Omitted actions vanish. In the first block \(C_*u=0\), and in the second \(C_*v=0\).

Use the normalized constant source functions \(U(x)=u\), \(V(x)=v\), and add the finite-rank contact

\[
C_b=g(|U\rangle\langle V|+|V\rangle\langle U|).
\tag{11}
\]

It is a global rank-two operator, not a fibrewise contact. The fibrewise remainder annihilates both fixed source vectors exactly. Thus \(CU=gV\), \(CV=gU\) for \(C=C_*+C_b\), and the actual source-channel reduction is preserved.

At zero momentum both source measures are atomless and

\[
\boxed{\mu_U(\eta)=\mu_V(\eta)
=\int_0^1\frac\eta{\eta^2+x^2}\,dx
=\arctan(1/\eta).}
\tag{12}
\]

Their full spectral-window masses are \(O(r)\). The zero modes in the bath at \(s=0\) have no overlap with either source.

## Positive initial current response

Use \(j_f(x)=J_f\sqrt{x}\,d\) in the second block. Add an independent two-dimensional continuum block \((t_c,d_c)\), with reflection \(-1\), opposite \(Y\) parities, and

\[
L_0t_c=ixd_c,\qquad L_0d_c=-ixt_c.
\]

Its remainder vertex vanishes. Set \(j_c(x)=J_cd_c\), and \(j=j_f+j_c\), choosing positive constants with

\[
J_f^2/2+J_c^2=2g^2.
\]

Then the current has exactly the physical norm, is real and odd in both symmetries, has no initial atom, and

\[
\boxed{
m_j(0,\eta)=\frac{J_f^2\eta}{2}\log(1+\eta^{-2})
+J_c^2\arctan(1/\eta)
\longrightarrow D_0:=\frac\pi2J_c^2>0.}
\tag{13}
\]

The input block is initially independent of this current, so its canonical selected current coefficient is zero. Switching on \(C_b\) without the remainder leaves the current response unchanged.

## Dressed zero modes

Remove \(C_b\) and first omit the density embedding described below. The input block has the normalized zero mode

\[
n_+(x,s)=\frac{xz_u+isu}{\sqrt{x^2+s^2}}.
\]

Its dressed response is exactly

\[
\boxed{
P(s,\eta)=\frac{\sqrt{\eta^2+s^2}}\eta
\arctan\frac1{\sqrt{\eta^2+s^2}}.}
\tag{14}
\]

In the second block the matrix from odd to even \(Y\) parity is

\[
M_s(x)=
\begin{pmatrix}
-ix&0&0&s\\
0&-ix&0&s\\
0&s&-ix&0
\end{pmatrix}
\quad\text{on columns }(v,w,d,z).
\]

Its normalized zero mode is

\[
\boxed{
n_-(x,s)=
\frac{x^2z-isx(v+w)-s^2d}{x^2+s^2}.}
\tag{15}
\]

The positive squared nonzero frequencies are

\[
x^2+s^2,\qquad x^2+s^2\pm |s|\sqrt{x^2+s^2}.
\]

Their minimum is at least \(x^2/2\). Consequently the nonzero-frequency contribution to \(Q\) is uniformly bounded. The current weight outside the zero mode satisfies

\[
\|P_{\perp n_-}j_f(x)\|^2
\le\frac{2J_f^2x^3}{x^2+s^2}.
\]

Its Abel contribution is therefore \(O(\eta\log(1+s^{-2}))\). The corresponding current-output cross term is at most the square root of this quantity times the bounded complementary output response, hence \(O(\sqrt{\eta\log(1+s^{-2})})\).

The leading contributions all come from (15):

\[
Q_0(s,\eta)=\frac{s^2}{\eta}
\int_0^1\frac{x^2}{(x^2+s^2)^2}\,dx,
\]

\[
\beta_0(s,\eta)=\frac{J_fs^3}{\eta}
\int_0^1\frac{x^{3/2}}{(x^2+s^2)^2}\,dx,
\quad V^\dagger R_*j=i\beta,
\]

\[
m_{f,0}(s,\eta)=\frac{J_f^2s^2}{2\eta(1+s^2)}.
\tag{16}
\]

For \(s\downarrow0\), \(\eta=s^2z\), substitution \(x=sy\) and elementary beta integrals give, uniformly on compact positive \(z\) intervals,

\[
\boxed{
P\sim\frac\pi{2sz},\qquad
Q\sim\frac\pi{4sz},\qquad
\beta\sim\frac{J_f\pi\sqrt2}{8\sqrt{s}\,z},
\qquad
m_*\longrightarrow D_0+\frac{J_f^2}{2z}.}
\tag{17}
\]

The integrals used are \(\int_0^\infty(1+y^2)^{-1}dy=\pi/2\), \(\int_0^\infty y^2(1+y^2)^{-2}dy=\pi/4\), and \(\int_0^\infty y^{3/2}(1+y^2)^{-2}dy=\pi\sqrt2/8\). Reflection supplies the negative-\(s\) behavior.

## Nonvanishing contact correction

The independent input block gives \(a=U^\dagger R_*j=0\) and \(Z=U^\dagger R_*V=0\) exactly. The finite-rank Schur formula therefore reduces to

\[
\boxed{m-m_*=-\frac{s^2g^2P\beta^2}{1+s^2g^2PQ}.}
\tag{18}
\]

Let

\[
\Omega^2=\frac{g^2\pi^2}{8},
\qquad C_\beta=\frac{J_f^2\pi}{8}.
\]

Equation (17) implies

\[
\boxed{
m(s,s^2z)-m_*(s,s^2z)
\longrightarrow-\frac{C_\beta\Omega^2}{z(z^2+\Omega^2)}\ne0.}
\tag{19}
\]

Both current-response families remain bounded on each compact positive \(z\) interval. The limit of the full response is positive; its largest subtracted coefficient \(J_f^2\pi/8\) is smaller than \(J_f^2/2\).

## Exact density and symmetry embedding

Add a density block \(e,b_d,y_d\), all reflection even, with \(e,b_d\) even in \(Y\) and \(y_d\) odd. Put \(B=g^2+h^2\), choose a fixed \(\omega_d>0\), and define

\[
L_0e=-i\sqrt B\,\omega_dy_d,
\quad L_0b_d=i\omega_dy_d,
\quad L_0y_d=i\sqrt B\,\omega_de-i\omega_db_d.
\]

Let \(F e=-i\sqrt B\,\omega_dy_d\), \(F y_d=i\sqrt B\,\omega_de\), and let its other actions vanish. Add

\[
C_{\rm density}=-(|e\rangle\langle j|+|j\rangle\langle e|)
\]

to the remainder vertex. Then

\[
L_s=L_0+s(C_*+C_{\rm density}+C_b)+(c-1)F,
\qquad E_s=e+c\sqrt B\,b_d
\]

obeys exactly

\[
\boxed{\|E_s\|^2=1+Bc^2,\qquad L_sE_s=-sj.}
\tag{20}
\]

Component conjugation negates \(L_0,F\) and fixes \(C\). Linear \(Y\) parity anticommutes with all three; reflection fixes \(L_0,F\) and negates \(C\). The source pairs and current have the required parities and stay orthogonal to \(E_s\). Taking \(\omega_d=1\) respects the physical bounds \(\|C\|\le2g\), \(\|F\|\le4g\): the fibre remainder has norm \(\sqrt2\), the density edge has norm \(\sqrt2g\), and the contact has norm \(g\), on orthogonal vertex subspaces.

After removing \(E_s\), its gapped complement \((r_s,y_d)\), where \(r_s=(c\sqrt B\,e-b_d)/\sqrt{1+Bc^2}\), has frequency \(\omega_d\sqrt{1+Bc^2}\). Its coupling to the channel current is \(\lambda_d=-sc\sqrt B/\sqrt{1+Bc^2}\). For either choice of contact, Schur elimination gives exactly

\[
m_{\rm physical}=
\frac{m_{\rm channel}}{1+a_dm_{\rm channel}},
\qquad
a_d=\lambda_d^2\frac\eta{\eta^2+\omega_d^2(1+Bc^2)}.
\tag{21}
\]

On \(\eta=s^2z\), \(a_d=O(s^4)\), and both channel responses are bounded by (17)–(18). Thus this embedding changes their limits only by \(O(s^4)\). The physical memory correction is the nonzero limit (19) divided by \(\chi=1+g^2+h^2\).

The source annihilation is exact even after this embedding: \(C_{\rm rem}U=C_{\rm rem}V=0\), and \(F\) annihilates both. The full-space moving-projection lift consequently has \((\overline K_*(k)-L_0)U=(\overline K_*(k)-L_0)V=0\) for every \(k\).

A second independent gapped pair \(U_2,V_2\), each paired by \(L_0\) with its opposite-\(Y\) partner, extends the construction to the physical two-column geometry. Add its contact \(g(U_2V_2^\dagger+V_2U_2^\dagger)\) and no current coupling. All displayed limits and response norms are unchanged.

## Where the selected condition fails

The zero-momentum source correctors in the two active blocks are

\[
A_\epsilon^U(x)=\frac{x}{\epsilon^2+x^2}r_u,
\qquad
A_\epsilon^V(x)=-\frac{x}{\epsilon^2+x^2}a.
\]

The remainder maps their respective partner coordinates isometrically to \(z_u,z\). Hence

\[
\boxed{
\chi_U(\epsilon)=\chi_V(\epsilon)
=\epsilon\int_0^1\frac{x^2}{(\epsilon^2+x^2)^2}\,dx
=\tfrac12\arctan(1/\epsilon)
-\frac{\epsilon}{2(1+\epsilon^2)}
\longrightarrow\pi/4.}
\tag{22}
\]

The normalized correctors converge weakly to zero but their images under the noncompact fibre vertex do not converge in norm. Every finite-rank contact sees only a vanishing normalized component. The missing estimate is therefore precisely a selected noncompact action on low-frequency correctors, rather than an atom of the original input or output sources.

This fixed bounded-operator comparison rules out a theorem based only on bounded atomless source responses, source annihilation, the balanced symmetries, and exact moving-density continuity. It does not satisfy the Ising Pauli-word algebra and makes no claim about the actual chain's transport. The one-sided condition (1), or another estimate using that additional algebra, remains a genuine source-specific way to exclude this mechanism.

The subsequent [atomless-bath comparison](atomless-bath-comparison.md) replaces every hidden continuum zero mode by a fixed frequency $\pm x^p$, $p>2$, while retaining the nonzero memory correction. After density embedding its zero-frequency kernel is exactly the prescribed energy direction. Thus exclusion of all additional invariants still does not supply the missing propagation estimate.

For the actual couplings, [endpoint observability](endpoint-kernel-low-frequency.md) now proves that the ordinary-norm condition (1) is equivalent to vanishing punctured source response. Under bounded response it therefore does not extend the vanishing-product route to a positive-Abel regime. The [output-return criterion](output-return-stability.md) retains a second corrector and controls low-frequency return instead of the whole endpoint norm; that distinct sufficient route remains open for the chain.
