# Low-frequency observability of the balanced endpoint vertex

Date: 2026-11-15. Status: actual-chain endpoint estimate and its canonical-source consequence. All short-span contacts are retained through a finite-rank remainder. No numerical calculation is used. The result diagnoses an overly strong ordinary-norm condition; it does not disprove dressed memory stability or diffusion.

## Result

For the specified \(g=7/5\), \(h=1809/2000\), let \(\delta=iL_0\), let \(C=(\mathsf T_L-\mathsf T_R)/2\), and let \(P_3\) project onto Pauli words of span at most three. There is a finite constant \(K_{g,h}\) such that

\[
\boxed{
\|a\|\le K_{g,h}
\bigl(\|\delta a\|+\|Ca\|+\|P_3a\|\bigr),
\qquad a\in D(\delta).}
\tag{1}
\]

In particular, no normalized weakly null sequence can be simultaneously \(\delta\)-small and \(C\)-small. This differs from the earlier slow vectors whose \(C\) norm was bounded below: (1) controls the complementary possibility of concentrating in \(\ker C\).

The finite-rank term in (1) does not classify possible localized joint zero modes. Put \(\mathcal N=\ker\delta\cap\ker C\). The estimate implies that \(\mathcal N\) is finite dimensional and that a second finite constant satisfies

\[
\boxed{
\|a\|\le K'_{g,h}(\|\delta a\|+\|Ca\|),
\qquad a\in D(\delta)\cap\mathcal N^\perp.}
\tag{2}
\]

Every canonical source corrector lies in this subspace. Consequently, for

\[
A_\epsilon^f=-\delta(\epsilon^2+L_0^2)^{-1}f,
\qquad \chi_f(\epsilon)=\epsilon\|CA_\epsilon^f\|^2,
\]

the exact asymptotic characterization is

\[
\boxed{
\chi_f(\epsilon)\to0
\quad\Longleftrightarrow\quad
\left\langle f-P_0f,
\frac\epsilon{\epsilon^2+L_0^2}(f-P_0f)\right\rangle\to0,}
\tag{3}
\]

where \(P_0\) is the invariant spectral projection. Under a bounded full source response, \(P_0f=0\), so the right side is simply \(m_f(\epsilon)\to0\).

Thus the one-sided ordinary-norm hypothesis in [bounded-source-stability.md](bounded-source-stability.md) cannot cover a positive finite Abel limit for either actual source pair. The relevant weaker target is the low-frequency response of \(CA_\epsilon^f\), or a second corrector for it, rather than its unweighted norm.

## Endpoint kernel

For a word of span at least two, the two endpoint actions commute and each has spectrum \(\{0,2g,-2g\}\). Therefore

\[
\sigma(C)\subset\{0,\pm g,\pm2g\},
\qquad
P_C:=\mathbf1_{\{0\}}(C)
=I-\frac{5C^2}{4g^2}+\frac{C^4}{4g^4}.
\tag{4}
\]

One-site words also belong to \(\ker C\). At a fixed interior word, the endpoint kernel has the orthonormal basis

\[
XX,\qquad (YY+ZZ)/\sqrt2,\qquad (YZ+ZY)/\sqrt2.
\]

Introduce the interior-word Hilbert space

\[
\mathscr K=\bigoplus_{n\ge0}(\mathbb C^4)^{\otimes n},
\]

including the empty word and all interior identity letters. An exact-kernel tail \(b\) with \(P_3b=0\) can be written uniquely as

\[
\boxed{
b=(XX)f+\frac{YY+ZZ}{\sqrt2}u
+\frac{YZ+ZY}{\sqrt2}v,}
\tag{5}
\]

where \(f,u,v\) have interior length at least two. Parentheses in (5) denote insertion of the interior vector between the two displayed endpoint letters. Its squared norm is \(\|f\|^2+\|u\|^2+\|v\|^2\).

