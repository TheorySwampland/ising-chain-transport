# Pauli observability of the two output atoms

Date: 2026-11-15. Status: an unconditional finite-matrix upper bound on the actual output atom, explicit local trial vectors, and a stronger shell constraint in the relevant symmetry sector. Zero output atom remains unproved. No tail regularity of the invariant projection is assumed.

## Result

Let $P_0$ be the full invariant projection of $\delta=i[H,\cdot]$, and use normalized output vectors

$$
v_1=(XIY+YIX)/\sqrt2,\qquad
v_2=(XZY+YZX)/\sqrt2,\qquad Ve_i=v_i.
$$

Their atom matrix is $W=V^\dagger P_0V$. Exact Pauli relations imply

$$
\boxed{
0\le W\le M^{-1},\qquad
M=
\begin{pmatrix}
g^2+2+2h^2&3h\\
3h&g^2+3+h^2
\end{pmatrix}.}
\tag{1}
$$

At the specified parameters,

$$
M^{-1}\simeq
\begin{pmatrix}
0.23137776784545&-0.10865879315139\\
-0.10865879315139&0.22409461540997
\end{pmatrix}.
$$

This is a positive-semidefinite matrix comparison, not an entrywise sign condition on $W$. In particular it gives nontrivial individual upper bounds on both invariant weights, with no spatial-tail assumption and no finite-ring spectral hypothesis. It does not force either weight to vanish.

For an arbitrary odd-$Y$, even-reflection invariant $w$, a separate shell argument gives

$$
\boxed{
|\langle v_i,w\rangle|
\le2K_R\sqrt{\|E_Rw\|^2+\|E_{R+1}w\|^2},
\quad R\ge3,}
$$

$$
\boxed{
K_R\le128^{R-2}\left[\frac{(R+2)!}{24}\right]^5.}
\tag{2}
$$

Here $E_R$ selects exact span $R$, not Pauli weight. The symmetry removes two exceptional top-shell branches and improves the previous factorial power. The reciprocal-square series of the resulting constants is nevertheless summable. Thus (2) is an unconditional restriction on a possible invariant vector, but does not exclude a general Hilbert-space invariant.

## Five orthogonal source copies

Write the raw sources as $q_i=\sqrt2v_i$ and introduce

$$
T_1=ZYIZ+ZIYZ,\qquad T_2=ZYZZ+ZZYZ,
$$

$$
R_1=ZYIX+XIYZ,\qquad
R'_1=ZXIY+YIXZ,\qquad
R_2=ZXZY+YZXZ.
$$

These five pairs and $q_1,q_2$ are mutually orthogonal; every raw vector has squared norm two. The reductions from [the short-source recurrence](short-source-recurrence.md) are

$$
\delta B_i=q_i-T_i/g.
$$

Three additional finite identities are

$$
\delta XIX=-2hq_1-2q_2-2R_1,
$$

$$
\delta YIY=2hq_1+2q_2-2g(YIZ+ZIY)+2R'_1,
$$

$$
\delta YZY=2q_1+2hq_2+2gYYY
-2g(YZZ+ZZY)+2R_2.
\tag{3}
$$

The extra short sources on the right belong to the attained local image. With the previously established $\delta a_z=ZYZ$ and $\delta a_{YYY}=YYY$, explicit primitives for the five copy relations are

| Raw copy minus its raw input combination | Primitive |
| --- | --- |
| $T_1-gq_1$ | $-gB_1$ |
| $T_2-gq_2$ | $-gB_2$ |
| $R_1+hq_1+q_2$ | $-XIX/2$ |
| $R'_1+hq_1+q_2$ | $(YIY+ZIZ)/2$ |
| $R_2+q_1+hq_2$ | $YZY/2-ga_{YYY}+ZZZ/2-ga_z$ |

All primitives have span at most four. No inverse of either excluded source is asserted: each equation retains its independent four-site copy.

