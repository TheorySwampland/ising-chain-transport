# The remaining vertex above a finite Pauli weight

Date: 2026-11-15. Status: exact grading and an unconditional obstruction for the actual Ising bath, including its compression above any fixed Pauli weight. The actual current-corrector response remains unresolved. No numerical calculation is used.

## Result

Let \(\mathsf N\) count the nonidentity letters in an anchored Pauli word. This is Pauli weight, not span: a word with two distant occupied sites has weight two. Write \(P_{\le M}=\mathbf1_{[1,M]}(\mathsf N)\) and \(P_{>M}=I-P_{\le M}\).

For the self-adjoint remaining vertex \(W\) in [stress-channel-reduction.md](stress-channel-reduction.md),

\[
\boxed{
W-C=P_{\le4}(W-C)P_{\le4},
\qquad W P_{>4}=C P_{>4}.}
\tag{1}
\]

Thus the subtraction is exactly confined to low Pauli weight. It does not modify the balanced endpoint coupling on any word with five or more occupied sites.

The derivative normal form is similarly confined. In

\[
C=W+\delta Q-Q^\dagger\delta,
\qquad \delta=iL_0,
\]

both \(Q\) and \(\delta Q\) are bounded and satisfy

\[
\boxed{
Q=P_{\le4}QP_{\le4},
\qquad
\delta Q=P_{\le4}\delta QP_{\le4}.}
\tag{2}
\]

Here \(Q=(\mathcal A_*+\mathcal E^\dagger)/2\) uses the completed primitive, including the [exact local inverse](local-source-inverse.md) for \(XY+YX\). In particular \(Q^\dagger j=0\); no fixed local-source remainder is needed.

There are normalized Hermitian vectors \(v_n\) of weight at least five, even under reflection and odd under linear \(Y\) parity, such that

\[
v_n\rightharpoonup0,
\qquad \|L_0v_n\|\longrightarrow0,
\qquad
\boxed{\|Wv_n\|^2=\|Cv_n\|^2\ge c_*^2
:=\frac{g^2(1+h^2)}\chi.}
\tag{3}
\]

Their one-step derivatives also have weight at least five. Therefore the same sequence is slow for the self-adjoint compression of \(L_0\) to weight greater than four. The conclusion is stronger than saying that the old slow sector still exists somewhere in the full Hilbert space: it survives wholly inside the bath untouched by this normal form.

The actual first-corrector equation imposes a different restriction. Let \(a_\eta=a_{\eta,\mathrm{low}}+a_{\eta,\mathrm{high}}\) be the weight-four decomposition. With a fixed bounded interface

\[
J_{45}=P_5\delta P_4,
\qquad \|J_{45}\|\le4\sqrt{20},
\]

it implies

\[
\boxed{
\delta_{>4}a_{\eta,\mathrm{high}}
=-r_{\eta,\mathrm{high}}-J_{45}a_{\eta,\mathrm{low}},
\qquad r_\eta=j-\delta a_\eta.}
\tag{4}
\]

This is an actual boundary-forced high-weight problem. The escaping vectors in (3) have not been shown to arise from that forcing. Consequently (3) rules out a uniform bath bound for \(W\), but does not rule out the selected current-corrector estimate.

## Exact weight cutoff

The balanced vertex \(C=(\mathsf T_L-\mathsf T_R)/2\) flips an endpoint \(Y\) to \(Z\), or \(Z\) to \(Y\), and kills an endpoint \(X\). It preserves the occupied set, hence commutes with every Pauli-weight projection.

All the relative-current packets \(\mathcal D_r\) contain at most four occupied sites: each monomial of the physical current has two occupied sites and each energy monomial has at most two. Their Jordan contacts also have weight at most four. The stress packets \(H_r\) have weight at most four, while \(v=XY+YX\) has weight two. Therefore, with

\[
P_{\mathrm{ch}}=\Pi_{\mathrm{full}}+P_v,
\qquad
\mathcal S=\mathcal DG^{-1}\mathcal H^\dagger,
\]

