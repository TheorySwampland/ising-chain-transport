# Endpoint force in the selected bath propagation

Date: 2026-11-15. Status: exact actual-chain commutator, a selected-force bound, and an explicit obstruction to closing that commutator at the weight-five interface. No numerical calculation or uniform bath assumption is used.

## Result

Let \(\delta=iL_0\), let \(C=(\mathsf T_L-\mathsf T_R)/2\) be the balanced vertex, and split the Hilbert space at Pauli weight four. Write \(J=J_{45}\), \(R_{\mathrm H}(\eta)=(\eta-\delta_{\mathrm H})^{-1}\), and

\[
D=[\delta,C],\qquad
D_{\mathrm H}=P_{>4}DP_{>4},\qquad
D_{54}=P_5DP_4.
\]

The exact propagation identity is

\[
\boxed{
C_{\mathrm H}R_{\mathrm H}(\eta)J
=R_{\mathrm H}(\eta)JC_{\mathrm L}
-R_{\mathrm H}(\eta)D_{54}
-R_{\mathrm H}(\eta)D_{\mathrm H}R_{\mathrm H}(\eta)J.}
\tag{1}
\]

The interface defect \(D_{54}\) involves only endpoint bonds and obeys \(\|D_{54}\|\le4\sqrt2g\). The remaining force \(D_{\mathrm H}\) is bounded and has an explicit endpoint formula, but acts at arbitrarily high Pauli weight. It does not reduce to another fixed weight-five source.

For a selected first corrector \(a_\eta\) with residual \(r_\eta=j-\delta a_\eta\), define the combined force

\[
f_\eta=Ja_{\eta,\mathrm L},
\qquad
g_\eta=C_{\mathrm H}f_\eta-D_{\mathrm H}a_{\eta,\mathrm H}.
\tag{2}
\]

If the first critical cost is bounded by \(C_J\), this particular combination automatically satisfies

\[
\boxed{
m^{\mathrm H}_{g_\eta}(\eta)\le4g^2C_J,
\qquad
\eta m^{\mathrm H}_{g_\eta}(\rho)
\le4g^2C_J\max\left\{\rho,\frac{\eta^2}\rho\right\}.}
\tag{3}
\]

The corresponding physical-source statement requires the low-weight return

\[
\boxed{
\widetilde g_\eta=g_\eta+J^\dagger P_5C_{\mathrm H}a_{\eta,\mathrm H},
\qquad
\eta m_{\widetilde g_\eta}(\rho)
\le4g^2C_J\max\left\{\rho,\frac{\eta^2}\rho\right\}.}
\tag{4}
\]

These are estimates for the force before inverse propagation. They preserve its cancellation exactly; they do not estimate \(m_{C_{\mathrm H}a_{\eta,\mathrm H}}\). The latter remains the selected propagation problem.

## Explicit endpoint commutator

Let \(P_X,P_Y,P_Z\) select the first letter, let \(S_{XZ}\) exchange the first letters \(X,Z\) and annihilate first letter \(Y\), and let \(\mathscr R\) denote reflection. Put

\[
D_L=[\delta,\mathsf T_L].
\]

Direct endpoint algebra gives

\[
\boxed{
D_L=F_L+E_L+E_L^\dagger,
\qquad
F_L=8g^2(P_Z-P_Y)-4ghS_{XZ},
\qquad
D=\tfrac12(D_L-\mathscr RD_L\mathscr R).}
\tag{5}
\]

Here \(E_L\) raises Pauli weight by one. Its three exterior rules and two additional interior-insertion rules are

| Input | Output contribution from \(E_L\) |
| --- | --- |
| \(Xw\) | \(-4g\,YYw\) |
| \(Yw\) | \(4g\,YXw\) |
| \(Zw\) | \(-4g\,ZXw\) |
| \(XIw\) | additional \(-4g\,ZZw\) |
| \(ZIw\) | additional \(-4g\,XZw\) |

The fourth and fifth lines apply when the second site is identity, including the identity tail beyond a one-site word. The inserted \(Z\) occupies that second site. The adjoint in (5) includes every reverse endpoint-removal term; it is not optional.

