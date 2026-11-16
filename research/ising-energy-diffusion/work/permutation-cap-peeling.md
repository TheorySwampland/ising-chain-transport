# Cap gauge and the obstruction to homogeneous peeling

Date: 2026-11-15. Status: exact finite-cap gauge identity and an explicit obstruction to orthogonal cap peeling. No exclusion for all finite cap widths is proved. No larger boundary-rank matrix is constructed.

## Result

The [complete endpoint equations](permutation-endpoint-closure.md) do not directly reduce to an ordinary finite Hamiltonian intertwiner. There are two explicit reasons.

* Identity padding and extension of the permutation bulk differ by a finite contact. Consequently a nonzero derivative cap can have zero infinite tail without being the zero cap tensor.
* The ordered-product channel is not invariant under the Liouvillian. Components outside that channel also feed back into it, so projecting a wider cap onto the solved channel does not produce a homogeneous smaller-cap equation.

Both statements below are exact. They identify terms that a future width-peeling proof must retain; they do not rule out a more elaborate reduction.

## Cap gauge identity

Use the orthonormal one-site operator basis $|s\rangle$, $s\in\{I,X,Y,Z\}$, and the normalized swap tensor

$$
V_s=\frac{\sigma_s}{2},\qquad A_s=\lambda V_s,
\qquad 0<|\lambda|<1.
$$

Let $\mathcal H_k=(\mathbb C^4)^{\otimes k}\otimes(\mathbb C^2)^*$ be the space of left cap tensors. The last factor is a row auxiliary index. Appending a bulk tensor maps a row $f$ to $\sum_s|s\rangle\otimes f\sigma_s/2$. Since $\sum_s\sigma_s\sigma_s^\dagger/4=I$, this is an isometry.

Define two isometries $E_I,E_V:\mathcal H_k\to\mathcal H_{k+1}$:

$$
E_IF=|I\rangle\otimes F,
\qquad
E_VF=F V,
\qquad
J_\lambda=E_I-\lambda E_V.
\tag{1}
$$

Here $E_I$ prepends an identity physical letter at the outside of the cap; $E_V$ appends a normalized bulk tensor at its inside.

Fix any finite right cap $R$ and let $\Psi(F)$ denote the translation-summed geometric tail

$$
\Psi(F)=\sum_{n\ge0}\lambda^n[ F V^n R].
\tag{2}
$$

The brackets mean the corresponding finite physical density modulo translation, with its scalar identity component omitted in the fluctuation Hilbert space. For fixed caps and $|\lambda|<1$, the series and its derivative converge: the finite tensor contraction is bounded, canonicalization costs at most a polynomial in span, and the geometric factor supplies the required weighted shell summability.

An identity at the outside of a translation-summed density is removable. Shifting the summation index also gives

$$
\Psi(E_IF)=\Psi(F),
\qquad
\lambda\Psi(E_VF)=\Psi(F)-[FR].
$$

Therefore

$$
\boxed{\Psi(J_\lambda F)=[FR].}
\tag{3}
$$

The right side is finite local. This is an exact cap-gauge current: its infinite tail vanishes, but its contact need not vanish. For example one can choose caps with $[FR]=XZ$.

Equation (3) matters when the desired answer is itself a finite source. Replacing a derivative cap $J_\lambda G$ by zero discards the contact $[GR]$. That contact cannot automatically be removed by adding a finite primitive: doing so would require it to belong to the finite-local derivative range, which is precisely false for the unresolved source combinations under discussion.

## Exact canonicalization

Let

$$
T_k=E_I^\dagger E_V:\mathcal H_k\to\mathcal H_k.
$$

This operator drops the first physical letter if it is $I$ and appends a normalized bulk tensor at the other end. After $k$ applications, only the two-dimensional auxiliary image of the all-identity initial cap can remain. On that image, one more application contributes $V_I=I/2$. Hence

$$
\boxed{T_k^{k+1}=\frac12T_k^k,\qquad
\operatorname{spec}(T_k)\subset\{0,1/2\}.}
\tag{4}
$$

For $k=0$, the same formula reads $T_0=I/2$. Thus for every $\lambda\ne2$,

$$
\boxed{
(I-\lambda T_k)^{-1}
=\sum_{j=0}^{k-1}\lambda^jT_k^j
+\frac{\lambda^k}{1-\lambda/2}T_k^k.}
\tag{5}
$$

The empty sum is understood at $k=0$. In the stable region, $\|T_k\|\le1$ also gives the width-independent bound $\|(I-\lambda T_k)^{-1}\|\le(1-|\lambda|)^{-1}$.

Since

$$
E_I^\dagger J_\lambda=I-\lambda T_k,
$$

every $F\in\mathcal H_{k+1}$ has a unique decomposition

$$
\boxed{
F=F_{\rm can}+J_\lambda G,
\quad
G=(I-\lambda T_k)^{-1}E_I^\dagger F,
\quad
E_I^\dagger F_{\rm can}=0.}
\tag{6}
$$