both \(P_{\mathrm{ch}}\) and \(\mathcal S\) are supported on \(P_{\le4}\) on both sides. The combined remaining map is

\[
\mathcal V_{\mathrm{rem}}=\mathcal S+(I-P_{\mathrm{ch}})C
=C+M,
\qquad
M=\mathcal S-P_{\mathrm{ch}}C
=P_{\le4}MP_{\le4}.
\]

Averaging with its adjoint proves (1). In particular \(W\) commutes with the cutoff \(P_{\le4}\), although it need not preserve each individual low weight.

For (2), the primitive map \(\mathcal A\) has range in the energy-pair packet space plus a finite contact space, all of weight at most four. Its coefficient map \(\mathcal K^\dagger\) only sees weight at most four. The contact-completion primitive has the same property. The explicit derivative of each primitive lies in the relative-current channel, so \(\delta\mathcal A_*\) is supported on weight at most four on both sides.

Similarly, \(\mathcal E\) has both its range and adjoint range in weight at most four. The global identity

\[
\mathcal E\delta=\mathcal V_{\mathrm{rem}}+\delta\mathcal A_*-C
\]

shows that its bounded extension has the same cutoff. Taking adjoints proves that \(\delta\mathcal E^\dagger\) has that cutoff as well. The definition \(Q=(\mathcal A_*+\mathcal E^\dagger)/2\) proves (2). The local \(v\) contact primitive has weight at most three, so its inclusion preserves this argument.

An additional exact cancellation follows:

\[
\boxed{Q^\dagger\delta P_{>4}=0.}
\tag{5}
\]

This includes weight five; the naive statement that a commutator changes weight by at most one would only give it above weight five. Here the cancellation uses the explicit primitive, not just the grading.

## Symmetry retained by the actual source

All maps have real coefficients in the Hermitian Pauli basis. The map \(Q\) preserves linear \(Y\) parity, while \(W\) reverses it. The packet maps \(\mathcal S,\mathcal A_*,\mathcal E\) have reflection-even range. Since \(C\) reverses reflection parity, it follows that

\[
P_{\mathscr R=-1}W P_{\mathscr R=-1}=0,
\qquad
P_{\mathscr R=-1}Q P_{\mathscr R=-1}=0,
\qquad
P_{\mathscr R=-1}Q^\dagger P_{\mathscr R=-1}=0.
\tag{6}
\]

Thus \(W\) sends an actual reflection-odd, even-\(Y\) current corrector to the same reflection-even, odd-\(Y\) sector as \(C\). It need not reverse reflection on other inputs. Reflection averaging would remove its extra even-to-even block without changing its action on the actual corrector inputs, but gives no further source restriction in (6).

## Fixed-weight interface

For any anchored Pauli word, an onsite field commutator preserves weight. A nonzero commutator with a \(ZZ\) bond has one endpoint equal to \(X\) or \(Y\), and the other endpoint equal to either \(I\) or \(Z\). It respectively adds or removes one occupied site. Hence

\[
P_n\delta P_m=0\qquad\text{if }|n-m|>1.
\tag{7}
\]

This decomposition also has bounded interfaces, despite arbitrarily large spatial separation. A weight-\(M\) input has at most \(2M\) incident bonds that can increase its weight, each with coefficient of magnitude two. A weight-\(M+1\) output has at most \(2(M+1)\) reverse contractions. The Schur bound on the anchored coefficient matrix gives

\[
\boxed{
J_M:=P_{>M}\delta P_{\le M}=P_{M+1}\delta P_M,
\qquad \|J_M\|\le4\sqrt{M(M+1)}.}
\tag{8}
\]

Coincident anchored outputs only combine entries already counted in their absolute row and column sums. On weight at most \(M\), the onsite and bond row sums also give the conservative bound

\[
\|P_{\le M}\delta P_{\le M}\|
\le2M(|g|+|h|+2).
\tag{9}
\]

