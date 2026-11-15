# Exact coercivity of the weight-four interface

Date: 2026-11-15. Status: exact interface spectrum, an explicit kernel projection, a reduction of the bounded-weight current-corrector problem, and source-specific dissipation bounds for the unrestricted problem. No numerical calculation or transport assumption is used for the algebraic results.

## Result

Let \(P_m\) project onto anchored Pauli words with exactly \(m\) nonidentity letters, and let

\[
J=J_{45}=P_5\delta P_4,
\qquad \delta=iL_0.
\]

The interface spectrum is independent of the distances between occupied sites:

\[
\boxed{
\sigma(J^\dagger J|_{P_4})
=\{0,8,16,24,32,40,48,56,16-8\sqrt3,16+8\sqrt3\}.}
\tag{1}
\]

Every listed value is attained. Consequently

\[
\boxed{\|J\|=2\sqrt{14},
\qquad
\|Ja\|\ge\kappa\,\operatorname{dist}(P_4a,\ker(J|_{P_4})),
\qquad \kappa=2(\sqrt3-1).}
\tag{2}
\]

In particular, arbitrarily large separation cannot generate arbitrarily small nonzero singular values of this interface. Its nullspace is substantial; (2) is coercivity only on its orthogonal complement.

The exact kernel projection on weight four is the rational polynomial

\[
\boxed{
p(X)=\left(1-\frac X2+\frac{X^2}{64}\right)
\prod_{n=1}^{7}\left(1-\frac X{8n}\right),
\qquad X=J^\dagger J.}
\tag{3}
\]

Set \(\Gamma=P_{\le3}+P_4p(X)P_4\). For any trial \(a=P_{\le4}a\) with its full infinite-volume residual \(r=j-\delta a\), the projected trial \(a_0=\Gamma a\) satisfies

\[
\boxed{
Ja_0=0,\qquad \|a_0\|\le\|a\|,
\qquad
\|j-\delta a_0\|
\le\sqrt{1+(B_4/\kappa)^2}\,\|r\|,}
\tag{4}
\]

where \(B_4=\|P_{\le4}\delta P_{\le4}\|\le8(g+h+2)\). This reduces the existence of bounded-weight-four vanishing-residual or critical-cost families to an explicit exact-kernel problem, with fixed constants. It does not assert that such a family exists.

For unrestricted critical correctors, the incoming bath forcing has a different, source-specific restriction. Write \(a=a_{\mathrm L}+a_{\mathrm H}\) at the weight-four cut, and \(f_\eta=Ja_{\eta,\mathrm L}\). If

\[
\eta\|a_\eta\|^2+\eta^{-1}\|j-\delta a_\eta\|^2\le C_J,
\]

then, using the compressed bath generator \(L_{\mathrm H}\),

\[
\boxed{
\eta m^{\mathrm H}_{f_\eta}(\rho)
\le C_J\max\left\{\rho,\frac{\eta^2}\rho\right\},
\qquad
m^{\mathrm H}_f(\rho)=
\left\langle f,\frac\rho{\rho^2+L_{\mathrm H}^2}f\right\rangle.}
\tag{5}
\]

Thus the incoming interface source itself has vanishing weighted Abel cost on \(\rho=\eta^{2/3}\). The unresolved source is obtained after propagating this forcing through the bath and applying \(C\); (5) does not bound that propagated descendant.

## Finite boundary block

An onsite field commutator preserves Pauli weight. Therefore \(J\) consists solely of the \(ZZ\)-bond terms that add one occupied site. At every occupied \(X/Y\) site use the orthonormal basis

\[
e_\sigma=\frac{X+i\sigma Y}{\sqrt2},
\qquad \sigma\in\{+1,-1\},
\qquad i[Z,e_\sigma]=2i\sigma e_\sigma.
\tag{6}
\]

Fix the set \(T\) of these active sites, their charges \(\sigma_x\), and all occupied spectator \(Z\) sites not affected by a birth. The interface preserves this information. At an inactive neighbor \(y\) of \(T\), its birth coefficient is

\[
2i s_y,
\qquad
s_y=\sum_{\substack{x\in T\\|x-y|=1}}\sigma_x
\in\{0,\pm1,\pm2\}.
\tag{7}
\]

If \(s_y=0\), its occupancy is frozen and becomes part of the spectator data. For the remaining boundary slots, signs can be removed by diagonal unitary phases. On each such orthogonal block,

