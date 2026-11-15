# Quantitative conserved-charge tail

Date: 2026-11-15. Status: coefficient-tail theorem in the zero-momentum reflection-odd sector. It excludes a class of rapidly decaying infinite-support conserved vectors, including Gaussian support tails. It does **not** exclude ordinary exponential quasilocality or prove zero invariant current weight in the full susceptibility Hilbert space.

## Result

Let $E_R$ project onto anchored Pauli words of exact span $R$, and let $P_R=\sum_{r\le R}E_r$. Work in the zero-momentum fluctuation Hilbert space, with $\delta=i[H,\cdot]$ and spatial reflection $\mathscr R$. For a reflection-odd invariant vector

$$
\delta v=0,\qquad \mathscr Rv=-v,
\qquad a_R=\|E_Rv\|,
$$

every anchored coefficient $v_w$ with $\operatorname{span}(w)\le R$, $R\ge2$, obeys

$$
\boxed{
|v_w|\le\sqrt2\,K_R\sqrt{a_R^2+a_{R+1}^2},
\qquad
K_R\le\frac{1600}{603}\,512^{R-2}
\left[\frac{(R+2)!}{24}\right]^6.
}
\tag{1}
$$

Consequently, if

$$
K_R\sqrt{a_R^2+a_{R+1}^2}\longrightarrow0,
\tag{2}
$$

then $v=0$. Explicit sufficient tail classes are

$$
a_R\le C A^R/(R!)^{6+\zeta}
\quad\text{for any fixed }A,C<\infty,\ \zeta>0,
\tag{3}
$$

or $a_R\le C e^{-bR^2}$ for any $b>0$. The exponent six is a conservative bound from the elimination below, not an optimal decay threshold.

Equivalently, any nonzero reflection-odd invariant vector has a nonzero low coefficient forcing an adjacent-shell lower bound of order $512^{-R}[(R+2)!]^{-6}$ at every sufficiently large $R$. This is much weaker than an exponential lower bound and is fully compatible with an exponentially quasilocal invariant vector.

## Source and coefficient convention

