# Source-specific stability of the dressed short channel

Date: 2026-11-15. Status: quantitative sufficient conditions for the physical finite-rank memory update. The conditions concern specified local sources and the selected baseline current response; they are not proved for the Ising chain. No full-bath limiting-absorption estimate is assumed.

## Intermediate-scale criterion

Use \(U,V,C_b,K_*(k)\) and the physical memory normalization from [physical-two-source-resolvent.md](physical-two-source-resolvent.md). Put

\[
s=2\sin(k/2),\qquad \epsilon=|s|,
\qquad \eta=s^2z,\quad z\in[z_0,z_1]\subset(0,\infty).
\]

Define the two zero-momentum source responses

\[
\mu_U(\epsilon)=
\left\|U^\dagger\frac\epsilon{\epsilon^2+L_0^2}U\right\|,
\qquad
\mu_V(\epsilon)=
\left\|V^\dagger\frac\epsilon{\epsilon^2+L_0^2}V\right\|.
\tag{1}
\]

These are full spectral responses: any invariant source component is included. Since \(U,V\perp q\), the conserved energy direction itself does not contribute.

Assume the selected dressed baseline current response obeys

\[
\sup_{z\in[z_0,z_1]}m_*(k,s^2z)\le M
\tag{2}
\]

for sufficiently small nonzero \(k\). Then the entirely zero-momentum source condition

\[
\boxed{\mu_U(\epsilon)\mu_V(\epsilon)\longrightarrow0}
\tag{3}
\]

suffices for the short-channel update to have

\[
\boxed{
\sup_{z\in[z_0,z_1]}E_0(k,s^2z)\longrightarrow0,
\quad
\sup_zB_{\rm eff}(k,s^2z)\longrightarrow0,
\quad
\sup_z|\Delta\mathcal M(k,s^2z)|\longrightarrow0.}
\tag{4}
\]

More quantitatively, if \(\Pi(\epsilon)=\mu_U(\epsilon)\mu_V(\epsilon)\), the proof below gives

\[
E_0+B_{\rm eff}=O(\Pi),
\qquad |\Delta\mathcal M|=O(\Pi+\sqrt\Pi),
\tag{5}
\]

uniformly on the indicated \(z\) interval. The sources are tested at the intermediate scale \(\epsilon=|s|\), while the physical bath is evaluated at the finer scale \(\eta=s^2z\).

## Exact moving-projection lift

Let

\[
E_k=q+tF_{\rm on},\quad q=ZZ+gX+hZ,
\quad F_{\rm on}=gX+hZ,\quad t=\cos(k/2)-1,
\]

\[
e_k=\|E_k\|^2,\qquad
C_{\rm rem}=C-C_b,
\qquad L_*(k)=L_0+sC_{\rm rem}+t\mathsf F_\Sigma.
\]

The exact continuity identity is \(L_*(k)E_k=-sj\). Extending the compressed bath by zero on \(E_k\) gives the self-adjoint operator on the common full Hilbert space

\[
\boxed{
\overline K_*(k)=Q_kL_*(k)Q_k
=L_0+sC_{\rm rem}+t\mathsf F_\Sigma
+\frac{s}{e_k}\bigl(|E_k\rangle\langle j|+|j\rangle\langle E_k|\bigr).}
\tag{6}
\]

All \(U,V,j\) resolvent forms are unchanged by this extension because the three source spaces are orthogonal to \(E_k\). The extension therefore handles the moving projection without replacing it by \(Q_0\).

Write \(\Delta_k=\overline K_*(k)-L_0\). The local component \(C_b\) reduces \(C\), so \(\|C_{\rm rem}\|\le2g\). Since \(E_k\perp j\), the rank-two operator in (6), without its factor \(s\), has norm \(\|j\|/\sqrt{e_k}\le\sqrt2g\). For \(\epsilon\le1\), \(|t|\le s^2/4\). Thus a convenient explicit bound is

\[
\boxed{\|\Delta_k\|\le D\epsilon,
\qquad D=g(3+\sqrt2).}
\tag{7}
\]

The actual annihilation is stronger on the short source columns:

\[
\boxed{\Delta_kU=t\mathsf F_\Sigma U,
\qquad \Delta_kV=t\mathsf F_\Sigma V.}
\tag{8}
\]

Both the remaining linear vertex and the rank-two moving-projection term annihilate these columns. The proof of (3) uses the robust bound (7); the additional consequence of (8) is retained below.

## Canonical source trial

For \(W=U\) or \(V\), let

