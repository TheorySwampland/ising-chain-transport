# Product-bulk divergence obstruction

Date: 2026-11-15. Status: exact algebraic obstruction for the homogeneous local-divergence MPO ansatz. This note does not exclude arbitrary finite-bond matrix-product primitives, Hilbert inverses, or quasilocal inverses.

## Setting

Use

$$
H=\sum_j\bigl(Z_jZ_{j+1}+gX_j+hZ_j\bigr),
\qquad \delta=i[H,\,\cdot\,],
\qquad g=\frac75,\quad h=\frac{1809}{2000}.
$$

The split two-site density is

$$
k=Z\otimes Z+\frac g2(X\otimes I+I\otimes X)
+\frac h2(Z\otimes I+I\otimes Z).
\tag{1}
$$

For auxiliary matrices $A_s,B_s\in M_D(\mathbb C)$, with $s\in\{I,X,Y,Z\}$, define

$$
\mathbb A=\sum_s s\otimes A_s,
\qquad \mathbb B=\sum_s s\otimes B_s.
$$

A standard sufficient mechanism for cancellation of every interior commutator is the physical two-site identity

$$
\boxed{
i[k,\mathbb A_1\mathbb A_2]
=\mathbb B_1\mathbb A_2-\mathbb A_1\mathbb B_2.}
\tag{2}
$$

Auxiliary factors remain in their written order. In a product of $n$ physical-site tensors, the sum of (2) telescopes to the two endpoint insertions $\mathbb B_1\mathbb A_2\cdots\mathbb A_n-\mathbb A_1\cdots\mathbb A_{n-1}\mathbb B_n$. Matching those endpoint terms, the missing half-onsite fields at each finite endpoint, and the exterior $ZZ$ bonds is a separate requirement. In particular (2) is only a bulk condition for a primitive of $p_1=XIZ-ZIX$ or $p_2=XZZ-ZZX$; this note constructs neither endpoint matching nor a primitive.

## Scalar bulk

For $D=1$, write

$$
T=tI+xX+yY+zZ,
\qquad K=b_I I+b_X X+b_Y Y+b_Z Z.
$$

The left side of

$$
i[k,T\otimes T]=K\otimes T-T\otimes K
\tag{3}
$$

is symmetric under exchange of the physical sites. The right side is antisymmetric. Consequently both sides vanish. At $g,h\ne0$, the first vanishing condition forces

$$
\boxed{T=tI.}
\tag{4}
$$

Here is the full calculation, valid also for complex coefficients. Put

$$
V=i[gX+hZ,T]
=2hyX+2(gz-hx)Y-2gyZ,
$$

$$
P=tZ+zI,\qquad Q=xY-yX.
$$

Since $ZT=P+iQ$ and $TZ=P-iQ$,

$$
i[k,T\otimes T]
=\frac12(V\otimes T+T\otimes V)
-2(P\otimes Q+Q\otimes P).
\tag{5}
$$

Its $IZ$, $XX$, and $ZZ$ coefficients imply respectively

$$
ty=0,\qquad xy=0,\qquad zy=0.
$$

If $y\ne0$, these force $t=x=z=0$, but the $XY$ coefficient of (5) is then $hy^2\ne0$. Thus $y=0$. Write $d=gz-hx$. The $XY$, $IY$, and $YZ$ coefficients now give

$$
xd=0,\qquad td=2zx,\qquad zd=2tx.
\tag{6}
$$

If $x\ne0$, the first equation gives $d=0$, the second gives $z=0$, and then $d=-hx\ne0$, a contradiction. Therefore $x=0$, and the third equation gives $gz^2=0$, hence $z=0$. This proves (4).

In particular, replacing a single Pauli-letter bulk by a general local product $T^{\otimes n}$ does not repair closure through (3), even though expansion of that product retains arbitrary internal $Y$ insertions. The obstruction uses the full onsite and Ising-bond action; it is not the previously excluded scalar $XZ^nX$ endpoint recurrence.

## Commuting auxiliary tensor

A stronger consequence concerns a finite-dimensional auxiliary tensor whose four $A_s$ commute. No commutativity assumption is needed for the $B_s$.

**Claim.** If commuting $A_s$ satisfy (2), every joint eigenvalue has the form $(\lambda,0,0,0)$. Hence the three nonidentity matrices $A_X,A_Y,A_Z$ are simultaneously strictly upper triangular in a common triangular basis. Every generated word with at least $D$ nonidentity Pauli letters has zero matrix coefficient. If the $A_s$ are simultaneously diagonalizable, then $A_X=A_Y=A_Z=0$.

To prove the claim, write

$$
i[k,\mathbb A_1\mathbb A_2]
=\sum_{s,t}s\otimes t\otimes F_{st}(A).
$$

Commutativity of the $A_s$ makes $\mathbb A_1\mathbb A_2$ reflection symmetric, so $F_{st}=F_{ts}$. Equation (2) and its reflected version give

$$
2F_{st}(A)=[B_s,A_t]+[B_t,A_s].
\tag{7}
$$

Let $P_\alpha$ be the projector onto a common generalized-eigenspace block of the commuting family. Such a projector can be obtained as a polynomial in that family, so it commutes with every $A_s$. Cyclicity of the finite-dimensional trace gives

$$
\operatorname{tr}\bigl(P_\alpha F_{st}(A)\bigr)=0.
\tag{8}
$$

