# An observable bath with a nonvanishing contact correction

Date: 2026-11-15. Status: a fixed bounded-operator extension of [atomless-bath-comparison.md](atomless-bath-comparison.md). It adds joint observability by the zero-momentum generator and the momentum vertex, while preserving the earlier nonzero contact correction. The construction is not the Ising generator.

## Result

The atomless comparison can also satisfy a compact-remainder joint estimate

\[
\boxed{\|w\|\le \tfrac12\|L_0w\|+2\|Cw\|+\|P_{\rm fin}w\|,}
\tag{1}
\]

with \(P_{\rm fin}\) finite rank. Its full zero-momentum kernel is still the single energy direction \(q\), and \(Cq=-j\ne0\). Consequently there is also a finite constant \(K\) such that

\[
\boxed{\|w\|\le K(\|L_0w\|+\|Cw\|).}
\tag{2}
\]

In particular there is no normalized joint Weyl sequence with both generator and vertex actions tending to zero, including a weakly null one.

Nevertheless, on \(\eta=s^2z\), the physical finite contact retains the nonzero current-response correction

\[
\boxed{
\Delta m\longrightarrow
-\frac{(J_f^2\pi/8)\Omega^2}{z(z^2+\Omega^2)},
\qquad \Omega^2=g^2\pi^2/8.}
\tag{3}
\]

All source, current, symmetry, continuity, and vertex-norm properties of the earlier atomless comparison remain valid. Joint observability therefore does not by itself supply the selected propagation estimate needed for dressed stability.

## Gapped observation channel

Let \(\mathcal H_{\rm s}\) be the continuum Hilbert space of the earlier comparison, before its finite density block is added. It includes the independent current continuum. Let

\[
P=\operatorname{proj}\operatorname{span}\{U,V,j\},
\qquad Q=I-P.
\]

The three vectors are mutually orthogonal and have definite reflection and linear \(Y\) parities. Their coefficient functions are real. Hence \(P,Q\) commute with these two parities and coefficient conjugation.

Introduce two isometric copies of \(\mathcal H_{\rm s}\), called \(\mathcal H_1,\mathcal H_2\). If an original coordinate has parity \((R,Y)\), give its first copy parity \((-R,-Y)\), and its second copy parity \((-R,Y)\). Write \(E:\mathcal H_{\rm s}\to\mathcal H_1\) for the real copy isometry and let \(\Lambda\) multiply both copies by \(2+x\). The fast generator is

\[
L_{\rm f}=
\begin{pmatrix}0&-i\Lambda\\i\Lambda&0\end{pmatrix},
\qquad 2I\preceq\Lambda\preceq3I.
\tag{4}
\]

It is purely imaginary, reverses \(Y\) parity, preserves reflection, and has only absolutely continuous frequencies \(\pm(2+x)\). Define

\[
A=\tfrac12 EQ,\qquad
C_{\rm aux}=
\begin{pmatrix}
0&A^\dagger&0\\
A&0&0\\
0&0&0
\end{pmatrix}
\quad\text{on }\mathcal H_{\rm s}\oplus\mathcal H_1\oplus\mathcal H_2.
\tag{5}
\]

This vertex is real symmetric, reverses both parities, has norm \(1/2\), and annihilates \(U,V,j\) exactly. The zero-momentum generator is the old slow generator direct-summed with (4); the physical deformation adds \(sC_{\rm aux}\).

The original remainder \(C_*\) annihilates the same three vectors and has norm \(\sqrt2\). Thus

\[
\|C_*+C_{\rm aux}\|\le\sqrt2+\tfrac12.
\]

The contact \(C_b\) acts on \(\operatorname{span}\{U,V\}\), and the density edge acts on \(\operatorname{span}\{e,j\}\). These vertex subspaces are orthogonal to the remainder subspace. After adding the prescribed density block,

\[
\|C\|\le
\max\{\sqrt2+\tfrac12,g,\sqrt2g\}<2g
\]

at \(g=7/5\). The cosine vertex is unchanged. The new fast copies introduce no zero mode; the complete kernel remains \(\mathbb Cq\). The initial source and current measures are unchanged because the copies decouple at \(s=0\).

For a second source column, include that finite source pair in \(P\). This leaves every argument unchanged. Optional finite gapped source blocks are included in the finite remainder in (1).

## Joint observation estimate