These estimates justify the compressed generator. On the finite-word core, \([\delta,P_{\le M}]=J_M+J_M^\dagger\) is bounded. It follows that the cutoff preserves \(D(\delta)\): the graph estimate for \(\delta P_{\le M}\) extends by the core property. Subtracting the bounded skew-adjoint off-diagonal part \(J_M-J_M^\dagger\) from \(\delta\) gives a skew-adjoint operator reduced by the two cutoffs. Its high-weight restriction \(\delta_{>M}=iL_{>M}\) is therefore skew-adjoint, and \(L_{>M}\) is self-adjoint.

For any first corrector and \(M\ge2\), because \(j\) has weight two, the two exact block equations are

\[
\begin{aligned}
\delta_{\le M}a_{\mathrm{low}}-J_M^\dagger a_{\mathrm{high}}
&=j-r_{\mathrm{low}},\\
\delta_{>M}a_{\mathrm{high}}+J_Ma_{\mathrm{low}}
&=-r_{\mathrm{high}}.
\end{aligned}
\tag{10}
\]

At \(M=4\), (2) further gives

\[
\boxed{J_{45}Q=0.}
\tag{11}
\]

Thus the removed primitive lies in a low-weight subspace with no instantaneous outflow across this interface. The high-weight forcing in (4) is not reduced by that primitive subtraction.

For the canonical resolvent \(b_\eta=(\eta-\delta)^{-1}j\), the restriction has the exact propagation form

\[
\boxed{
b_{\eta,\mathrm{high}}
=(\eta-\delta_{>4})^{-1}J_{45}b_{\eta,\mathrm{low}}.}
\tag{12}
\]

The canonical first corrector is obtained from the two opposite resolvents, or equivalently by its \(Y\)-parity component. Equation (12) restricts its high-weight input to a dynamically propagated weight-five boundary source. Neither boundedness of \(J_{45}\) nor the first critical norm alone presently controls the second response of this propagated source.

## Slow packet inside the compressed bath

The construction in [odd-current-slow-sector.md](odd-current-slow-sector.md) supplies finite opposite-frequency packets \(u_n,\bar u_n\), with residual \(\varepsilon_n\to0\), and their normalized antisymmetric tensor pair \(z_n\). This pair is Hermitian, odd in \(Y\) parity, and has two-factor generator residual at most \(4\varepsilon_n\). Let

\[
\widehat q=\frac{ZZ+gX+hZ}{\sqrt\chi},
\qquad L_0\widehat q=0.
\]

Fix \(M\ge2\), set \(N=M+1\), and use the \(N\)-cluster seed

\[
F_n=\widehat q^{\otimes(N-2)}\otimes z_n.
\tag{13}
\]

Every cluster is nontrivial, so every physical word obtained from a separated embedding has weight at least \(N>M\). Choose \(N-1\) product sine windows for the gap variables, of width \(W_n\to\infty\), with distinguishable ordered centers such as \(R,4R,\ldots,4^{N-2}R\), where \(R\) exceeds the cluster span and window width by a fixed large factor. Unique long gaps identify every tensor factor and make the embedding isometric.

Only a cluster's left boundary action changes its anchor. The two end-cluster anchor shifts change one gap, and each of the \(N-2\) internal shifts changes two adjacent gaps. The exact boundary action has norm two, so the same intertwining calculation as in the earlier note gives

\[
\|L_0A_n\|
\le4\varepsilon_n+8(N-1)d_{W_n},
\qquad
d_W=2\sin\frac\pi{2(W+1)}\le\frac\pi{W+1}.
\tag{14}
\]

No one-step term can erase an entire cluster: a nonzero Pauli commutator is traceless and has a nonidentity Pauli output. The separating gaps prevent a single Hamiltonian bond from joining different clusters. Therefore \(L_0A_n\), as well as \(A_n\), has weight at least \(N\).

Reflection reverses the widely distinguished gap windows. The original and reflected supports are disjoint, including after endpoint flips. Consequently

\[
v_n=\frac{A_n+\mathscr RA_n}{\sqrt2}
\]

is normalized, reflection even, odd in \(Y\) parity, and weakly converges to zero as the gap windows escape. Equations (13)–(14) give \(\|L_0v_n\|\to0\), and

