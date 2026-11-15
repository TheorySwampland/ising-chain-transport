# Removing the gauge part of the descendant condition

Date: 2026-11-15. Status: exact Ising identities, a domain-controlled positive Ward bound, and a sharper conditional descendant criterion. The remaining low-frequency estimate is unproved. No numerical calculation or generic comparison model is used.

## Result

The full first-letter descendant in [boundary-descendant.md](boundary-descendant.md) contains a removable gauge component. Its reflection-preserving part obeys a positive Ward identity that can demand unexpectedly slow growth of the canonical corrector's mean Pauli span. That demand is unnecessary for the physical energy correlation.

An exact balanced endpoint gauge leaves only the reflection-changing vertex

\[
\mathsf T_-=(\mathsf T_L-\mathsf T_R)/2
\]

and gives the specified symmetric energy density a fixed physical-current source. Consequently the sufficient second-source estimate can be imposed only on \(\mathsf T_-a_\eta^j\), where \(a_\eta^j\) is a first corrector for \(j=g(YZ-ZY)\). The second vertex and the momentum-dependent density are retained exactly. This refines the earlier centered representation; the new point is removal of an unnecessary canonical Ward burden, not the existence of a center gauge by itself.

## Modified span

Let \(N\) be Pauli-word span and let \(\Gamma_L,\Gamma_R\) project onto words whose first or last letter, respectively, is \(X\) or \(Y\). Let \(\mathsf T_L\) be the first-letter flip from the boundary note, and put \(\mathsf T_R=\mathscr R\mathsf T_L\mathscr R\), where \(\mathscr R\) is reflection. Define

\[
\mathsf T_+=(\mathsf T_L+\mathsf T_R)/2,
\qquad
D=\frac{N+\Gamma_L+\Gamma_R-3}{2}.
\]

The combination \(N+\Gamma_L+\Gamma_R\) is unchanged by an Ising boundary extension: span increases by one while the affected endpoint changes from \(X/Y\) to \(Z\). Contraction reverses these changes. Interior Ising terms and longitudinal-field terms also preserve this combination. Only the transverse field can change it, by flipping an endpoint between \(Y\) and \(Z\). This proves

\[
\boxed{\mathsf T_+=-[D,\delta_0],\qquad
DX=D(YZ)=D(ZY)=0,}
\tag{1}
\]

including one-site words, where both endpoint projections count the same site. The commutator is bounded, with \(\|\mathsf T_+\|\le2g\).

On the reflection-odd subspace, \(D\ge0\). There are no one-site odd vectors; at span two every nonzero odd word pair has \(N+\Gamma_L+\Gamma_R\ge3\), and at higher span this is automatic. In particular the physical symmetric current

\[
j=g(YZ-ZY),\qquad \|j\|^2=2g^2
\]

is reflection odd and lies in \(\ker D\).

## Resolvent domain

The following domain justification is needed because \(D\) is unbounded. The exact outward coupling between consecutive Pauli-span shells has norm \(\beta=2\sqrt2\), as proved in [support-resolvent-bound.md](support-resolvent-bound.md). On a finite span cutoff, exponential weighting by \(e^{\alpha(N-2)_+}\) therefore changes the generator by a bounded operator of norm at most \(2\beta\sinh\alpha\). For a source of span at most two,

\[
\left\|e^{\alpha(N-2)_+}(\eta\mp\delta_{0,R})^{-1}j\right\|
\le\frac{\|j\|}{\eta-2\beta\sinh\alpha}
\quad(2\beta\sinh\alpha<\eta).
\tag{2}
\]

The finite-section resolvents converge strongly to the full resolvents. Indeed, for each local vector \(f=(\eta\mp\delta_0)\psi\), sufficiently large finite sections reproduce \(\psi\) exactly; such sources are dense, and all resolvents have norm at most \(1/\eta\). Fatou's lemma applied to the shell norm sum extends (2) to infinite volume.

Choosing \(\alpha=\operatorname{arsinh}(\eta/(4\beta))\) proves finite exponential span moments for each fixed \(\eta>0\). The within-shell generator norm grows at most linearly with span, by the finite number of local commutator terms incident on each word. Hence the resolvent vectors, their canonical correctors, and their products with \(D\) belong to the generator domains required below. In particular the Ward manipulations do not assume an unproved uniform-in-\(\eta\) span estimate.

## Positive Ward identity

For the canonical corrector of the physical current, write