\[
A_W=-\delta_0(\epsilon^2+L_0^2)^{-1}W,
\qquad R_W=\epsilon^2(\epsilon^2+L_0^2)^{-1}W,
\qquad \delta_0=iL_0.
\]

These two-column maps satisfy the exact identities

\[
W=\delta_0A_W+R_W,
\qquad
\epsilon A_W^\dagger A_W+
\epsilon^{-1}R_W^\dagger R_W
=W^\dagger\frac\epsilon{\epsilon^2+L_0^2}W.
\tag{9}
\]

In particular \(\|A_W\|\le\sqrt{\mu_W/\epsilon}\) and \(\|R_W\|\le\sqrt{\epsilon\mu_W}\). Use \(A_W\) as a trial in the lifted bath, with residual \(R_W-i\Delta_kA_W\). A component along \(E_k\) is allowed in this upper-bound trial; it contributes only a nonnegative primitive cost. The positive variational principle gives

\[
\boxed{
\eta\|P\|\le C_R\epsilon\mu_U(\epsilon),
\qquad
\eta\|Q\|\le C_R\epsilon\mu_V(\epsilon),
\qquad C_R=z_1^2+2(1+D^2).}
\tag{10}
\]

Here \(P,Q\) are the dressed diagonal matrices from the physical two-source formula. For example the unmultiplied trial cost is bounded by

\[
\left[z\epsilon+\frac{2(1+D^2)}{z\epsilon}\right]\mu_W(\epsilon),
\]

which proves (10). This estimate does not expand a resolvent in \(\|\Delta_k\|/\eta\), a ratio that diverges on the path of interest.

## Current and cross form

Let \(R_*=(\eta-i\overline K_*)^{-1}\), and use the real chiral coordinates

\[
a=U^\dagger R_*j,\qquad
V^\dagger R_*j=i\beta,\qquad U^\dagger R_*V=iT.
\]

Define the selected defect

\[
D_U=R_U-i\Delta_kA_U-\eta A_U,
\qquad c_D=1+D+z_1.
\]

Equation (9) and the resolvent equation give

\[
\boxed{
a=A_U^\dagger j+D_U^\dagger R_*j,
\qquad
iT=A_U^\dagger V+D_U^\dagger R_*V.}
\tag{11}
\]

The zero-momentum source trial \(A_U\) is reflection odd, while \(V\) is reflection even. Thus \(A_U^\dagger V=0\) exactly. Also

\[
\|D_U\|\le c_D\sqrt{\epsilon\mu_U(\epsilon)},
\quad
\|R_*j\|^2=m_*/\eta,
\quad \|R_*V\|^2=\|Q\|/\eta.
\]

Under (2),

\[
\boxed{
\eta\|a\|^2\le C_a\epsilon\mu_U(\epsilon),
\qquad
C_a=\bigl(\sqrt{z_1}\|j\|+c_D\sqrt M\bigr)^2.}
\tag{12}
\]

With \(\lambda=sg\), (10)–(11) also give the selected cross estimate

\[
\boxed{
\lambda^2\|T\|^2
\le C_T\Pi(\epsilon),
\qquad C_T=\frac{g^2c_D^2C_R}{z_0^2}.}
\tag{13}
\]

This step uses both source trials at the intermediate scale, rather than separate continuity statements for dressed matrix entries.

## Schur stability

Recall \(A=I+\lambda T\), \(B=\beta^{\mathsf T}Q^{-1}\beta\le m_*\), and the positive quantities \(E_0,B_{\rm eff}\) from the physical two-source note. If \(C_T\Pi\le1/4\), then \(\|A^{-1}\|\le2\). Its selected Schur bounds imply

\[
E_0\le4\lambda^2\|Q\|\|a\|^2,
\qquad
B_{\rm eff}\le4\lambda^2\|P\|\|\beta\|^2
\le4\lambda^2M\|P\|\|Q\|.
\]

Consequently

\[
\boxed{
E_0\le C_E\Pi,\qquad
B_{\rm eff}\le C_B\Pi,
\quad C_E=\frac{4g^2C_RC_a}{z_0^2},
\quad C_B=\frac{4g^2MC_R^2}{z_0^2}.}
\tag{14}
\]

The exact current-update bound then gives

\[
\boxed{
|\Delta\mathcal M|
\le(C_E+C_B)\Pi+2\sqrt{MC_E\Pi}.}
\tag{15}
\]

The susceptibility factor causes no loss because \(e_k\ge1\). This proves (3)–(5). It is a finite-source condition on the actual moving bath and the selected current response, not a norm estimate for the bath resolvent.

## Atom and window consequence