Let \(L_A,R_A\) prepend or append the interior letter \(A\); these are isometries. Their adjoints remove that letter when it is present and otherwise give zero. Let \(J_L,J_R\) exchange \(I,Z\) at the first and last interior site, annihilate \(X,Y\), and vanish on the empty word. They commute and have spectra in \(\{-1,0,1\}\).

## Five exact output rows

For an endpoint pattern \(AB\), let \(\pi_{AB}\) extract its interior coefficient vector from an output. The same notation with a normalized endpoint combination denotes its orthogonal row projection. Direct Pauli commutation, including every exterior extension and contraction, gives

\[
\boxed{
\begin{aligned}
\pi_{(YY-ZZ)/\sqrt2}\delta b
={}&(4g-L_X-R_X-L_X^\dagger-R_X^\dagger)v,\\
\pi_{(XY+YX)/\sqrt2}\delta b
={}&(2h+J_L+J_R)(u-\sqrt2f)
+(L_Y^\dagger+R_Y^\dagger)v,\\
\pi_{XZ}\delta b
={}&-2R_Yf+\sqrt2L_Y^\dagger u
+\sqrt2(h+J_L)v,\\
\pi_{ZX}\delta b
={}&-2L_Yf+\sqrt2R_Y^\dagger u
+\sqrt2(h+J_R)v,\\
\pi_{(YZ-ZY)/\sqrt2}\delta b
={}&(R_X-L_X-L_X^\dagger+R_X^\dagger)u.
\end{aligned}}
\tag{6}
\]

The interior Hamiltonian acts identically on each endpoint component and does not enter these orthogonal output rows. The shifts in (6) are the exterior terms and endpoint contractions. No large-span boundary is discarded. The restriction \(P_3b=0\) removes the coincident-endpoint and empty-interior contacts; those contacts are restored explicitly in the passage to (1).

The first row is a positive operator with lower bound

\[
\kappa_g=4(g-1)=\frac85.
\]

The second row's multiplication operator has inverse norm at most \(\kappa_h^{-1}\), where

\[
\boxed{
\kappa_h=\min_{n\in\{-2,-1,0,1,2\}}|2h+n|
=\frac{191}{1000}.}
\tag{7}
\]

The two nonzero constants are the actual-coupling inputs to the argument. The proof applies whenever \(g>1\) and \(2h\notin\{-2,-1,0,1,2\}\).

## Coercivity on the exact-kernel tail

Write \(d=u-\sqrt2f\) and \(e=\|\delta b\|\). Every row norm in (6) is at most \(e\), so

\[
\|v\|\le c_v e,\qquad
\|d\|\le c_d e,
\quad
c_v=\kappa_g^{-1},\quad
c_d=\frac{1+2c_v}{\kappa_h}.
\tag{8}
\]

The third and fourth rows imply

\[
\|(L_Y^\dagger-R_Y)f\|,
\ \|(R_Y^\dagger-L_Y)f\|
\le b_0e,
\]

\[
b_0=\frac12+\frac{c_d}{\sqrt2}
+\frac{(|h|+1)c_v}{\sqrt2}.
\tag{9}
\]

Since \(R_Y\) and \(L_Y\) are isometries, (9) makes \(f\) concentrate on interiors beginning and ending in \(Y\). Precisely, with the commuting projections \(P_L=L_YL_Y^\dagger\), \(P_R=R_YR_Y^\dagger\), and \(f_0=P_LP_Rf\),

\[
\|f-f_0\|^2\le4b_0\|f\|e.
\tag{10}
\]

Let \(T=R_X-L_X-L_X^\dagger+R_X^\dagger\), of norm at most four. The last row of (6) gives

\[
\|Tf\|\le a_0e,
\qquad a_0=(1+4c_d)/\sqrt2.
\]

On \(f_0\), both \(X\)-annihilators vanish. The two creation images have respectively first letter \(Y\) and \(X\), so they are orthogonal. Hence \(\|Tf_0\|=\sqrt2\|f_0\|\). Together with (10),

