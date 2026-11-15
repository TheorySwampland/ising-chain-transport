# Slow vector in the balanced descendant sector

Date: 2026-11-15. Status: an unconditional construction for the actual Ising fluctuation generator. No assumption about diffusion, a spectral density, or the current atom is used.

## Result

Let $L=L_0$ be the self-adjoint zero-momentum generator, let $\mathscr R$ reverse anchored Pauli words, and let $S$ multiply a word by $(-1)^{\#Y}$. Write

$$
\mathsf T_L|Yw\rangle=-2g|Zw\rangle,
\qquad
\mathsf T_L|Zw\rangle=-2g|Yw\rangle,
\qquad
\mathsf T_L|Xw\rangle=0,
$$

$$
\mathsf T_R=\mathscr R\mathsf T_L\mathscr R,
\qquad
C=\frac{\mathsf T_L-\mathsf T_R}{2}.
\tag{1}
$$

Thus $C$ is precisely the reflection-changing vertex $\mathsf T_-$ in [the balanced gauge](balanced-descendant.md). There are normalized, finite Pauli-word vectors $v_n$ satisfying

$$
Sv_n=-v_n,\qquad \mathscr Rv_n=v_n,\qquad
v_n\rightharpoonup0,\qquad \|Lv_n\|\longrightarrow0,
$$

$$
\boxed{\|Cv_n\|^2\ge c_*^2,
\qquad c_*^2=\frac{g^2(1+h^2)}{\chi}>0,
\qquad \chi=1+g^2+h^2.}
\tag{2}
$$

The vectors can be chosen Hermitian. Their odd-$Y$, even-reflection symmetry is exactly that of the remaining balanced descendant. In particular, removing the earlier even-$Y$ energy-product packets does not create a spectral gap in this sector.

Let $P_{+,-}$ project onto the even-$Y$, odd-reflection subspace containing a symmetric-current first corrector. For every $\eta>0$,

$$
\boxed{
\left\|P_{+,-}C\frac{\eta}{\eta^2+L^2}CP_{+,-}\right\|
\ge\frac{c_*^2}{\eta}.}
\tag{3}
$$

This excludes a uniform operator bound for the balanced channel, even after imposing the correct input and output symmetries. It does **not** exclude the source-specific condition $\eta m_{Ca_\eta}(\rho)\le C_-$ for a selected critical-corrector family. It does not determine $P_0j$.

## Finite spectral packet

The anchored Pauli words form an orthonormal basis. Finite linear combinations are a graph core for $L$. One elementary justification is the support-growth estimate

$$
L\mathcal H_{\le r}\subset\mathcal H_{\le r+1},
\qquad
\|L|_{\mathcal H_{\le r}}\|
\le2(1+|g|+|h|)r+4.
\tag{4}
$$

For the norm bound, use the commutator with the open-chain Hamiltonian on $r$ sites, whose norm is at most $2[(r-1)+(|g|+|h|)r]$. Its first-identity output branch has norm at most $2$ and is reanchored separately. Each exterior bond contributes norm at most $2$. This counts the branch that could otherwise merge with an already anchored output. It gives (4), including smaller spans. Iteration bounds $\|L^na\|$ by $K^n(r+n)!/r!$ times $\|a\|$, for a fixed $K$, so every finite word vector is analytic for sufficiently small time. Their dense span is therefore a core for the generator.

Let $D$ denote coefficient conjugation, which represents Hermitian adjoint on this Pauli basis. The exact symmetries are

$$
SL=-LS,\qquad DL=-LD,\qquad
\mathcal K=SD,\quad \mathcal KL=L\mathcal K.
\tag{5}
$$

Here $S$ is linear, while $D$ and $\mathcal K$ are antiunitary. The latter is physical matrix conjugation. These relations hold on the core and extend to the self-adjoint generator.

Choose any fixed $\omega>0$ in the spectrum of $L$. Such a point exists: for $j_0=YZ-ZY$,

$$
iLj_0=2h(XZ-ZX)\ne0,
$$

and (5) makes the spectrum symmetric about zero. The approximate-eigenvector criterion for a self-adjoint operator and the finite-word core supply normalized finite vectors $u_n$ with

$$
\|(L-\omega)u_n\|\le\varepsilon_n\longrightarrow0,
\qquad \mathcal Ku_n=u_n.
\tag{6}
$$

To impose the last equality, split an approximate eigenvector into its $\mathcal K$-real and $\mathcal K$-imaginary parts. Their squared norms add to the original squared norm, and their squared residuals do likewise. At least one nonzero part has no larger relative residual. Both parts retain finite support. No absolutely continuous spectral component is required.

Set $\bar u_n=Du_n=Su_n$. Then $\bar u_n$ is normalized and

$$
\|(L+\omega)\bar u_n\|\le\varepsilon_n,
\qquad
c_n=\langle u_n,\bar u_n\rangle\in\mathbb R,
\qquad |c_n|\le\frac{\varepsilon_n}{\omega}.
\tag{7}
$$

The last estimate follows by inserting $Lu_n=\omega u_n+e_n$ into self-adjointness and $LS=-SL$: $2\omega\langle u_n,Su_n\rangle=-\langle e_n,Su_n\rangle-\langle u_n,Se_n\rangle$.

Discard finitely many terms so that $|c_n|\le1/2$. In a tensor product of two copies of the anchored-word space define

$$
z_n=\frac{i(u_n\otimes\bar u_n-\bar u_n\otimes u_n)}
{\sqrt{2(1-c_n^2)}}.
\tag{8}
$$

It has norm one. It is fixed by $D\otimes D$ and is odd under $S\otimes S$. The opposite frequencies cancel, leaving

$$
\|(L\otimes I+I\otimes L)z_n\|
\le\frac{4\varepsilon_n}{\sqrt{2(1-c_n^2)}}
\le4\varepsilon_n.
\tag{9}
$$

This is a spectral packet identity, not an assumption of independent propagation for a finite time interval.

## Exact separated embedding

The tensor product can be embedded almost intertwiningly into the physical zero-momentum space, with a fully controlled error. This step avoids any hypothesis connecting the support of $u_n$ to $\varepsilon_n$.

For anchored words $a,b,c$ of span at most $\ell$, define

$$
\mathcal I_f(a\otimes b\otimes c)
=\sum_{r,s}f(r,s)\,a_0b_rc_{r+s}.
\tag{10}
$$

Choose the two gap windows so that all intercluster identity runs are longer than $\ell+1$, including after a one-site extension or contraction. The internal words have no identity run this long. Therefore the two long gaps uniquely recover the three words and their anchor separations. Distinct tensor coordinates and distinct $(r,s)$ give distinct anchored words. In particular,

$$
\|\mathcal I_f(F)\|=\|f\|_2\|F\|
\tag{11}
$$

for every tensor $F$ in this finite domain. The same statement holds for the enlarged domain of spans at most $\ell+1$ used after one commutator.

Only the left boundary extension and contraction of a cluster change its canonical anchor. In the notation of [the boundary algebra](boundary-descendant.md), these are $B$ and $B^\dagger$, both of norm $2$. Let

$$
e_1=(1,0),\qquad e_2=(-1,1),\qquad e_3=(0,-1),
\qquad (S_ef)(r,s)=f((r,s)-e).
$$

For example, extending the first cluster to the left shifts its own anchor by $-1$; reanchoring the entire product changes $(r,s)$ to $(r+1,s)$. Extending the middle cluster changes the two gaps by $(-1,+1)$. Extending the last cluster changes them by $(0,-1)$. Contractions reverse these changes. Since no Ising bond crosses a separating gap, the Leibniz rule gives the exact identity

$$
\begin{aligned}
L\mathcal I_f(F)-\mathcal I_f((L^{(1)}+L^{(2)}+L^{(3)})F)
=\sum_{a=1}^3\big[&\mathcal I_{(S_{e_a}-I)f}(B^{(a)}F)\\
&+\mathcal I_{(S_{-e_a}-I)f}((B^\dagger)^{(a)}F)\big].
\end{aligned}
\tag{12}
$$

All embeddings on the right have the same uniquely identifiable cuts. Thus, for $\|F\|=1$,

$$
\|L\mathcal I_f(F)-\mathcal I_f((L^{(1)}+L^{(2)}+L^{(3)})F)\|
\le4\sum_{a=1}^3\|(S_{e_a}-I)f\|_2.
\tag{13}
$$

Take a normalized sine window

$$
f_W(m)=\sqrt{\frac2{W+1}}\sin\frac{\pi m}{W+1}
\quad(1\le m\le W),
$$

extended by zero elsewhere, and set

$$
f(r,s)=f_W(r-R)f_W(s-4R),
\qquad R=10(W+\ell+2).
\tag{14}
$$

Its norm is one. Each coordinate shift has defect $d_W=2\sin[\pi/(2(W+1))]\le\pi/(W+1)$, and the diagonal shift in $e_2$ has defect at most $2d_W$. Hence (13) is at most

$$
16d_W\le\frac{16\pi}{W+1}.
\tag{15}
$$

The estimate only uses instantaneous locality and the exact anchor shifts. It does not assert tensor-product propagation for arbitrary times.

## Energy marker and endpoint coupling

Use the conserved zero-momentum energy vector

$$
\widehat q=\frac{ZZ+gX+hZ}{\sqrt\chi},
\qquad L\widehat q=0,
\qquad \|\widehat q\|=1.
$$

Choose $\ell_n$ to cover $u_n,\bar u_n,\widehat q$ and their one-step commutators. Let $W_n\to\infty$, choose (14), and put

$$
A_n=\mathcal I_{f_n}(\widehat q\otimes z_n).
$$

Equations (9), (11), and (15) prove

$$
\|A_n\|=1,\qquad SA_n=-A_n,
\qquad
\|LA_n\|\le4\varepsilon_n+\frac{16\pi}{W_n+1}.
\tag{16}
$$

The energy marker serves a second purpose. Directly from (1),

$$
\mathsf T_L\widehat q=-\frac{2g}{\sqrt\chi}(YZ+hY),
\qquad
\langle\widehat q,\mathsf T_L\widehat q\rangle=0,
\qquad
\|\mathsf T_L\widehat q\|^2=\frac{4g^2(1+h^2)}\chi.
\tag{17}
$$

On $A_n$, the left endpoint action affects only this marker, whereas the right endpoint action affects only the last tensor factor in $z_n$. The isometry (11) and the zero inner product in (17) give exact orthogonality:

$$
\langle\mathsf T_LA_n,\mathsf T_RA_n\rangle=0.
$$

Consequently

$$
\|CA_n\|^2
=\frac{\|\mathsf T_LA_n\|^2+\|\mathsf T_RA_n\|^2}{4}
\ge\frac{g^2(1+h^2)}\chi=c_*^2.
\tag{18}
$$

This argument does not require any information about the endpoint coefficients of the approximate spectral packets.

## Reflection and weak convergence

Reflection reverses the order of the three clusters. If their spans are $\ell_1,\ell_2,\ell_3$, it changes the two anchor gaps by

$$
(r,s)\longmapsto(s+\ell_3-\ell_2,\ r+\ell_2-\ell_1).
\tag{19}
$$

Every word in $A_n$ has its first gap near $R_n$ and its second near $4R_n$. In $\mathscr RA_n$ those windows are exchanged, with shifts bounded by $\ell_n$. The choice (14) makes their supports disjoint in the anchored-word basis. Endpoint flips preserve all spans and gaps, so the same disjointness holds between $CA_n$ and $C\mathscr RA_n$. Since $\mathscr RC=-C\mathscr R$, the vector

$$
v_n=\frac{A_n+\mathscr RA_n}{\sqrt2}
\tag{20}
$$

is normalized, Hermitian, odd in $Y$, and reflection even, and

$$
\|Lv_n\|\le\sqrt2\left(4\varepsilon_n+\frac{16\pi}{W_n+1}\right),
\qquad
\|Cv_n\|^2=\|CA_n\|^2\ge c_*^2.
\tag{21}
$$

Every word in (20) has span tending to infinity, because its gap windows do. Hence $v_n$ is eventually orthogonal to each fixed finite-word vector and converges weakly to zero. This proves (2). The minus sign in (20) would give a reflection-odd sequence with the same estimates, but the plus sign is the sector needed for the balanced descendant.

The odd-$Y$ subspace is not invariant under $L$: $L$ changes $Y$ parity. Accordingly (2) is a Weyl sequence whose vectors have a prescribed parity, not a claimed self-adjoint restriction of $L$ to that parity. The symmetric Abel kernel and $L^2$ do preserve it. Reflection commutes with $L$, so zero does belong to the essential spectrum of the reflection-even restriction, and to the corresponding odd-$Y$ block of $L^2$.

## Operator consequence and limitation

Set $w_n=Cv_n/\|Cv_n\|$. Since $C$ changes both reflection and $Y$ parity, $P_{+,-}w_n=w_n$. For any $v$ in the form domain of $L^2$ and any $f$, weighted Cauchy–Schwarz gives

$$
\left\langle f,\frac{\eta}{\eta^2+L^2}f\right\rangle
\ge\frac{|\langle f,v\rangle|^2}
{\eta\|v\|^2+\eta^{-1}\|Lv\|^2}.
$$

Apply this with $f=Cw_n$ and $v=v_n$. Self-adjointness of $C$ makes $\langle Cw_n,v_n\rangle=\|Cv_n\|$, so

$$
\left\langle w_n,C\frac{\eta}{\eta^2+L^2}Cw_n\right\rangle
\ge\frac{c_*^2}{\eta+\eta^{-1}\|Lv_n\|^2}.
\tag{22}
$$

Take $n\to\infty$ at fixed $\eta$ to obtain (3). The opposite bound is at most $\|C\|^2/\eta=4g^2/\eta$, so this uniform channel has a genuine inverse-frequency divergence in order of magnitude. A relative estimate $\|Cv\|\le K\|Lv\|$ on the odd-$Y$, even-reflection domain is also impossible.

The construction does not produce a critical corrector for the local current. Its input $w_n$ escapes to large span and need not satisfy any small-residual relation with $j$. It therefore does not contradict a bound on $\eta m_{Ca_\eta}(\rho)$ that exploits the selected family's first-corrector equation, nor its weaker wedge version. In particular, multiplying (3) by the unrelated corrector parameter $\eta$ cannot by itself test that two-parameter estimate.

Finally, the Weyl sequence does not distinguish a zero-frequency continuous spectrum from an infinite invariant subspace. All fixed local form factors vanish as its support escapes, and the actual current has the opposite reflection parity from $v_n$. Nothing here proves or disproves $P_0j=0$. The useful conclusion is that the remaining balanced descendant estimate must retain source information beyond its exact discrete symmetries; a uniform Abel bound on that whole symmetry sector is false for the actual chain.

The later [span-cost theorem](local-inverse-span-cost.md) supplies a quantitative choice: finite positive-frequency packets have span $O(T)$ and frequency error $O(T^{-1})$, so this same isometric construction yields $\|Lv_R\|\le K/R$ at span at most $R$. It also proves a finite-span response lower bound and linear growth of inverse constants for complete local source spaces. The selected current family remains outside those operator-level conclusions.