One derivation uses the first-letter decomposition. The right-half-chain derivation commutes with \(\mathsf T_L\). The first onsite field and the incident interior bond act through the first-letter rotations with coefficients \(g\) and \(h+\{Z_1,\cdot\}/2\). Their commutator with \(\mathsf T_L\) gives the onsite term in (5) and the two insertion/removal terms. The left extension/contraction gives the remaining three rules and their adjoints. All terms farther from the first endpoint commute with \(\mathsf T_L\). Reflection supplies the right endpoint, including coincident-endpoint cases.

The exterior ranges begin with \(YY,YX,ZX\); the insertion ranges begin with \(ZZ,XZ\). They are mutually orthogonal, and each branch is an isometry on its stated input subspace times \(4g\). Thus

\[
E_L^\dagger E_L
=16g^2\bigl(I+P_{\{X,Z\}\text{ first},\ I\text{ second}}\bigr),
\qquad \|E_L\|=4\sqrt2g.
\]

The three-dimensional onsite matrix has norm \(4g(g+\sqrt{g^2+h^2})\). Hence

\[
\boxed{
\|D\|\le4g\bigl(g+\sqrt{g^2+h^2}\bigr)+8\sqrt2g.}
\tag{6}
\]

The finite-word commutator therefore extends boundedly. The graph estimate \(\|\delta Cx\|\le\|C\|\|\delta x\|+\|D\|\|x\|\), followed by the core property, proves that \(C\) preserves \(D(\delta)\). The same argument applies in the compressed bath.

## Weight boundary and resolvent sign

The balanced vertex preserves Pauli weight. Consequently

\[
[\delta_{\mathrm H},C_{\mathrm H}]=D_{\mathrm H},
\qquad
\boxed{C_{\mathrm H}J=JC_{\mathrm L}-D_{54}.}
\tag{7}
\]

There is no additional hidden interface term in the first equality. The second equality is precisely the off-diagonal block of the full commutator. Since only the raising part of (5) contributes,

\[
D_{54}=\tfrac12P_5(E_L-\mathscr RE_L\mathscr R)P_4,
\qquad \|D_{54}\|\le4\sqrt2g.
\tag{8}
\]

Interior raising bonds commute with \(C\) and cancel from (8), so this defect is genuinely restricted to endpoint action.

The bounded resolvent commutator is

\[
C_{\mathrm H}R_{\mathrm H}
=R_{\mathrm H}C_{\mathrm H}-R_{\mathrm H}D_{\mathrm H}R_{\mathrm H}.
\tag{9}
\]

Combining (7) and (9) proves (1), including both minus signs. For the actual canonical input \(b_\eta=(\eta-\delta)^{-1}j\), it becomes

\[
C_{\mathrm H}b_{\eta,\mathrm H}
=R_{\mathrm H}(\eta)\left[
JC_{\mathrm L}b_{\eta,\mathrm L}
-D_{54}b_{\eta,\mathrm L}
-D_{\mathrm H}b_{\eta,\mathrm H}\right].
\tag{10}
\]

This identifies the explicit next force rather than replacing it by a regular-bath hypothesis.

## Selected-force cancellation

The high first-corrector equation is

\[
\delta_{\mathrm H}a_{\eta,\mathrm H}
=-f_\eta-r_{\eta,\mathrm H}.
\]

Commuting the vertex through this equation gives the exact identity

\[
\boxed{
g_\eta
=-\delta_{\mathrm H}(C_{\mathrm H}a_{\eta,\mathrm H})
-C_{\mathrm H}r_{\eta,\mathrm H}.}
\tag{11}
\]

Thus \(-C_{\mathrm H}a_{\eta,\mathrm H}\) is a trial corrector for \(g_\eta\), with residual \(-C_{\mathrm H}r_{\eta,\mathrm H}\). Since \(\|C\|=2g\), its bath critical cost is at most

\[
4g^2\left(
\eta\|a_{\eta,\mathrm H}\|^2
+\eta^{-1}\|r_{\eta,\mathrm H}\|^2\right)
\le4g^2C_J.
\]