The algebraic starting point is the endpoint and rotation argument in [Chiba, arXiv:2307.16703v3, §IV](https://arxiv.org/html/2307.16703v3#S4). The [source record](source/arxiv-2307.16703v3/README.md) retains its version, local-cache checksum, and retrieval command. The source proves exact finite-support elimination. The residual propagation and tail conclusion here are additional deductions; no quantitative gap is assumed from the source theorem.

Write a local density class as $Q=\sum_wc_ww$ in individual anchored Pauli words, rather than normalized reflection pairs. Define

$$
\|Q\|_{\mathrm{coef},\infty}=\max_w|c_w|,
\qquad r=\delta Q/2,
\qquad \varepsilon=\|r\|_{\mathrm{coef},\infty}.
$$

This coefficient maximum is distinct from operator norm and from the Hilbert norm. At zero momentum, reflection reverses the word, so reflection oddness means $c_{\operatorname{rev}(w)}=-c_w$. Every palindromic coefficient vanishes exactly. All vectors are density classes modulo translation-null terms; a zero vector does not assert that every density representative is the zero operator.

## Row bound

Set $\Lambda=1+g+h=6609/2000$ and $S_L=\Lambda(L+2)$. A column of the matrix of $\delta/2$ acting on a span-$\ell$ word has absolute coefficient sum at most

$$
\ell(g+h)+(\ell+1)=\Lambda\ell+1.
$$

There are at most $\ell$ onsite terms of each field and $\ell+1$ overlapping Ising bonds. Canonicalization can merge images, but the triangle inequality cannot increase this column sum. Skew-adjointness in the anchored orthonormal basis transfers the same bound to rows. Therefore every row of span at most $L+1$ has absolute sum at most $S_L$.

In any such row, terms involving already controlled coefficients of magnitude at most $M\varepsilon$ contribute at most $S_LM\varepsilon$. Rows of span $L+1$ have inputs only at span $L$ when $Q$ has span at most $L$. Rows of span $L$ have no input below span $L-1$. The lower-shell coefficients that occur below are retained until they cancel.

## Quantitative top-shell lemma

For a reflection-odd $Q$ of span at most $L\ge3$, define the dimensionless bounds

$$
\begin{aligned}
A_L&=1,\\
B_L&=(1+S_LA_L)/g,\\
D_L&=(L+1)(A_L+B_L),\\
E_L&=(1+S_LD_L)/h,\\
F_L&=2[1+S_L(D_L+E_L)]/g,\\
t_L&=D_L+E_L+(L+1)F_L.
\end{aligned}
\tag{4}
$$

Then

$$
\boxed{\max_{\operatorname{span}(w)=L}|c_w|\le t_L\varepsilon.}
\tag{5}
$$

The following proof carries errors through the source's row identities.

### Neither endpoint is (Z)

For a top word with both endpoints in $\{X,Y\}$, an exterior-bond output with only one $Z$ endpoint has a unique top-shell preimage. This gives the bound $A_L\varepsilon$. For endpoint types $ZX$ or $XZ$, turn the $Z$ endpoint into $Y$ with the transverse field. The output has neither endpoint $Z$, so no lower-shell exterior term can produce it. All other top inputs have the already controlled endpoint type. Dividing that row by $g$ gives $B_L\varepsilon$.

### One endpoint is (Z)

For words of the remaining types, introduce

$$
x=c_{ZXuY},\qquad x'=c_{ZuXY},\qquad y=c_{YuXZ}.
$$

The exterior and onsite rows have the form

$$
r_{ZXuXZ}=x+y,
\qquad
r_{YuXY}=g(x'+y)+\eta_A,
\quad |\eta_A|\le S_LA_L\varepsilon,
$$

up to a common harmless row sign. Subtraction gives $|x-x'|\le(A_L+B_L)\varepsilon$. A word $c_{ZvY}$ whose first internal letter is not $X$ is bounded by the same quantity: its outward row is unique, or its second preimage is an already controlled $X\cdots Z$ word.

Repeated rotation takes at most $L$ steps to this boundary unless all internal letters are $X$. Reflection covers the opposite orientation. Thus all coefficients in these endpoint classes, except

$$
b=c_{ZX^{L-2}Y},\qquad b'=c_{YX^{L-2}Z}=-b,
$$

are bounded by $D_L\varepsilon$. This corresponds to the rotation identities (51), (58) and their endpoint conditions in the pinned source.

### Exceptional one-(Z) coefficient

Put $\zeta=(1+S_LD_L)\varepsilon$ and introduce

$$
a_k=c_{ZX^{L-3-k}YX^kZ},\quad0\le k\le L-3,
$$

as well as the unrestricted lower-shell coefficients

$$
d=c_{YX^{L-2}},\qquad
t_k=c_{YX^{L-4-k}YX^kY},\quad0\le k\le L-4.
$$

After moving only the already bounded top coefficients to reduced residuals $\rho$ of magnitude at most $\zeta$, the endpoint equations are

$$
hb+d=\rho_1,
\qquad -d+ga_0-hb'=\rho_2.
$$

They imply $ga_0+2hb=\rho_1+\rho_2$. Reflection supplies the opposite endpoint relation, with $-ga_{L-3}+2hb$ and another error at most $2\zeta$. The interior paired rows are

$$
-hb+t_k+ga_k=\rho_{3k},\qquad
-hb'+t_k+ga_{k+1}=\rho_{4k}.
$$

Subtracting cancels $t_k$. Summing these differences and both endpoint equations cancels every $a_k$, leaving $2h(L-1)b$ equal to a sum of at most $2(L-1)$ reduced residuals. Therefore

$$
|b|\le\zeta/h=E_L\varepsilon.
$$

No bound on $d$ or $t_k$ was used. For $L=3$, the interior list is empty and the two endpoint equations still suffice. These are the error-carrying versions of the source's equations (68), (78), (90), and (100), before its telescoping equation (104).

### Both endpoints are (Z)

All non-$ZZ$ top coefficients are now bounded by $(D_L+E_L)\varepsilon$. Put $\zeta'=[1+S_L(D_L+E_L)]\varepsilon$.

If the first internal letter of $c_{ZvZ}$ is $I$ or $Z$, change the final $Z$ to $Y$. The resulting row has no lower-shell exterior preimage, so $|c_{ZvZ}|\le\zeta'/g$.

If that internal letter is $Y$, the paired rows for $c=c_{ZYwZ}$ are

$$
gc-d=\rho_a,\qquad d=\rho_b,
\qquad d=c_{XwY},
$$

with $|\rho_a|,|\rho_b|\le\zeta'$. Cancelling $d$ gives $|c|\le F_L\varepsilon$. Reflection controls the right internal boundary.

For the remaining words, set

$$
x=c_{ZXwXZ},\qquad x'=c_{ZwXXZ},\qquad d=c_{YwXY}.
$$

The paired rows are $gx+d=\rho_a$ and $gx'+d=\rho_b$. Again the arbitrary lower-shell term cancels, and $|x-x'|\le F_L\varepsilon$. After at most $L$ rotations, a non-$X$ letter reaches the controlled boundary. The only alternative is the palindrome $ZX^{L-2}Z$, whose coefficient is zero by reflection oddness. Thus every $ZZ$ top coefficient is bounded by $(L+1)F_L\varepsilon$.

The relevant source row pairs are (120), (127) and (139), (149). Each selected output has exactly the displayed lower-shell exterior preimage; no other lower-shell unknown is moved into an error bound. Together the four stages prove (5).

## Pruning and factorial coercivity

Subtract the entire span-$L$ shell from $Q$. The remaining vector is still reflection odd. The row bound and (5) give the residual recursion

$$
\varepsilon_{L-1}\le(1+S_Lt_L)\varepsilon_L.
\tag{6}
$$

At span two, write

$$
Q=a(XZ-ZX)+b(YZ-ZY)+c(XY-YX).
$$

The residual $\delta Q/2$ has coefficients $ga$, $-ha$, $hb-gc$, and $c$ on the relevant independent words. Hence

$$
\max(|a|,|b|,|c|)
\le K_2\varepsilon_2,
\qquad
K_2=\max\{1,g^{-1},(1+g)/h\}=\frac{1600}{603}.
$$

All higher coefficients are controlled when they are removed. Since $S_L\ge1$ and $K_2\ge1$, the same product also bounds them. Thus every reflection-odd $Q$ of span at most $R$ satisfies

$$
\boxed{
\|Q\|_{\mathrm{coef},\infty}
\le K_R\|\delta Q/2\|_{\mathrm{coef},\infty},
\quad
K_R=K_2\prod_{L=3}^R(1+S_Lt_L).
}
\tag{7}
$$

There is no conversion to a Hilbert norm at each pruning step, so the exponentially growing number of Pauli words does not enter this product.

For an elementary uniform envelope, let

$$
b_0=(1+\Lambda)/g,\quad d_0=1+b_0,\quad
e_0=(1+\Lambda d_0)/h,\quad
f_0=2[1+\Lambda(d_0+e_0)]/g.
$$

With $z=L+2$, equations (4) give $B_L\le b_0z$, $D_L\le d_0z^2$, $E_L\le e_0z^3$, $F_L\le f_0z^4$. Therefore

$$
1+S_Lt_L
\le[1+\Lambda(d_0+e_0+f_0)](L+2)^6
<512(L+2)^6.
$$

The exact constant in square brackets is $910190170420787/2363760000000\approx385.0603151$. Multiplying (6) proves the factorial upper bound for $K_R$ in (1).

## Infinite-support consequence

The generator is block tridiagonal in span, and its inter-shell coupling has norm $\beta=2\sqrt2$, as proved in [the support-resolvent note](support-resolvent-bound.md). If $\delta v=0$, the two components of the truncated commutator are

$$
P_R\delta P_Rv=-E_R\delta E_{R+1}v,
\qquad
(1-P_R)\delta P_Rv=E_{R+1}\delta E_Rv.
$$

They have orthogonal output spans. Thus

$$
\|\delta P_Rv\|^2
\le8(a_R^2+a_{R+1}^2).
\tag{8}
$$

Apply (7) to the reflection-odd finite vector $P_Rv$ and use coefficient maximum at most Hilbert norm. This gives (1). If (2) holds, every fixed coefficient vanishes as $R\to\infty$; density of finite Pauli combinations then gives $v=0$.

For (3), the factorial bound yields a multiple of

$$
(512A)^R(R+1)^6(R+2)^6/(R!)^\zeta,
$$

which tends to zero. Gaussian tails satisfy the same criterion. This proves a statement about genuinely infinite-support vectors, rather than merely taking a fixed finite-support theorem to a limit without an error estimate.

There is an operator-norm quasilocal corollary. Suppose a centered density has a decomposition $v=\sum_Rv_R$ into terms supported on $R$ consecutive sites, with either Gaussian operator-norm tails or bounds $\|v_R\|_\infty\le C A^R/(R!)^{6+\zeta}$. The product-trace overlap estimate gives

$$
\|E_rv\|\le\sum_{R\ge r}\sqrt{2R-1}\,\|v_R\|_\infty.
$$

The resulting shell tail still satisfies (2). Therefore the reflection-odd part of any invariant density in this class is zero as a fluctuation vector. Every such conserved charge has zero overlap with the energy current. Ordinary exponential operator-norm decay does not satisfy the required estimate and remains outside this result.

## Current atom and limitation

Let $v=P_0j$, where $P_0$ projects onto the full invariant subspace and $j=YZ-ZY$. Then $v$ is reflection odd. If it obeyed (2), it would vanish and the current atom would be zero. No such decay estimate for $P_0j$ has been proved.

More concretely, $v_{YZ}=w_0$, because $\langle j,P_0j\rangle=\|P_0j\|^2=2w_0$ and reflection gives $v_{ZY}=-v_{YZ}$. Thus a nonzero atom would force

$$
\sqrt{\|E_RP_0j\|^2+\|E_{R+1}P_0j\|^2}
\ge\frac{w_0}{\sqrt2K_R}
\qquad(R\ge2).
\tag{9}
$$

This tail requirement is compatible with exponential or slower decay. The theorem closes a rapidly decaying class, not the full susceptibility completion, and it supplies neither a uniform singular gap nor diffusion. Slow product vectors remain compatible with the factorial deterioration of (7).

The construction is restricted to zero momentum and reflection oddness. The final $ZZ$ palindrome is removed by that exact symmetry; omitting this restriction would invalidate the stated pruning proof. No claim that energy is the only conserved vector in every symmetry sector is made.

## Reproduction

No finite-charge rank or singular-value search was repeated. The only new executable calculation is [quasilocal_charge_tail.py](quasilocal_charge_tail.py), which verifies the rational scalar envelope and $K_2$ used above. Its [output](quasilocal-charge-tail-check.json) records the exact constants. The structural theorem rests on the displayed error-carrying row cancellation and pruning argument.

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/quasilocal_charge_tail.py
```