\[
F_\eta=(\eta^2+L_0^2)^{-1},\qquad
x_\eta=\eta F_\eta j,\qquad
a_\eta=-\delta_0F_\eta j,
\]

\[
R_\eta j=x_\eta-a_\eta,
\quad R_\eta=(\eta-\delta_0)^{-1},
\qquad
m_j(\eta)=\eta(\|x_\eta\|^2+\|a_\eta\|^2).
\]

The vector \(x_\eta\) has odd linear \(Y\) parity, while \(a_\eta\) has even parity; both are reflection odd. Since \(D\) preserves these parities, define the nonnegative modified-span moment

\[
W_D(\eta)=\langle x_\eta,Dx_\eta\rangle
+\langle a_\eta,Da_\eta\rangle
=\langle R_\eta j,D R_\eta j\rangle.
\]

Using \(Dj=0\), the resolvent equation, and (1),

\[
\langle R_\eta j,\mathsf T_+R_\eta j\rangle
=-2\eta W_D(\eta).
\]

The diagonal parity terms vanish, leaving the exact positive identity

\[
\boxed{\operatorname{Re}\langle x_\eta,\mathsf T_+a_\eta\rangle
=\eta W_D(\eta)\ge0.}
\tag{3}
\]

For this real-coefficient source the matrix element is itself real. Now \(\delta_0x_\eta=-\eta a_\eta\), so

\[
\left\langle x_\eta,
\left(\eta+L_0^2/\eta\right)x_\eta\right\rangle=m_j(\eta).
\]

Cauchy–Schwarz in this positive quadratic form gives a genuine lower bound on a descendant response:

\[
\boxed{
m_{\mathsf T_+a_\eta}(\eta)
\ge\frac{\eta^2W_D(\eta)^2}{m_j(\eta)}.}
\tag{4}
\]

Here \(m_j(\eta)>0\) for every positive \(\eta\).

## What the full first-letter condition would impose

For any reflection-odd corrector \(a\), the two pieces \(\mathsf T_+a\) and \(\mathsf T_-a\) have opposite reflection parity. Since the positive Abel kernel commutes with reflection,

\[
m_{\mathsf T_La}(\rho)
=m_{\mathsf T_+a}(\rho)+m_{\mathsf T_-a}(\rho).
\tag{5}
\]

Therefore a bound \(\eta m_{\mathsf T_La_\eta}(\eta)\le C_T\) would force

\[
W_D(\eta)\le\sqrt{C_Tm_j(\eta)}\,\eta^{-3/2}.
\tag{6}
\]

Since \(N\le2D+3\), the mean span of the normalized resolvent vector would obey

\[
\boxed{
\frac{\langle R_\eta j,N R_\eta j\rangle}{\|R_\eta j\|^2}
\le3+\frac{2\sqrt{C_T}}{\sqrt{\eta m_j(\eta)}}.}
\tag{7}
\]

If \(m_j(\eta)\) has a positive lower bound near zero, this permits only \(O(\eta^{-1/2})\) mean span. Ballistic operator spreading would instead suggest an \(O(\eta^{-1})\) scale, but that behavior is a heuristic here, not a proved property of this resolvent. Equations (4)–(7) identify the extra restriction; they do not prove that the actual chain violates it.

Uniformly bounded local or energy-gauge corrections cannot hide a divergence of this diagonal descendant cost. For \(\|c_\eta\|\le C_0\),

\[
\sqrt{\eta m_{\mathsf T_La_\eta}(\eta)}
\le\sqrt{\eta m_{\mathsf T_L(a_\eta+c_\eta)}(\eta)}+2gC_0.
\tag{8}
\]

This applies to the bounded even-reflection completion in the canonical \(ZY\) corrector and to the explicit local alternative described in the boundary note, after the fixed source normalization is included. The gauge removal below is different: it removes \(\mathsf T_+\) from the physical vertex itself.

## Balanced endpoint gauge

Compose the bounded first-letter gauge with the modified-span phase:

\[
G_k=e^{ikD}e^{-ik\Gamma_L}
=\exp\!\left[\frac{ik}{2}(N-3-\Gamma_L+\Gamma_R)\right].
\]

Let \(\mathsf F_L,\mathsf F_R\) be the transverse-field commutator acting on the first and last letters. Let \(\mathsf F_1\) be that action restricted to one-site words, and set

\[
\mathsf F_\Sigma=\mathsf F_L+\mathsf F_R-2\mathsf F_1.
\]