\[
\boxed{
J=2iU_\alpha,
\qquad
U_\alpha=\sum_{y=1}^{b}\alpha_y c_y^+,
\quad \alpha_y\in\{1,2\},}
\tag{8}
\]

where \(c_y^+\) adds a \(Z\) in an empty boundary slot and annihilates an already occupied slot. The map goes from boundary-occupancy level \(z\) to \(z+1\), with \(z\le4-|T|\). This is a finite Boolean raising matrix; no spatial cutoff is taken.

The active set can be anchored at its leftmost active site instead of the leftmost occupied site. This is only a relabeling of translation orbits. It makes the fixed active and spectator data manifestly orthogonal, so the infinite interface is an orthogonal direct sum of the finite blocks (8). Pure \(Z\) words have \(T=\varnothing\) and belong to the kernel.

## Block classification

Up to a permutation, the possible nonzero boundary weights are as follows. Frozen spectators can lower the allowed occupancy level but introduce no new matrix.

| Number of active sites | Boundary weight list | Occupancy constraint |
| ---: | --- | --- |
| 1 | \((1,1)\) | \(z\le3\) and \(z\le b\) |
| 2 | \((1,1),(1,2,1),(1,1,1,1)\) | \(z\le2\) |
| 3 | \(1^m\), \(m=2,4,6\); \((1,1,2),(1,1,1,1,2),(1,1,2,2)\) | \(z\le1\) |
| 4 | Boundary weights from four active sites | \(z=0\) |

The list follows by inspecting gaps between consecutive active sites. Adjacent active sites have no intervening slot. A gap of two shares one slot, giving weight two for equal charges and weight zero for opposite charges. A larger gap gives two separate unit-weight slots. The two outermost slots always have unit weight.

At \(z=0\), the only positive squared singular value of \(U_\alpha\) is \(\sum_y\alpha_y^2\). For four active sites these sums are exactly among \(2,4,6,8,10,12,14\), and all are realized by gap and charge choices.

At \(z=1\),

\[
U_\alpha^\dagger U_\alpha
=\left(\sum_y\alpha_y^2\right)I
-2\operatorname{diag}(\alpha_y^2)+\alpha\alpha^{\mathsf T}.
\tag{9}
\]

For unit weights \(1^m\), its eigenvalues are \(2m-2\) and \(m-2\), the latter with multiplicity \(m-1\). The nonuniform cases have the following squared singular values, before the factor four from (8):

| Boundary weights | Squared singular value at \(z=1\) |
| --- | --- |
| \((1,2,1)\) | \(4,4-2\sqrt3,4+2\sqrt3\) |
| \((1,1,1,1,2)\) | \(2,6,12\), with 6 of multiplicity three |
| \((1,1,2,2)\) | \(2,6,8,14\) |

For the first line, an ordering of one-slot and two-slot states gives the symmetric matrix

\[
U_{(1,2,1)}=
\begin{pmatrix}
2&1&0\\
1&0&1\\
0&1&2
\end{pmatrix},
\]

whose eigenvalues are \(2,1+\sqrt3,1-\sqrt3\). For the next two lines, (9) splits into differences between equal-weight coordinates and a two-dimensional symmetric block, giving the displayed values directly.

At \(z=2\), only the one- and two-active-site lists matter. Two boundary slots give the zero map. Three slots with weights \((1,2,1)\) give one positive squared singular value, 6. Four unit slots give positive squared singular values 6 and 2; indeed \(UU^\dagger=2I+\boldsymbol1\boldsymbol1^{\mathsf T}\) on the four three-slot outputs. Higher allowed levels are zero or empty.

Multiplying these values by four proves (1). The smallest positive value is \(16-8\sqrt3=4(\sqrt3-1)^2\), and the largest is 56. The polynomial (3) equals one at zero and vanishes at all nine distinct positive eigenvalues. This proves both the closed-range estimate and the exact projection formula.

The maximum is attained by four equally charged active sites at \(0,2,4,6\), with no occupied boundary slot: the boundary weights are \((1,2,2,2,1)\), whose squared sum is 14.

The minimum is also attained in the actual corrector symmetry sector. Take equally charged active sites \(T=\{0,1,3\}\) and one occupied slot among \(\{-1,2,4\}\). Use coefficients proportional to \((1,-1-\sqrt3,1)\), the eigenvector for \(1-\sqrt3\). Adding the conjugate all-negative-charge block makes a real, even-\(Y\) vector. Reflection antisymmetrization retains the norm ratio because the reflected active pattern is distinct. Hence restricting to real, even-\(Y\), reflection-odd inputs does not improve the sharp constant in (2).