\[
\sqrt2\|f\|
\le a_0e+(4+\sqrt2)\sqrt{4b_0\|f\|e}.
\]

Young's inequality now supplies the explicit bound

\[
\|f\|\le K_fe,
\qquad
K_f=1+4c_d+2(4+\sqrt2)^2b_0.
\]

Combining this with (8) proves

\[
\boxed{
\|b\|\le K_{\rm tail}\|\delta b\|,
\qquad
K_{\rm tail}=(1+\sqrt2)K_f+c_d+c_v,
\quad b\in\ker C,\quad P_3b=0.}
\tag{11}
\]

The constants are deliberately conservative. Their significance is uniformity in interior length and Pauli weight, including arbitrary endpoint correlations.

All five rows in (6) are orthogonal to \(\ker C\). Thus the same proof may use \(e=\|(I-P_C)\delta b\|\). On an exact-kernel vector, \(Db=-C\delta b\), and the spectral gap of \(C\) off its kernel gives the stronger bounded-operator estimate

\[
\boxed{\|b\|\le\frac{K_{\rm tail}}g\|Db\|,
\qquad b\in\ker C,\quad P_3b=0.}
\tag{11a}
\]

By density this holds for every Hilbert vector with the displayed support restrictions, without a generator-domain requirement. Decomposing a general vector into \((I-P_C)a\), \(P_3P_Ca\), and its exact-kernel tail gives

\[
\boxed{\begin{aligned}
\|a\|\le{}&\frac{K_{\rm tail}}g\|Da\|
+\left(\frac1g+\frac{K_{\rm tail}\|D\|}{g^2}\right)\|Ca\|\\
&+\left(1+\frac{K_{\rm tail}\|D\|}g\right)\|P_3a\|.
\end{aligned}}
\tag{11b}
\]

This is a finite-depth endpoint observation inequality with a finite-rank contact. In particular \(\ker C\cap\ker D\) is finite dimensional, and no arbitrarily long exact-kernel tail can remain dark to the first commutator. The boundedness of \(D\) used here is justified next.

## Approximate kernel and domain

The exact first commutator \(D=[\delta,C]\) is bounded by the endpoint formulas in [endpoint-force-propagation.md](endpoint-force-propagation.md). Its next commutator \(F=[\delta,D]\) is bounded as well. Each summand of \(D\) is a finite prefix or suffix substitution, adding or removing at most one endpoint letter. In its commutator with the finite-range generator, the untouched interior cancels by translation covariance. Only a fixed finite number of additional endpoint letters is reached. Short-span overlaps add finitely many finite-rank terms. This gives a bounded extension of \(F\), without an assumption on bulk evolution or operator spreading.

The same core argument shows that \(C,D\) preserve \(D(\delta)\). For \(a\in D(\delta)\), integration by parts yields

\[
\boxed{
\|Da\|^2
\le(\|D\|\|\delta a\|+\|F\|\|a\|)\|Ca\|
+\|Da\|\|C\|\|\delta a\|.}
\tag{12}
\]

Indeed, substitute \(Da=\delta Ca-C\delta a\) in its squared norm and move \(\delta\) from \(Ca\) to \(Da\), using \(\delta Da=D\delta a+Fa\). This justifies every domain operation in (12).

Suppose (1) failed. There would be normalized \(a_n\) with \(\delta a_n,Ca_n,P_3a_n\to0\). Equation (12) gives \(Da_n\to0\). The polynomial projection (4) then obeys

\[
\|(I-P_C)a_n\|\le\|Ca_n\|/g\to0,
\qquad [\delta,P_C]a_n\to0.
\]

Thus \(P_Ca_n\) is asymptotically normalized and \(\delta\)-small in the exact kernel. Since \(C\) preserves span, \(P_C\) commutes with \(P_3\). Subtract \(P_3P_Ca_n\); its norm and derivative vanish because \(\delta P_3\) is bounded finite rank. The remaining sequence violates (11), proving (1).