The positive variational principle proves the diagonal bound in (3); comparison of Abel kernels gives the bound at every \(\rho>0\). In particular it is \(O(\eta^{2/3})\) on the transfer curve. The estimate concerns the combined source in (2), so bounding its two terms separately would discard a cancellation already supplied by the first equation.

For canonical resolvents there is an exact dissipation version. Put \(f_\eta^{\mathrm{res}}=Jb_{\eta,\mathrm L}\), \(z_\eta=C_{\mathrm H}b_{\eta,\mathrm H}\), and

\[
g_\eta^{\mathrm{res}}
=C_{\mathrm H}f_\eta^{\mathrm{res}}-D_{\mathrm H}b_{\eta,\mathrm H}
=(\eta-\delta_{\mathrm H})z_\eta.
\]

Then

\[
\boxed{
m^{\mathrm H}_{g_\eta^{\mathrm{res}}}(\eta)
=\eta\|z_\eta\|^2
\le4g^2\eta\|b_{\eta,\mathrm H}\|^2
\le4g^2m_j(\eta).}
\tag{12}
\]

Again the inverse propagation of this controlled force is \(z_\eta\) itself. A bound on its norm, already used in (12), does not control its low-frequency Abel response.

## Physical return term

A compressed bath derivative is not automatically a full physical derivative. For a high-weight vector \(v\in D(\delta_{\mathrm H})\), regarded as a vector in the full space,

\[
\boxed{\delta_{\mathrm H}v=\delta v+J^\dagger P_5v.}
\tag{13}
\]

The second term has weight four and records the return from the first bath shell. Substituting it into (11) gives

\[
g_\eta+J^\dagger P_5C_{\mathrm H}a_{\eta,\mathrm H}
=-\delta(C_{\mathrm H}a_{\eta,\mathrm H})-C_{\mathrm H}r_{\eta,\mathrm H}.
\tag{14}
\]

The same trial-corrector argument, now in the full Hilbert space, proves (4). Dropping the return term would incorrectly identify a compressed-bath estimate with a physical one. Nor does static orthogonality between its weight-four part and the other source terms imply orthogonality in the full Abel metric.

## Why the force does not close at a fixed weight

The new interface defect is small in its geometric support, but \(D_{\mathrm H}\) is not. Its weight-preserving part is \((F_L-\mathscr RF_L\mathscr R)/2\). For every \(n\ge5\), take

\[
w_n=ZX^{n-3}YY,
\qquad \psi_n=(w_n-\mathscr Rw_n)/\sqrt2.
\]

The normalized vector \(\psi_n\) has the actual first-corrector symmetries: even \(Y\) parity and odd reflection. The raising and lowering parts of \(D\) do not contribute within weight \(n\), and

\[
P_nDP_n w_n=8g^2w_n-2ghX^{n-2}YY.
\]

The relevant words and their reflections are distinct. Therefore

\[
\boxed{
\|P_nDP_n\psi_n\|^2=64g^4+4g^2h^2,
\qquad n\ge5.}
\tag{15}
\]

Thus the new force acts nontrivially at every high weight, even after imposing the actual input symmetries. It cannot be replaced in (1) by a map confined to weight five, or by a fixed finite collection of weight-boundary sources. Equation (15) is an algebraic nonclosure of this commutator step; it does not assert that the selected current family occupies these test vectors or that its response diverges.

## Remaining propagation problem

The commutator route produces two exact improvements: an endpoint-only interface defect with an explicit norm, and a combined selected force whose critical cost is already controlled. It also exposes the two terms that prevent a completed estimate: the propagated all-high-weight force \(D_{\mathrm H}R_{\mathrm H}Jb_{\mathrm L}\), and the physical return \(J^\dagger P_5C_{\mathrm H}a_{\mathrm H}\).

A further estimate must use the actual selected family to control inverse propagation of the combined force, or find another cancellation involving these explicit terms. Boundedness of \([\delta,C]\), regularity of the incoming source, and the bounds (3)–(4) do not provide that estimate. No uniform joint-cost bound or diffusion conclusion follows here.