## Projection of a bounded-weight trial

The [weight decomposition](remainder-weight-obstruction.md) gives

\[
\delta=
\begin{pmatrix}
\delta_{\mathrm L}&-J^\dagger\\
J&\delta_{\mathrm H}
\end{pmatrix},
\qquad
\delta_{\mathrm L}=P_{\le4}\delta P_{\le4}.
\tag{10}
\]

For \(a=P_{\le4}a\), the full residual splits orthogonally as

\[
r_{\mathrm L}=j-\delta_{\mathrm L}a,
\qquad r_{\mathrm H}=-Ja.
\tag{11}
\]

Write \(a=a_0+d\), where \(a_0=\Gamma a\). Equation (2) gives

\[
\|d\|\le\kappa^{-1}\|r_{\mathrm H}\|.
\]

Since \(Ja_0=0\), its new residual is entirely low weight and equals \(r_{\mathrm L}+\delta_{\mathrm L}d\). Therefore

\[
\|j-\delta a_0\|
\le\|r_{\mathrm L}\|+(B_4/\kappa)\|r_{\mathrm H}\|
\le\sqrt{1+(B_4/\kappa)^2}\,\|r\|,
\]

which proves (4). Orthogonal projection reduces the primitive norm. It also preserves reflection, linear \(Y\) parity, and real coefficients: \(J\) commutes with reflection, reverses \(Y\) parity, and has real Pauli coefficients, so its kernel projection has all three symmetries.

The projection is constructive. Within each block it only redistributes \(Z\) occupancy among the fixed active sites' nearest neighbors. Thus it maps a finite word combination to a finite word combination, with at most one extra occupied position on either side of its original support interval. Arbitrarily large separation does not require a limiting projection or an infinite inverse.

Consequently existence of a weight-at-most-four family with residual tending to zero is equivalent to existence inside \(\operatorname{ran}\Gamma\). The same holds for a uniformly bounded critical cost, with a fixed enlargement of its constant. This reduces the bounded-weight ansatz to explicit local boundary cancellation rules.

The interface kernel is not small. For example, with \(R\) far away, \(X_0Z_{-1}Z_1Z_R\) has all neighbors of its only active site occupied and belongs to \(\ker J\). Nor does interface coercivity give a residual floor for the current. The lower-weight trial \(f=XZ-ZX\) has \(Jf=0\), but

\[
\langle j,\delta f\rangle=-4gh\ne0,
\]

so it already improves the current residual after choosing a suitable scalar. Any residual floor would have to use the coupled low-weight equations inside \(\operatorname{ran}\Gamma\), not the interface alone.

## Dissipation for the actual incoming source

The preceding projection argument does not apply to the low part of an unrestricted corrector. Its high part can cancel the interface output. In fact the exact high equation is

\[
f_\eta:=Ja_{\eta,\mathrm L}
=-\delta_{\mathrm H}a_{\eta,\mathrm H}-r_{\eta,\mathrm H}.
\tag{12}
\]

This nevertheless gives a quantitative source constraint. The primitive \(-a_{\eta,\mathrm H}\) is a trial corrector for the bath source \(f_\eta\), with residual \(-r_{\eta,\mathrm H}\). The positive variational bound therefore gives

\[
m^{\mathrm H}_{f_\eta}(\eta)
\le\eta\|a_{\eta,\mathrm H}\|^2
+\eta^{-1}\|r_{\eta,\mathrm H}\|^2\le C_J.
\]

Comparing the Abel kernels at \(\rho\) and \(\eta\) proves (5). More explicitly, their ratio is at most \(\max\{\rho/\eta,\eta/\rho\}\). Thus bounded diagonal bath response transfers to the actual incoming forcing without an additional source assumption.

There is also a direct sharp spectral-window bound. Apply \(\mathbf1_{[-\lambda,\lambda]}(L_{\mathrm H})\) to (12), and regard the two terms as a row operator on the pair \((\sqrt\eta\,a_{\eta,\mathrm H},r_{\eta,\mathrm H}/\sqrt\eta)\). After multiplying the output by \(\sqrt\eta\), the row operator's squared norm is at most \(\lambda^2+\eta^2\). Hence

\[
\boxed{
\eta\|\mathbf1_{[-\lambda,\lambda]}(L_{\mathrm H})f_\eta\|^2
\le C_J(\lambda^2+\eta^2).}
\tag{13}
\]