Exact phase bookkeeping gives

\[
\boxed{
\widehat L_k=G_kL_kG_k^\dagger
=L_0+2\sin(k/2)\mathsf T_-
+(\cos(k/2)-1)\mathsf F_\Sigma.}
\tag{9}
\]

The correction \(2\mathsf F_1\) is necessary because the two endpoints coincide on a one-site word. Both perturbations vanish there. On longer words the endpoint actions are independent, giving

\[
\|\mathsf T_-\|=2g,\qquad
\|\mathsf F_\Sigma\|=4g.
\]

The first vertex is now purely reflection odd. The second derivative is \(-\mathsf F_\Sigma/4\), which is reflection even and is retained in (9). The conjugation is a well-defined unitary for every \(k\); its unbounded diagonal generator causes no domain ambiguity because the difference in (9) is bounded on the common local core and hence on the self-adjoint generator domain.

## Exact density and source

The original symmetric density vector in the anchored representation is

\[
e_k=ZZ+\frac{1+e^{ik}}2(gX+hZ).
\]

Its transformed vector is

\[
\boxed{G_ke_k=e^{-ik/2}E_k,
\qquad E_k=ZZ+\cos(k/2)(gX+hZ).}
\tag{10}
\]

Its norm is exactly

\[
\|E_k\|^2=s_e(k)=1+(g^2+h^2)\cos^2(k/2),
\qquad \chi=1+g^2+h^2.
\]

The transformed current is independent of momentum, and continuity gives

\[
\boxed{\widehat L_kE_k=-2\sin(k/2)j.}
\tag{11}
\]

In particular,

\[
S(k,t)=\langle E_k,e^{it\widehat L_k}E_k\rangle
\]

is the original physical correlation exactly. Although \(E_k-q=O(k^2)\), there is no need to replace it by \(q\) or accept an \(O(k^2)t\) source error. Retaining (10) handles the moving density and susceptibility directly. A fixed-energy compression would require its projection to move as well; no such compression is needed for the following argument.

## The reduced sufficient condition

Choose reflection-odd, even-\(Y\) correctors for the physical current, with

\[
r_\eta=j-\delta_0a_\eta,
\qquad
\eta\|a_\eta\|^2+\eta^{-1}\|r_\eta\|^2\le C_J.
\tag{12}
\]

Projection onto these symmetries cannot increase the cost. The canonical current corrector is one possible family, but the result does not require it. Bounded Abel response for the earlier unit source \(ZY\) implies (12), because its odd-reflection component is \(-j/(2g)\).

The needed next source estimate can now be restricted to

\[
\boxed{
\eta m_{\mathsf T_-a_\eta}(\rho)\le C_-,
\qquad 0<\eta\le\eta_0,\quad \eta^2\le\rho\le\rho_0.}
\tag{13}
\]

It contains no \(\mathsf T_+\) condition. In particular the canonical modified-span restriction (7) is not part of this sufficient physical criterion.

Here is an explicit transfer bound with normalization intact. Put \(s=2|\sin(k/2)|\le1\). Equation (9) has the form

\[
\widehat L_k-L_0=s\widehat W_k,
\quad \widehat W_k=\operatorname{sgn}(k)\mathsf T_-+\mathcal E_k,
\quad \|\mathcal E_k\|\le gs,
\quad \|\widehat W_k\|\le4g.
\]

For observation time \(\mathcal T\ge1\), choose

\[
\eta=\mathcal T^{-1}+s^{3/2},\qquad
\rho=2/\mathcal T+4gs.
\]

The actual \(g=7/5\) makes \(\rho\ge\eta^2\) for these small parameters. Applying the two integrated-corrector identities to (11), (12), and (13) yields

\[
\begin{aligned}
\|(e^{i\mathcal T\widehat L_k}-I)E_k\|
\le{}&(3\sqrt{C_J}+2\sqrt{C_-})s\sqrt{\mathcal T}\\
&+(\sqrt{C_J}+2\sqrt{2gC_-})s^{7/4}\mathcal T
+g\sqrt{C_J}s^{9/4}\mathcal T.
\end{aligned}
\tag{14}
\]

The cosine remainder is the last term. The bound is uniform for every smaller time using the same endpoint-selected correctors. Finally,