This argument retains all span-one, span-two, and span-three contacts. The row identities extend from local kernel tails to their generator-domain closure by the bounded commutator of the polynomial \(P_C\); the finite projection \(P_3\) preserves the domain as well.

## Removing the compact remainder on canonical vectors

The estimate (1) makes the unit ball of \(\mathcal N=\ker\delta\cap\ker C\) compact, because \(P_3\) has finite rank. Hence \(\mathcal N\) is finite dimensional.

If (2) failed, choose a normalized sequence in \(\mathcal N^\perp\) with both defects tending to zero. Pass to a subsequence whose \(P_3\) images converge. Applying (1) to differences makes this subsequence Cauchy in Hilbert norm. Closedness of \(\delta\) gives a nonzero limit in \(\mathcal N\), still orthogonal to \(\mathcal N\), a contradiction. This proves (2) without identifying possible joint zero modes.

Canonical correctors belong to \((\ker\delta)^\perp\), hence to \(\mathcal N^\perp\). Also

\[
\delta A_\epsilon^f
=\frac{L_0^2}{\epsilon^2+L_0^2}f,
\qquad \|\delta A_\epsilon^f\|\le\|f\|.
\]

Define \(N_f(\epsilon)=\epsilon\|A_\epsilon^f\|^2\). Equation (2) and \(\|C\|=2g\) give the quantitative comparison