Thus the canonical cap has a nonidentity first physical letter, and

$$
\Psi(F)-\Psi(F_{\rm can})=[GR]
$$

is finite local. This is a complete decomposition of the finite left-cap tensor space into canonical caps and the displayed gauge subspace. There is an analogous decomposition at the right cap. Applying the construction to each term in a finite decomposition handles general two-sided boundary tables.

The distinction from width peeling is precise: (6) removes the outer identity component but retains a cap of the same width. The remaining canonical cap space still has dimension $3\cdot4^k\cdot2$. It is not forced into the image of a narrower cap followed by $V$.

The gauge map itself is injective throughout the stable region:

$$
\|J_\lambda F\|\ge(1-|\lambda|)\|F\|.
\tag{7}
$$

This does not force a gauge current to vanish in a finite-source equation. Its tensor norm is nonzero while its infinite physical tail is zero by (3). Transfer contraction therefore cannot replace the missing boundary equation by a positive norm argument.

## Explicit failure of orthogonal peeling

Let $\mathscr P_1$ be the closed Hilbert subspace whose coefficients at each span depend only on the first letter, last letter, interior length, and ordered interior Pauli product, as in the unrestricted-envelope theorem in the cited note. Let $P$ be its orthogonal projector, with arbitrary short-span components included.

For any real $0<r<1/2$, take the complex Hilbert vector

$$
x_r(W)=r^{|W|}\operatorname{tr}(\mathcal M(W)).
\tag{8}
$$

This lies in $\mathscr P_1$ and in every fixed generator graph domain by its exponential shell bound. At a fixed length $n\ge5$, consider

$$
W_1=ZXXI^{n-4}Z,
\qquad
W_0=ZI^{n-2}Z.
\tag{9}
$$

They have the same endpoints and the same ordered interior product $I$. Nevertheless, full local algebra gives

$$
\boxed{
x_r(\delta W_1)=4i\,r^{n-1}(1-r),
\qquad x_r(\delta W_0)=0.}
\tag{10}
$$

For $W_1$, the first inward $ZZ$ bond contracts the left endpoint and has ordered-product contribution $4i$ at span $n-1$. The bond between the second $X$ and the following identity has the opposite contribution $-4i$ at span $n$. The other bond contributions vanish. The onsite contributions sum to the trace of a commutator and vanish. For $W_0$, every bond commutes and the onsite trace contribution again vanishes. This proves (10), including the exterior terms, since both endpoints are $Z$.

By skew-adjointness the derivative coefficients are the negatives of (10). They cannot have the same endpoint/product representation, so

$$
(I-P)\delta x_r\ne0.
$$

Set $y=(I-P)\delta x_r$. Projection does not increase the shell norm, so $y\in D(\delta)$; its exponential tail remains a finite-width endpoint tail. Then

$$
\boxed{
Py=0,\qquad
\langle x_r,\delta y\rangle
=-\langle\delta x_r,y\rangle
=-\|y\|^2\ne0.}
\tag{11}
$$

Consequently $P\delta y\ne0$. The discarded cap component feeds back into the retained component. Orthogonal conditional expectation onto the solved one-letter channel therefore does not transform a wider-cap closure equation into a homogeneous one-letter closure equation.

This example is deliberately in the complex operator Hilbert space, the natural space for the matrix-pencil equations. It does not assert a new physical conserved vector or a primitive of the selected real sources.

## Relation to a genuine intertwiner

A genuine finite intertwiner would permit a short peeling proof. For open-chain Hamiltonians $H_n,H_m$, suppose

$$
H_nC-CH_m=\omega C,
\qquad Z_nC=CZ_m,
\qquad g\ne0.
\tag{12}
$$

Commuting the first equation with the terminal $Z$ relation gives $Y_nC=CY_m$; Pauli multiplication then gives the corresponding $X$ relation. Thus $C$ is identity on the terminal spin, tensor a shorter intertwiner. Separating the terminal identity and $Z$ coefficients repeats the argument. Equal chain lengths leave only a scalar identity, with $\omega=0$ unless $C=0$; unequal lengths leave an unmatched invertible $Z$ bond and force $C=0$.

The endpoint equations have not been shown to imply (12). Equations (3) and (6) explain a missing term that any such implication must address: a derivative can be a nonzero cap-gauge current whose surviving finite contact is the required source. Equation (11) independently rules out obtaining the homogeneous relation by ordinary orthogonal cap projection.

The exact pole at $\lambda=2$ in (5) is consistent with the exceptional formal value in the one-letter certificate. It does not prove that the full wider-cap Hamiltonian pencil has no other roots. The remaining problem is to control the canonical derivative and its gauge contacts jointly, or to prove an additional identity eliminating their feedback. No arbitrary-width injectivity or general no-Hilbert-tail theorem follows from the present gauge decomposition.