In particular, if \(P_0^{\mathrm H}\) denotes the invariant bath projection,

\[
P_0^{\mathrm H}f_\eta=-P_0^{\mathrm H}r_{\eta,\mathrm H},
\qquad
\|P_0^{\mathrm H}f_\eta\|^2\le C_J\eta.
\tag{14}
\]

These statements concern the particular forcing \(Ja_{\eta,\mathrm L}\). They do not require a bath spectral gap or a uniform bound on every vector in the range of \(J\).

## Canonical positive identity

For \(b_\eta=(\eta-\delta)^{-1}j\), put

\[
R_{\mathrm H}(\eta)=(\eta-\delta_{\mathrm H})^{-1},
\quad f_\eta^{\mathrm{res}}=Jb_{\eta,\mathrm L},
\quad \Sigma_\eta=J^\dagger R_{\mathrm H}(\eta)J.
\]

The exact low Schur equation and its positive part are

\[
\boxed{
(\eta-\delta_{\mathrm L}+\Sigma_\eta)b_{\eta,\mathrm L}=j,
\qquad
\operatorname{Re}\Sigma_\eta
=J^\dagger\frac\eta{\eta^2+L_{\mathrm H}^2}J.}
\tag{15}
\]

Taking the real part against the selected low vector gives the dissipation identity

\[
\boxed{
m_j(\eta)
=\eta\|b_{\eta,\mathrm L}\|^2
+m^{\mathrm H}_{f_\eta^{\mathrm{res}}}(\eta)
=\eta\|b_{\eta,\mathrm L}\|^2
+\eta\|b_{\eta,\mathrm H}\|^2.}
\tag{16}
\]

Only the component \((I-\Gamma)b_{\eta,\mathrm L}\) enters the second term, since \(J\Gamma=0\). The drive \(j\), of weight two, lies in \(\operatorname{ran}\Gamma\). Thus dissipation of this drive requires the low generator to move amplitude out of the exact interface kernel; the positive part in (15) alone does not coerce the driven subspace.

If \(m_j(\eta)\le C_J\), then \(\eta\|b_{\eta,\mathrm H}\|^2\le C_J\). Since \(f_\eta^{\mathrm{res}}=(\eta-\delta_{\mathrm H})b_{\eta,\mathrm H}\), an exact change of spectral weight gives

\[
\boxed{
\eta m^{\mathrm H}_{f_\eta^{\mathrm{res}}}(\rho)
\le C_J\max\left\{\rho,\frac{\eta^2}\rho\right\}.}
\tag{17}
\]

Indeed, the multiplier for the left side before its outer factor \(\eta\) is \(\rho(\eta^2+x^2)/(\rho^2+x^2)\), bounded by the displayed maximum. The canonical first corrector is the even-\(Y\) component of \(-b_\eta\); \(J\) reverses \(Y\) parity, and the bath Abel kernel preserves it. Hence (17) also bounds the canonical source \(Ja_{\eta,\mathrm L}\).

On the transfer curve, both (5) and (17) give a vanishing \(O(\eta^{2/3})\) weighted incoming-source cost. This is a constraint derived from the coupled equations, not an additional transport hypothesis beyond the assumed first critical bound. It still concerns the forcing before application of \(R_{\mathrm H}(\eta)\) and the endpoint vertex. Those operations can amplify or transfer its spectral weight, and no estimate for the resulting selected descendant is established here.

## Remaining step

The bounded-weight existence question has subsequently been closed by the [finite local dual](weight-four-current-obstruction.md). Its exact all-separation physical-current residual floor is approximately \(0.4529478946995146\), so no weight-at-most-four critical family exists, including inside \(\operatorname{ran}\Gamma\). The projection theorem above remains valid; the obstruction now resolves the exact-kernel problem negatively.

For the unrestricted canonical family, the incoming weight-five forcing still obeys (13)–(17), and the unresolved issue is its propagation through the bath followed by the balanced vertex. The [boundary-forcing consequence of the same dual](weight-four-boundary-forcing.md) identifies a necessary local matrix element of that propagation without asserting a large descendant response.

Neither the sharp static singular gap nor the positive Schur identity supplies that propagation estimate. The first does not remove the exact interface kernel; the second measures dissipation only on the selected boundary forcing and does not survive an arbitrary inserted vertex. No current bound, zero-atom theorem, or diffusion limit is claimed.