First omit the density block and write \(w=(v,f_1,f_2)\). Orthogonality of the zero-momentum blocks and the fast gap imply

\[
\|(f_1,f_2)\|\le\tfrac12\|L_0w\|.
\tag{6}
\]

The first fast component of \(Cw\) is exactly \(Av\); neither the old vertex nor the finite contact contributes there. Therefore

\[
\|Qv\|=2\|Av\|\le2\|Cw\|.
\tag{7}
\]

Combining the mutually orthogonal slow and fast components gives

\[
\|w\|\le\tfrac12\|L_0w\|+2\|Cw\|+\|Pv\|.
\tag{8}
\]

In this continuum construction the finite remainder can be removed explicitly. The old slow generator has norm at most one, and its restriction to \(\operatorname{span}\{U,V,j\}\) has smallest singular value at least \(1/\sqrt3\). Indeed its three images are orthogonal, with

\[
\|L_0U\|^2=\|L_0V\|^2=\tfrac13,
\]

\[
\frac{\|L_0j\|^2}{\|j\|^2}
=\frac{J_f^2/4+J_c^2/3}{J_f^2/2+J_c^2}
\ge\tfrac13.
\]

It follows that

\[
\|Pv\|\le\sqrt3\bigl(\|L_0w\|+2\|Cw\|\bigr),
\]

and hence

\[
\boxed{
\|w\|\le(\sqrt3+\tfrac12)\|L_0w\|
+(2+2\sqrt3)\|Cw\|.}
\tag{9}
\]

After adding the finite density block, (6)–(7) are unchanged. Include that block in \(P_{\rm fin}\) to obtain (1). To prove (2), suppose normalized \(w_n\) had \(L_0w_n,Cw_n\to0\). A subsequence of \(P_{\rm fin}w_n\) converges. Applying (1) to differences makes this subsequence Cauchy in the full Hilbert norm. Its limit \(w\) has norm one and satisfies \(L_0w=Cw=0\), since the operators are bounded. But \(\ker L_0=\mathbb Cq\) and \(Cq=-j\ne0\), a contradiction. This also proves (2) without needing an explicit constant after the density embedding.

For the density frequency chosen as one, an explicit full-space constant is also available. Write its component as $a e+b b_d+c y_d$, put $B=g^2+h^2$ and $\chi=1+B$, and use the projection of $Cw$ onto the old current direction. The entire remainder annihilates $j$, so this projection is exactly $-a j$, giving $|a|\le\|Cw\|/\|j\|$. The density-generator norm squared is $|b-\sqrt B a|^2+\chi|c|^2$. Therefore its density component has norm at most $\|L_0w\|+\sqrt\chi\|Cw\|/\|j\|$. Combining this with the slow/fast estimate (9) gives

$$
\boxed{
\|w\|\le(\sqrt3+3/2)\|L_0w\|
+\left(2+2\sqrt3+\frac{\sqrt\chi}{\sqrt2g}\right)\|Cw\|.}
$$

This explicit version is for the displayed active source pair and density block; optional finite second-source blocks can be treated separately. It shows quantitatively that the contact effect persists despite joint coercivity, without relying only on a compactness contradiction.

## Exact elimination of the fast pair

Let \(K(k)\) be either old physical bath, with or without \(C_b\), including the moving energy projection and cosine term. Extend \(A\) by zero on the density block. Since \(AE_k=0\), compression onto the moving bath leaves the auxiliary coupling unchanged.

For a source in the old bath, Schur elimination of (4) gives the exact slow resolvent

\[
S=\left[\eta-iK(k)+\eta B_s(\eta)\right]^{-1},
\]

\[
\boxed{
B_s(\eta)=s^2A^\dagger(\eta^2+\Lambda^2)^{-1}A,
\qquad 0\preceq B_s(\eta)\preceq \frac{s^2}{16}I.}
\tag{10}
\]

The eliminated pair adds positive damping proportional to \(\eta s^2\), rather than a frequency shift of order \(s^2\). This distinction is essential on the diffusive path.

Put \(R=(\eta-iK(k))^{-1}\), \(b=s^2/16\), and for an old-bath vector \(f\) define

\[
m_{\rm old}(f)=\operatorname{Re}\langle f,Rf\rangle,\qquad
m_{\rm new}(f)=\operatorname{Re}\langle f,Sf\rangle.
\]