On a block of dimension $d_\alpha$, simultaneous triangularization gives each $A_s$ constant diagonal $a_s^{(\alpha)}$. Each $F_{st}$ is a quadratic polynomial in the commuting $A_s$, whence

$$
\operatorname{tr}\bigl(P_\alpha F_{st}(A)\bigr)
=d_\alpha F_{st}\bigl(a^{(\alpha)}\bigr).
\tag{9}
$$

The scalar physical tensor $T_\alpha=\sum_s a_s^{(\alpha)}s$ therefore obeys $i[k,T_\alpha\otimes T_\alpha]=0$. The scalar proof gives $a_X^{(\alpha)}=a_Y^{(\alpha)}=a_Z^{(\alpha)}=0$ in every block.

The strictly upper triangular conclusion follows by simultaneous triangularization of the original commuting family. Each nonidentity matrix strictly raises the auxiliary index, while $A_I$ cannot lower it. Thus any product containing $D$ nonidentity factors vanishes, regardless of the number of intervening identity factors. This proves the word-weight bound.

The trace argument matters: simply examining diagonal entries after triangularizing the $A_s$ would be invalid when the $B_s$ are arbitrary, because lower entries of a $B_s$ can contribute to those diagonal entries.

## Consequence and limitation

A finite direct sum of homogeneous product bulks is represented by diagonal $A_s$. Under the local identity (2), it has no nonidentity bulk content. Mixing its endpoint coefficients or allowing nondiagonal divergence tensors $B_s$ cannot change that conclusion.

A commuting but nonsemisimple auxiliary family retains a precise loophole: nilpotent $A_X,A_Y,A_Z$ can generate strings with arbitrarily long identity gaps but at most $D-1$ nonidentity letters. The argument does not exclude a primitive in this bounded-weight class. It also does not exclude a finite sum of product expressions whose cancellation occurs only after boundary contraction and cannot be represented by (2).

Accordingly, an MPO construction with genuinely arbitrary-weight coupled-string tails and the bulk mechanism (2) needs noncommuting auxiliary propagation. This is a concrete algebraic closure requirement at the actual couplings. No transfer-matrix contraction, endpoint source matching, infinite-domain cancellation, or Hilbert-norm bound has been established here.

## Hilbert tail certificate for a future candidate

For a noncommuting candidate, bulk closure alone would not establish an inverse. A separate finite-dimensional transfer condition can certify the Hilbert and generator-domain requirements after endpoint matching has been proved.

Suppose the coefficient of a canonical word of span $n$ is

$$
b_{s_1\cdots s_n}=l^\dagger A_{s_1}\cdots A_{s_n}r,
\qquad s_1,s_n\ne I,
$$

where each intermediate letter is unrestricted. Canonical words, with identity letters excluded at the two endpoints, form the orthonormal Pauli-string basis of the fluctuation Hilbert space. Define

$$
\mathcal T=\sum_{s\in\{I,X,Y,Z\}}A_s\otimes\overline{A_s},
\qquad
\mathcal T_E=\sum_{s\in\{X,Y,Z\}}A_s\otimes\overline{A_s}.
$$

The squared norm in shell $n\ge2$ is exactly

$$
S_n=(l^\dagger\otimes l^{\mathsf T})
\mathcal T_E\mathcal T^{n-2}\mathcal T_E
(r\otimes\overline r).
\tag{10}
$$

For $n=1$, replace the middle three factors by $\mathcal T_E$. Thus a sufficient certificate is $\rho(\mathcal T)<1$, or more sharply spectral radius less than one on the sector reached from $\mathcal T_E(r\otimes\overline r)$ after quotienting the subspace unobservable by $(l^\dagger\otimes l^{\mathsf T})\mathcal T_E$. A coarse induced-norm bound $\|\mathcal T\|<1$ is also sufficient. In finite dimension, any of these strict stability conditions gives

$$
S_n\le C\theta^n
\quad\text{for some }\theta<1,
\qquad
\sum_n(n+1)^2S_n<\infty.
\tag{11}
$$

The weighted condition is sufficient for the generator domain. Indeed, a span-$n$ Pauli word has nonzero commutators only with its $n$ onsite terms and $n+1$ touching bonds, so its absolute coefficient-column sum is at most

$$
2n(|g|+|h|)+2(n+1).
$$

Skew-adjointness gives the same estimate for a row of its own span. Since $\delta$ changes span by at most one, a Schur bound yields, for the projection $P_n$ onto shell $n$,

$$
\|\delta P_n b\|
\le 2\bigl[(|g|+|h|+1)(n+1)+1\bigr]\,\|P_n b\|.
\tag{12}
$$

At each output shell only three input shells can contribute. Consequently (11) makes the finite truncations converge in the graph norm of $\delta$. A fully verified coefficient identity then passes to the Hilbert-space equation without discarding an infinite boundary term.

For the physical normalized source, if endpoint matching gives $\delta b_i=p_i$, the corresponding $L_0$ primitive is $i b_i/\sqrt2$ because $\delta=iL_0$. Both sources require their own matched columns. A successful certificate must therefore include bulk cancellation, every finite endpoint and exterior term, the target normalization, and transfer stability. No matrices meeting these requirements for $p_1$ or $p_2$ are provided in this note.

The [scaled permutation construction](permutation-bulk-source.md) supplies an explicit noncommuting solution of the bulk identity with strictly stable norm transfer. Its uniform auxiliary boundary contraction still cannot match a finite source. Thus the bulk algebra and transfer conditions themselves are achievable; the remaining boundary equations are substantive.