\[
\left|\frac{S(k,t)}\chi-1\right|
\le\frac{(g^2+h^2)s^2}{4\chi}
+\frac1{\sqrt\chi}\|(e^{it\widehat L_k}-I)E_k\|.
\tag{15}
\]

Thus (12)–(13) suffice for the same conditional freezing at \(\mathcal T=o(s^{-7/4})\), with the specified symmetric density and physical current. This still stops short of diffusion. No bound in (13) has been proved by the present algebra.

## The remaining spectral sector

For a real Hermitian first corrector with the symmetries in (12), the reduced descendant \(z_\eta=\mathsf T_-a_\eta\) is reflection even and odd in linear \(Y\) parity. It is consequently orthogonal to the entire initial current cyclic subspace, which is reflection odd. It also has zero overlap with the reflection-odd completed thermal insertion \(\{J,H\}/2\). The earlier odd thermal-sum channel therefore is not the remaining source in this balanced formulation.

A finite-ring consequence is stronger than a fixed-degree charge test. Combined reflection and complex conjugation preserve each joint energy-momentum eigenspace: complex conjugation reverses momentum, and reflection reverses it again. Every Hermitian scalar function of \(H_N\) and translation is fixed by this antiunitary, whereas a descendant with the stated symmetries changes sign. Their real tracial overlap is exactly zero. Any finite-ring conserved overlap must therefore lie in a multiplicity within a joint energy-momentum eigenspace. This does not exclude thermodynamic invariant vectors or establish uniform spectral-window bounds.

The physical separated channel has a relative-current form. For separated symmetric energy densities and their currents, define

\[
\mathcal D_r=j_0e_r-e_0j_{r+1},\qquad r\ge4.
\]

This is reflection even and odd in \(Y\) parity. The sum \(j_0e_r+e_0j_{r+1}\) is reflection odd and cannot couple to \(z_\eta\). Continuity and common translation give the exact identity

\[
\boxed{\delta_0(e_0e_r)=\mathcal D_r-\mathcal D_{r-1}.}
\tag{16}
\]

For any odd-\(Y\) source \(z\), stationarity then gives

\[
\langle\mathcal D_r-\mathcal D_{r-1},(\rho-\delta_0)^{-1}z\rangle
=-\rho\langle e_0e_r,(\rho-\delta_0)^{-1}z\rangle.
\tag{17}
\]

The equal-time contact vanishes by parity. Summing this difference would require control of separation tails, so (17) does not itself close (13).

## Interpretation

The positive Ward identity diagnoses an unnecessary condition on a canonical corrector in the anchored first-letter gauge. The balanced formulation removes that channel, keeps both momentum vertices, and replaces the previous mixed source by the fixed physical current. Its remaining descendant lies in a different reflection sector from the initial current and from the completed thermal sum.

These are actual-chain restrictions on the next estimate, not a proof of it. In particular no growth law for canonical operator span is asserted, no finite-ring simplicity is presumed, and no generic two-level argument is promoted to diffusion. The outstanding question is the wedge bound (13) for this narrower reflection-even, odd-\(Y\) source, or for another selected family satisfying the same first critical cost.

The [odd-current slow-sector construction](odd-current-slow-sector.md) proves that even this precise symmetry sector contains slow vectors with nonvanishing \(\mathsf T_-\) coupling. A uniform channel bound therefore fails. The [vertex-kernel witness](vertex-kernel-obstruction.md) also rules out suppressing the descendant by imposing \(\mathsf T_-a=0\): such a primitive cannot improve the physical current residual at all. The [coupled certificate](descendant-certificate.md) retains both source equations in a joint quadratic optimization with four exact defects; its possible uniform bound remains unproved.

The [relative-current theorem](relative-current-bound.md) now supplies an unconditional bound for each separated \(\mathcal D_r\), explicit critical correctors, and precise packet cancellation. Relating the full descendant to those controlled pieces is still open. For the transfer conclusion alone, the [single-curve formulation](joint-transfer-curve.md) further weakens the required parameter range to \(\rho=\eta^{2/3}\), using jointly selected first and second trials.

The subsequent [contact completion](relative-current-contact.md) gives an exact local primitive for every fixed relative current. The [stress normal form](stress-channel-reduction.md) then removes controlled derivatives, first residuals, and the forced bounded contact from the full descendant, leaving one combined stress-plus-complement source. The [saved-source projections](relative-current-projection.md) quantify both channel components and the substantial remaining norm at the retained finite parameters. They do not establish the remaining low-frequency estimate.