The energy identities are

\[
m_{\rm old}(f)=\eta\|Rf\|^2=\eta\|R^\dagger f\|^2,
\]

\[
m_{\rm new}(f)
=\eta\langle Sf,(I+B_s)Sf\rangle
\ge\eta\|Sf\|^2.
\tag{11}
\]

Using \(S-R=-R\eta B_sS\) gives the source and cross-source bounds

\[
\boxed{
|\langle f,(S-R)g\rangle|
\le b\sqrt{m_{\rm old}(f)m_{\rm new}(g)},}
\tag{12}
\]

\[
\boxed{
|m_{\rm new}(f)-m_{\rm old}(f)|
\le b\sqrt{m_{\rm old}(f)m_{\rm new}(f)}.}
\tag{13}
\]

Thus positive diagonal responses differ by a relative factor \(1+O(s^2)\), uniformly in \(\eta>0\). For example, dividing by \(m_{\rm old}>0\) and writing \(r=\sqrt{m_{\rm new}/m_{\rm old}}\) gives \(|r^2-1|\le br\).

## Preserved contact limit

Apply (13) separately to the old baseline and old contact-restored physical current responses. Both are bounded on \(\eta=s^2z\), uniformly for \(z\) in compact positive intervals, by the preceding comparison. Their new counterparts therefore have the same limits. Subtracting proves (3) directly; no source-only estimate is substituted for the current comparison.

The individual source asymptotics also persist. Since the old \(P,Q\) are \(O(s^{-1})\), (13) gives errors \(O(s)\). For the current-output form, (12) gives an error \(O(s^{3/2})\), because its two diagonal responses have orders \(s^{-1}\) and one. Consequently all previous limits of \(sP,sQ,\sqrt{s}\beta\), and \(m_*\) remain unchanged.

The moving density still obeys \(\|E_k\|^2=1+(g^2+h^2)\cos^2(k/2)\) and \(L_kE_k=-sj\), since the auxiliary vertex annihilates its entire density block. Both source maps are still annihilated by the remainder. The physical memory correction is (3) divided by \(\chi=1+g^2+h^2\).

The selected little-\(o\) condition remains false. The original canonical \(U,V\) correctors are orthogonal to \(\operatorname{span}\{U,V,j\}\). Their new auxiliary images have squared norm one quarter of their primitive squared norm and are orthogonal to the old slow vertex images. Therefore

\[
\epsilon\|C_{\rm rem}A_\epsilon^U\|^2,\quad
\epsilon\|C_{\rm rem}A_\epsilon^V\|^2
\longrightarrow \frac{\pi}{4}+\frac14\frac{\pi}{4}
=\frac{5\pi}{16}.
\tag{14}
\]

There is no conflict with joint observability: that property prevents simultaneous small generator and vertex actions. It does not force the endpoint action on the normalized source correctors to vanish.

The [output-return criterion](output-return-stability.md) also identifies which part remains problematic. At $\eta=\epsilon^2z$, the new endpoint image of the output corrector is the orthogonal sum of the old slow image and $A a_\eta^V$. Its return cost is therefore the atomless comparison's old return plus

$$
\mathcal R_{\rm fast}
=\frac{\epsilon^2}{4}\int_0^1
\frac{x^2}{(\eta^2+x^2)^2}
\frac{dx}{\epsilon^2+(2+x)^2}
\longrightarrow\frac{\pi}{64z}.
$$

Here $Qa_\eta^V=a_\eta^V$ by the source parities. The limit follows by $x=\eta u$ and dominated convergence. The old slow contribution still satisfies $\eta\mathcal R_{\rm slow}\to\pi/4$. Thus the added observation costs only bounded return while enforcing joint coercivity; it does not remove the divergent return through the slow continuum. A differently selected bounded joint cost is also excluded by the nonzero contact correction and the relative-stability theorem.

## Scope

This comparison has a unique conserved density, no additional zero-frequency atom, bounded atomless source responses, a positive initial current response, exact source annihilation, all stated balanced structural identities, and joint observability, yet retains a nonzero short-contact memory correction. The Pauli-word structure of the actual Ising chain is not reproduced. A proof of its dressed stability must use more than this collection of qualitative properties.

The extension uses only exact block elimination and energy inequalities. No numerical calculation or previous certificate was rerun.