Let $S:\mathbb C^5\to\mathcal H$ have columns $(T_1,T_2,R_1,R'_1,R_2)/\sqrt2$. Let $B$ have the correspondingly normalized primitive columns, and set

$$
A=
\begin{pmatrix}
g&0&-h&-h&-1\\
0&g&-1&-1&-h
\end{pmatrix}.
$$

The exact identities are

$$
\boxed{\delta B=S-VA,\qquad
V^\dagger V=I_2,\quad S^\dagger S=I_5,\quad V^\dagger S=0.}
\tag{4}
$$

For any invariant vector $w$, putting $a=V^\dagger w$ gives $S^\dagger w=A^\dagger a$. Bessel's inequality therefore yields the source-specific Hilbert observability statement

$$
\boxed{\|w\|^2\ge a^\dagger(I_2+AA^\dagger)a=a^\dagger Ma.}
\tag{5}
$$

Apply (5) to $w=P_0Vz$. It gives $W\ge WMW$. Equivalently $M^{1/2}WM^{1/2}$ is a positive contraction, proving (1). Already the first two copies would give the simpler bound $W\le I_2/(1+g^2)=25I_2/74$; the three extra independent copies give the full matrix in (1).

## Constructive local trial

The same argument has an explicit primal form. Define the two-column local primitive

$$
X=-BA^\dagger M^{-1}.
$$

Using (4), its residual is

$$
\boxed{
E=V-\delta X=(V+SA^\dagger)M^{-1},
\qquad E^\dagger E=M^{-1}.}
\tag{6}
$$

Since $P_0V=P_0E$, this is also a direct finite-local certificate for (1). The columns of $X$ are genuine approximate inverses with their full exterior residuals retained; their residual is not set to zero. Their rational coefficients and Gram matrix are archived in [output-atom-frame-check.json](output-atom-frame-check.json), with the raw $q_i$ normalization explicitly marked.

For positive frequency the same trials give the matrix inequality

$$
\boxed{
V^\dagger\frac{\rho}{\rho^2+L_0^2}V
\le\rho X^\dagger X+\rho^{-1}M^{-1}.}
\tag{7}
$$

This is an unconditional enclosure, but it still permits an Abel pole. It is not a bounded-response theorem.

## What an infinite observability argument would need

The finite-copy proof isolates one possible route to zero atom. Suppose further orthonormal copy families, mutually orthogonal to $V$ and to each other, obeyed

$$
P_0S_n=P_0V A_n
$$

with exact local derivative relations or another justified domain argument. Then Bessel would replace $M$ by

$$
M_N=I_2+\sum_{n\le N}A_nA_n^\dagger.
$$

If its least eigenvalue tended to infinity, $W=0$ would follow. The present five copies do not establish such an infinite family. Extending local identities introduces additional coefficient combinations, and no closed two-source transfer with a divergent Gram sum is proved here.

The primitive cost also matters if such a hierarchy is to give a spectral estimate. Collect the first $N$ copy relations into $\delta B_N=S_N-VA_N$, put $M_N=I+A_NA_N^\dagger$, and use the explicit trial $X_N=-B_NA_N^\dagger M_N^{-1}$. Its two relevant Grams are exactly

$$
G_{E,N}=M_N^{-1},\qquad
G_{X,N}=M_N^{-1}A_NB_N^\dagger B_NA_N^\dagger M_N^{-1}.
$$

For every $\eta>0$,

$$
V^\dagger\frac\eta{\eta^2+L_0^2}V
\le\eta G_{X,N}+\eta^{-1}M_N^{-1}.
$$

In particular, suppose a proved hierarchy had $M_N\succeq cN^bI$ and $G_{X,N}\preceq CN^aI$, with $b>0$, $a\ge0$. Choosing $N=\lceil\eta^{-2/(a+b)}\rceil$ gives

$$
\boxed{
\left\|V^\dagger\frac\eta{\eta^2+L_0^2}V\right\|
\le(2^aC+c^{-1})\eta^{(b-a)/(a+b)},
\qquad 0<\eta\le1.}
$$

The corresponding full spectral-window matrix is $O(r^{2b/(a+b)})$. Thus $a=b$ would prove bounded Abel response, while $a<b$ would make that response vanish. A diverging copy Gram alone proves no atom; a rate estimate additionally needs the primitive Gram, including all cross terms between copy primitives.

If $G_{X,N}$ stays uniformly bounded and $\lambda_{\min}(M_N)\to\infty$, there is an actual finite-Hilbert-norm primitive of $V$. Choose a weakly convergent subsequence of the two trial columns. Their derivatives converge strongly to $V$ by the residual identity. The closed linear graph of $\delta$ is weakly closed, so the limiting columns lie in $D(\delta)$ and have derivative $V$. This would give an $O(\eta)$ Abel bound. Neither the finite five-copy construction nor the separate support-ten numerical trial establishes the required hierarchy or uniform primitive cost.

A shell version has the same essential threshold. If for all invariant vectors in the relevant sector one could establish

$$
|\langle v_i,w\rangle|
\le C_R\sqrt{\|E_Rw\|^2+\|E_{R+1}w\|^2}
$$

and $\sum_R C_R^{-2}=\infty$, summing the squared inequalities would give $\langle v_i,w\rangle=0$, since each shell is counted at most twice. No fast-tail assumption would be needed. The bound derived next has the correct source and boundary-shell form but fails this divergence requirement.

## Odd-Y, even-reflection pruning

The coefficient mechanism is the endpoint and rotation proof in the pinned source used in [the earlier tail note](quasilocal-charge-tail.md). The present argument changes the two symmetry-dependent terminal steps; it does not apply the reflection-odd conclusion to an even-reflection vector.

For a finite vector $Q$ of span at most $L$ in the odd-$Y$, even-reflection sector, put

$$
\varepsilon=\|\delta Q/2\|_{\mathrm{coef},\infty},
\qquad \Lambda=1+g+h=6609/2000,
\qquad S_L=\Lambda(L+2).
$$

The absolute row sum of $\delta/2$ on the required output rows is at most $S_L$, as in the earlier note. Define

$$
B_L=\frac{1+S_L}{g},\qquad
D_L=(L+1)(1+B_L),
$$

$$
F_L=\frac{2(1+S_LD_L)}{g},
\qquad t_L=D_L+(L+1)F_L.
\tag{8}
$$

Then every top-shell coefficient has magnitude at most $t_L\varepsilon$. The row argument is as follows.

* A word with neither endpoint $Z$ has a unique exterior output, giving the coefficient bound $\varepsilon$. Turning a $Z$ endpoint of a $ZX$ or $XZ$ word into $Y$ gives a row with no lower-shell exterior preimage; the remaining already bounded terms give $B_L\varepsilon$.
* The paired exterior and onsite rotation rows move an internal letter past an endpoint at a cost at most $(1+B_L)\varepsilon$ per step. After at most $L$ steps, all one-$Z$ endpoint words are bounded by $D_L\varepsilon$, except possibly $b=c_{ZX^{L-2}Y}$ and its reflected coefficient $b'$.
* Here even reflection gives $b'=b$. The exterior row for $ZX^{L-1}Z$ is exactly $b+b'$, up to a row sign. Hence $|b|\le\varepsilon/2$. The longitudinal-field telescoping division used in the reflection-odd sector is unnecessary. Every non-$ZZ$ endpoint coefficient is now bounded by $D_L\varepsilon$.
* For both endpoints $Z$, the same paired rows cancel their unrestricted lower-shell preimage and give a boundary or rotation error bounded by $F_L\varepsilon$. Rotation reaches a controlled internal non-$X$ letter after at most $L$ steps. Its only alternative, $ZX^{L-2}Z$, has even $Y$ parity and is absent here. This bounds the remaining top coefficients by $(L+1)F_L\varepsilon$.

The lower-shell coefficients in these paired rows are canceled, not bounded or set to zero. The argument uses only output spans $L,L+1$. Both improvements follow from the exact source sector: even reflection removes the one-$Z$ exception, and odd $Y$ parity removes the final $ZZ$ palindrome.

Subtracting the top shell gives

$$
\varepsilon_{L-1}\le(1+S_Lt_L)\varepsilon_L.
$$

At span two the general vector in this sector is

$$
Q=cY+a(XY+YX)+b(YZ+ZY).
$$

The $Z,ZXX,ZXZ$ rows of $\delta Q/2$ respectively give

$$
|c|\le\varepsilon/g,\qquad |a|\le\varepsilon,
\qquad |b|\le\varepsilon/2.
$$

Since $g=7/5$, the base coefficient constant can be chosen $K_2=1$. Consequently every finite $Q$ in this sector obeys

$$
\|Q\|_{\mathrm{coef},\infty}
\le K_R\|\delta Q/2\|_{\mathrm{coef},\infty},
\qquad K_R=\prod_{L=3}^R(1+S_Lt_L).
\tag{9}
$$

For an explicit envelope, with $z=L+2$ one has

$$
D_L\le d z^2,\qquad F_L\le f z^3,
\qquad d=\frac{11409}{2800},\quad f=\frac{81002081}{3920000}.
$$

Thus

$$
1+S_Lt_L
\le[1+\Lambda(d+f)](L+2)^5,
$$

$$
1+\Lambda(d+f)=\frac{648745666729}{7840000000}<128,
$$

which proves the envelope in (2). There is no division by $h$ in this sector's pruning. The stated rational constants are for the actual parameters; no uniform gap of the generator is inferred.

## Consequence for an arbitrary invariant vector

Let $w$ be any Hilbert-space invariant in this symmetry sector, with $a_R=\|E_Rw\|$. The span hopping norm is $2\sqrt2$, so the exact truncated equation gives

$$
\|\delta P_Rw\|^2\le8(a_R^2+a_{R+1}^2).
$$

Applying (9) to $P_Rw$ bounds each individual coefficient by

$$
\sqrt2 K_R\sqrt{a_R^2+a_{R+1}^2}.
$$

Each normalized source $v_i$ is a symmetric pair divided by $\sqrt2$, giving precisely (2). In particular a nonzero source overlap forces an adjacent-shell lower bound at every $R\ge3$. This statement is unconditional; the tail is not presumed small.

If $K_R\sqrt{a_R^2+a_{R+1}^2}\to0$, every fixed coefficient vanishes. This excludes, in the present sector, invariant tails bounded by $CA^R/(R!)^{5+\zeta}$ for $\zeta>0$, or by $Ce^{-bR^2}$. It does not show that $P_0v_i$ has such a tail. For a general square-summable sequence, the lower bound permitted by (2) is compatible with nonzero norm, because

$$
\sum_R(2K_R)^{-2}<\infty.
$$

For the actual product in (9), every pruning factor exceeds two, which already makes this reciprocal-square series finite; the conclusion is not inferred merely from an upper bound on $K_R$. Thus the desired divergent-shell observability estimate is not reached. Ordinary exponential quasilocality, slower Hilbert tails, and the actual zero-atom question remain open.

## Exact finite check and scope

[check_output_atom_frame.py](check_output_atom_frame.py) constructs the five copy primitives and the two trial columns in (6) without a rank or support search. Seven exact checks pass: the five derivative relations, the orthogonal raw-source Gram matrix $2I_7$, and the normalized residual Gram $M^{-1}$. [The archive](output-atom-frame-check.json) records the exact rational matrix bound, primitives, trial vectors, residuals, and trial Gram matrix.

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_output_atom_frame.py --output research/ising-energy-diffusion/work/output-atom-frame-check.json
```

The matrix theorem is a new bound on arbitrary invariant components, not merely an exclusion of finite conserved charges. The shell theorem supplies an explicit stronger tail constraint in the correct output sector. Neither proves that the output atom vanishes, and neither turns a finite number of orthogonal source copies into an infinite observability sum.

The separate [support-ten output certificate](output-atom-certificate.md) supplies a stronger numerical residual-matrix upper bound with full exterior rows. The [finite-ring window theorem](output-window-criterion.md) gives a different all-scale characterization of the same atom. Neither substitutes a finite number of small residuals for the divergent hierarchy or vanishing-window requirement.

The later [copy-transfer construction](output-copy-transfer.md) closes a source-generated block recursion and identifies the atom exactly through its transfer Gram, with rank-loss constraints retained. Its growth remains unproved. The [fixed-algebra analysis](odd-invariant-algebra.md) provides a quantitative local-time-average route and explains why ordinary tracial ergodicity does not by itself exclude a susceptibility-space invariant.