A useful rate-free corollary separates the input and output requirements. Suppose there is a bounded two-column map \(W_U\) with range in \(D(L_0)\) such that

\[
U=L_0W_U,
\]

and suppose the actual output pair has no zero-frequency atom:

\[
V^\dagger P_0(L_0)V=0.
\]

Then \(\mu_U(\epsilon)\le\epsilon\|W_U\|^2\), while finite-dimensional spectral calculus gives \(\epsilon\mu_V(\epsilon)\to0\). Therefore (3) holds. The inverse need only have finite Hilbert norm; it need not be finite local. The existing finite-local inverse obstruction does not exclude this hypothesis.

More quantitatively, suppose both source pairs have zero atom and punctured window bounds

\[
\|\mathbf1_{\{0<|L_0|\le r\}}U\|^2\le C_Ur^\gamma,
\qquad
\|\mathbf1_{\{0<|L_0|\le r\}}V\|^2\le C_Vr^\zeta.
\tag{16}
\]

For an exponent \(\alpha\), the corresponding Abel bound is \(O(\epsilon^{\alpha-1})\) for \(0<\alpha<2\), \(O(\epsilon\log(1/\epsilon))\) at two, and \(O(\epsilon)\) above two. Thus

\[
\boxed{\min\{\gamma,2\}+\min\{\zeta,2\}>2}
\tag{17}
\]

is sufficient for (3). In particular \(\gamma+\zeta>2\) suffices when both exponents are below two. At equality a separate little-\(o\) condition is needed; the power bounds alone do not prove convergence.

The atom exclusions cannot simply be omitted from this criterion. Each nonzero finite source has an Abel response at least a positive constant times \(\epsilon\) for small \(\epsilon\), for example by its finite second spectral moment. An atom in the other source then contributes a positive constant to the product. The product condition itself consequently excludes atoms in both source pairs. It does not claim that atoms necessarily affect the selected physical update in every situation.

## A weaker selected-output alternative

The product condition is sufficient, not necessary. A different source-specific route can allow nonvanishing zero-momentum Abel responses in both pairs. Assume only that \(U\) has no zero atom and that the dressed output matrix is bounded along the physical paths:

\[
\sup_z\|Q(k,s^2z)\|\le M_V.
\tag{18}
\]

Then \(\epsilon\mu_U(\epsilon)\to0\). Equations (10)–(12), before inserting the output bound in (10), give

\[
\eta\|P\|\to0,\qquad \eta\|a\|^2\to0,
\qquad
\lambda^2\|T\|^2
\le\frac{g^2c_D^2}{z_0}\,
\epsilon\mu_U(\epsilon)\|Q\|\to0.
\]

The same selected Schur bounds prove \(E_0,B_{\rm eff}\to0\). Hence (2), (18), and input no-atom information suffice for the physical memory update to vanish.

For the actual Ising vertex, (18) can be obtained from a narrower new source estimate. Let \(a_\eta^V\) be the zero-momentum canonical corrector of \(V\), with residual \(r_\eta^V\). It has even \(Y\) parity, even reflection, and is orthogonal to \(q\). Set

\[
\alpha_\eta=\frac{\langle E_k,a_\eta^V\rangle}{e_k}
=\frac{t\langle F_{\rm on},a_\eta^V\rangle}{e_k},
\qquad \widetilde a_\eta=Q_ka_\eta^V.
\]

The exact baseline continuity equation gives

\[
iK_*\widetilde a_\eta
=\delta_0a_\eta^V+it\mathsf F_\Sigma a_\eta^V
+is(C_{\rm rem}a_\eta^V+j\alpha_\eta).
\]

The first two terms are reflection even, while the last term is reflection odd. Thus the variational bound keeps the leading perturbation orthogonal to the first residual:

\[
\boxed{
\begin{aligned}
Q(k,\eta)\;
\le{}&\eta\widetilde a_\eta^\dagger\widetilde a_\eta
+\eta^{-1}(r_\eta^V-it\mathsf F_\Sigma a_\eta^V)^\dagger
(r_\eta^V-it\mathsf F_\Sigma a_\eta^V)\\
&+\frac{s^2}{\eta}
(C_{\rm rem}a_\eta^V+j\alpha_\eta)^\dagger
(C_{\rm rem}a_\eta^V+j\alpha_\eta).
\end{aligned}}
\tag{19}
\]

This is a two-dimensional positive-form inequality. The product \(j\alpha_\eta\) is the rank-one two-column map with that row of coefficients.

For \(\eta=s^2z\), it implies

\[
\boxed{
\|Q(k,\eta)\|
\le C_z\mu_V(\eta)+\frac2z\|C_{\rm rem}a_\eta^V\|^2,}
\tag{20}
\]