\[
\boxed{
\left(\frac{\sqrt{N_f(\epsilon)}}{K'_{g,h}}
-\sqrt\epsilon\,\|f\|\right)_+^2
\le\chi_f(\epsilon)\le4g^2N_f(\epsilon).}
\tag{13}
\]

This is a statement about the actual canonical source family. It does not assert a gap for \(L_0\) or a uniform bath resolvent bound.

## Abel response consequence

Spectral calculus gives

\[
N_f(\epsilon)
=\int\frac{\epsilon\omega^2}{(\epsilon^2+\omega^2)^2}\,d\mu_f(\omega)
=\frac{m_f(\epsilon)+\epsilon m_f'(\epsilon)}2.
\tag{14}
\]

Writing \(w_f=\|P_0f\|^2\), integration gives the exact positive identity

\[
\boxed{
m_f(\epsilon)-\frac{w_f}\epsilon
=\frac2\epsilon\int_0^\epsilon N_f(r)\,dr.}
\tag{15}
\]

The integration constant is \(w_f\), since \(\epsilon m_f(\epsilon)\to w_f\). Equations (13)–(15) prove (3). In particular no extra regularity of a spectral density or an Abel derivative is assumed.

If \(m_f(\epsilon)\to D\in(0,\infty)\), then

\[
\boxed{N_f(\epsilon)\to D/2,
\qquad
\liminf_{\epsilon\downarrow0}\chi_f(\epsilon)
\ge\frac{D}{2(K'_{g,h})^2}>0.}
\tag{16}
\]

For completeness, the derivative implication in (16) follows directly from the Abel kernel. Its derivatives obey

\[
|\epsilon m_f'(\epsilon)|\le m_f(\epsilon),
\qquad
|\epsilon^2m_f''(\epsilon)|\le2m_f(\epsilon).
\]

Thus \(m_f(e^{-t})\) has uniformly bounded second derivative at large \(t\). A convergent function with this property has first derivative tending to zero: otherwise a derivative bounded away from zero would, by its Lipschitz bound, force a fixed-size change on a nearby interval. Hence \(\epsilon m_f'(\epsilon)\to0\), and (14) proves the first limit. No separate assumption \(\epsilon m_f'\to0\) is needed.

For a finite source map \(W\), the same argument applies to the matrix \(M_W(\epsilon)=W^\dagger\epsilon(\epsilon^2+L_0^2)^{-1}W\). If \(M_W\to M_0\), then

\[
\epsilon(A_\epsilon^W)^\dagger A_\epsilon^W\to M_0/2.
\]

For every fixed coefficient vector \(c\),

\[
\liminf_{\epsilon\downarrow0}
\epsilon\|CA_\epsilon^Wc\|^2
\ge\frac{c^\dagger M_0c}{2(K'_{g,h})^2}.
\tag{17}
\]

The matrix limit follows by the same derivative bounds and finite-dimensional polarization. Vanishing of the ordinary-norm two-column condition is equivalent to vanishing of the punctured response matrix in operator norm.

## Interpretation for the selected source

Under bounded source response, \(\sqrt\epsilon A_\epsilon^f\rightharpoonup0\). If its Abel limit were positive and \(\chi_f\to0\), these vectors would have norm tending to \(\sqrt{D/2}\), generator defect tending to zero, and endpoint defect tending to zero. Because the nonzero spectrum of \(C\) is separated from zero by \(g\), they would concentrate in \(\ker C\). Equations (1)–(2) exclude exactly that proposed canonical joint Weyl sequence.

This conclusion is about low-frequency observability and weakly null canonical vectors, not a claimed spatial support-growth law. It does not identify where their support would have escaped or assume any ballistic operator spreading.

For the actual \(U,V\) pairs, \(C_bA_\epsilon^U=C_bA_\epsilon^V=0\) by their reflection and \(Y\) parities. Hence the selected condition with \(C_{\rm rem}=C-C_b\) is exactly the one in (3). In a regime where either source has a positive finite Abel limit, its ordinary-norm little-\(o\) condition is impossible. With both source responses bounded, imposing that condition on one block forces its Abel response to vanish, already yielding the earlier vanishing-product criterion.

This does **not** imply a large low-frequency response of \(CA_\epsilon^f\). A nonzero ordinary norm can sit at higher frequencies, or have a controlled inverse returning it to the relevant low-frequency scale. The second-source corrector and dressed output-response criteria remain distinct possibilities. No failure of dressed memory stability follows from (16).

## Compact restriction to a source subspace

Let \(\mathcal K\) be a reducing source cyclic subspace for \(L_0\). If the restriction \(C|_{\mathcal K}:\mathcal K\to\mathcal H\) is compact, then

\[
\boxed{0\notin\sigma_{\rm ess}(L_0|_{\mathcal K}).}
\tag{18}
\]

Indeed, a weakly null Weyl sequence at zero would have generator defect tending to zero. Compactness of \(C|_{\mathcal K}\) and finite rank of \(P_3\) would make its other two defects in (1) tend to zero, contradicting normalization.

Thus compactness requires a punctured spectral gap near zero, allowing only a finite-dimensional zero eigenspace. For a source \(f\in\mathcal K\), it follows that \(m_f(\epsilon)=\|P_0f\|^2/\epsilon+O(\epsilon)\). In particular, a positive finite Abel limit forces \(C|_{\mathcal K}\) to be noncompact. This conclusion uses the observability estimate, not merely the fact that the unrestricted endpoint operator is noncompact.

This is a conditional spectral statement. Zero in the essential spectrum of the actual \(U\)- or \(V\)-generated cyclic subspace has not been established here, and the corollary does not assert it without additional source information. It sharply restricts the earlier compactness route while leaving the low-frequency-return alternatives open.

## A short commutator caveat

The first commutator alone has a nontrivial common kernel. The one-site vectors \(X,Z\) satisfy \(CX=CZ=0\), and their exact derivatives

\[
\delta X=-2(YZ+ZY+hY),\qquad \delta Z=2gY
\]

also lie in \(\ker C\). Thus \(DX=DZ=0\). The energy-orthogonal vector \(hX-gZ\) is a concrete nonzero example in the canonical \(V\)-corrector symmetry sector. A Gram lower bound using only \(C\) and \([\delta,C]\) therefore fails even there. Its generator defect is nonzero, so it does not contradict (1) or (2).

The endpoint-row argument, rather than absence of finite conserved charges or this first Gram test, is what controls the arbitrarily long correlated tails.