\[
P_{>M}v_n=v_n,
\qquad P_{>M}L_0v_n=L_0v_n,
\qquad L_{>M}v_n=L_0v_n.
\tag{15}
\]

The first energy marker provides an unchanged endpoint coupling:

\[
\mathsf T_L\widehat q=-\frac{2g}{\sqrt\chi}(YZ+hY),
\quad
\langle\widehat q,\mathsf T_L\widehat q\rangle=0,
\quad
\|\mathsf T_L\widehat q\|^2=\frac{4g^2(1+h^2)}\chi.
\]

Its left endpoint action is orthogonal to the last cluster's right endpoint action. Reflection symmetrization preserves this norm calculation, so

\[
\boxed{\|Cv_n\|^2\ge\frac{g^2(1+h^2)}\chi=c_*^2.}
\tag{16}
\]

For the present normal form take \(M=4\), hence five clusters. More generally, any bounded self-adjoint \(W'\) satisfying

\[
W'-C=P_{\le M}(W'-C)P_{\le M}
\]

obeys \(W'v_n=Cv_n\) exactly. Thus no fixed finite-weight normal form can remove this whole-bath obstruction.

## Response obstruction and its limit

Let \(P_{\mathrm{in},>M}\) project onto weight greater than \(M\), even \(Y\) parity, and odd reflection. Set \(w_n=Cv_n/\|Cv_n\|\), so \(P_{\mathrm{in},>M}w_n=w_n\). Weighted Cauchy–Schwarz gives

\[
\left\langle W'w_n,
\frac\rho{\rho^2+L_0^2}W'w_n\right\rangle
\ge
\frac{|\langle v_n,W'w_n\rangle|^2}
{\rho+\rho^{-1}\|L_0v_n\|^2}.
\]

Self-adjointness and \(W'v_n=Cv_n\) make the numerator equal to \(\|Cv_n\|^2\). Taking \(n\to\infty\) at fixed \(\rho>0\) proves

\[
\boxed{
\left\|P_{\mathrm{in},>M}W'
\frac\rho{\rho^2+L_0^2}W'P_{\mathrm{in},>M}\right\|
\ge\frac{c_*^2}\rho.}
\tag{17}
\]

The same proof applies with \(L_{>M}\), using (15). In particular it applies to \(W\) at \(M=4\), with the same constant as for the original balanced vertex.

The two-sided normal form does suppress its own correction between two small spectral windows. If \(E_\epsilon=\mathbf1_{[-\epsilon,\epsilon]}(L_0)\), then

\[
\|E_\epsilon(C-W)E_\nu\|
\le(\epsilon+\nu)\|Q\|.
\tag{18}
\]

This does not supply a bound for \(E_\epsilon W E_\nu\); it says that the leading coupling between two low-frequency windows is retained. The proof of (17) only makes the output test vector slow. It does not show that its input \(w_n\) satisfies the first-corrector equation, or that both sides of this coupling are slow.

The actual unresolved estimate must therefore use the source restriction (10)–(12), or additional information about the local current family. The finite-weight subtraction isolates useful controlled contributions, but cannot justify replacing the remaining selected-source problem by a uniform bath estimate. No failure of the selected-source bound, current atom exclusion, or diffusion is inferred from (17).

The [corrector frequency-window estimate](corrector-frequency-window.md) gives one such additional restriction under first criticality: high input and output Liouvillian frequencies can be removed with an explicit error, leaving a selected double-window source. That statement does not identify Pauli weight with frequency or assert a norm bound on the entire compressed operator.

The subsequent [exact interface calculation](weight-interface-coercivity.md) sharpens the coarse bound above to $\|J_{45}\|=2\sqrt{14}$, identifies the nonzero singular gap and polynomial kernel projection, and bounds the actual incoming forcing's weighted Abel response by $C_J\max\{\rho,\eta^2/\rho\}$ under first criticality. Bath propagation followed by the endpoint vertex remains outside that estimate. These additions do not change the full-bath obstruction proved here.