with \(C_z\) uniformly finite on compact positive \(z\) intervals. For example one may use

\[
C_z=1+(1+g/z)^2+\frac{g^2(g^2+h^2)}{4z^2}
\]

for \(|s|\le1\). The moving-density term is included in this constant. Since \(a_\eta^V\) is even in both symmetries, it is orthogonal to \(U,V\), and \(C_{\rm rem}a_\eta^V=Ca_\eta^V\).

Therefore bounded \(\mu_V(\eta)\) and bounded ordinary norm of this particular two-column descendant imply (18). This replaces a dressed output hypothesis by a zero-momentum source response and a selected output-corrector estimate. It is not a bound on \(C\) over the bath, and the descendant norm bound remains unproved.

## What annihilation proves without a new hypothesis

Equation (8) gives an unconditional estimate on the first derivative source:

\[
Q_kL_0V=K_*V-tQ_k\mathsf F_\Sigma V.
\]

Here \(\|\mathsf F_\Sigma V\|=2g\), by direct endpoint action. The positive Abel-norm triangle inequality yields

\[
\boxed{
\left\|\bigl(Q_kL_0V\bigr)^\dagger
\frac\eta{\eta^2+K_*^2}\bigl(Q_kL_0V\bigr)\right\|
\le\left(\sqrt\eta+\frac{2g|t|}{\sqrt\eta}\right)^2
=O(s^2).}
\tag{21}
\]

No atom assumption on \(V\) is needed for (21). It controls a derivative source, not \(V\) itself. Dividing back by frequency would lose the estimate near zero.

The next actual operator is also explicit. Let \(D_{\rm rem}=[\delta_0,C_{\rm rem}]\), a bounded endpoint commutator plus the finite-rank commutator of \(C_b\). Since \(C_{\rm rem}V=0\),

\[
C_{\rm rem}\delta_0V=-D_{\rm rem}V,
\qquad
C_{\rm rem}(\epsilon-\delta_0)^{-1}V
=-(\epsilon-\delta_0)^{-1}D_{\rm rem}
(\epsilon-\delta_0)^{-1}V.
\tag{22}
\]

The first vector on the right of the first identity is finite local. The second identity still contains both resolvents; a bound on a finite Krylov derivative alone does not remove them. The [endpoint-force analysis](endpoint-force-propagation.md) identifies the corresponding all-high-weight forcing and the required compressed-bath return. Neither (21) nor the annihilation at time zero establishes the descendant norm in (20).

## Scope

The intermediate-scale criterion (3) is a new sufficient statement about the full physical short-channel update, with its cosine term and moving projection intact. Its rate-free no-atom corollary explains why a regular input inverse and an atomless output differ from the existing comparison family with an output atom. The alternative (19)–(20) identifies a weaker selected-source route when the product criterion is unavailable.

None of the required atom exclusions, source exponents, selected descendant bounds, or bounded dressed current response is proved here for the specified chain. The result does not establish the baseline memory limit or diffusion; it supplies precise finite-source conditions under which restoring \(C_b\) cannot change that limit.

The [output matrix certificate](output-atom-certificate.md) supplies a small rigorous upper bound on the actual output atom, while [the finite-ring window theorem](output-window-criterion.md) characterizes its vanishing with a controlled order of limits. A positive finite upper bound does not verify the no-atom hypothesis. The [copy-frame construction](output-atom-observability.md) also records how a future hierarchy with controlled primitive cost would yield quantitative source response bounds. Existing [coupled-string](coupled-string-closure.md) and [uniform permutation-boundary](permutation-bulk-source.md) ansätze do not provide the needed Hilbert inverse.

The subsequent [anisotropic theorem](anisotropic-source-stability.md) retains source directions and contact angles before taking norms. For bounded source responses, the [selected compactness theorem](bounded-source-stability.md) instead requires a vanishing scaled descendant norm for only one source pair and proves relative memory stability. Its fixed-operator comparison shows that bounded atomless source responses alone remain insufficient, even with exact source annihilation. The first [endpoint-only postprocess](output-descendant-cost.md) bounds this new canonical cost at one regularizer, without deciding its asymptotic behavior.

The actual-chain [endpoint estimate](endpoint-kernel-low-frequency.md) subsequently shows that this ordinary-norm condition forces vanishing punctured source response and cannot cover a positive finite Abel limit. The [output-return theorem](output-return-stability.md) gives a distinct second-corrector route that permits nonvanishing ordinary endpoint norm. Its needed joint bound remains unproved.
