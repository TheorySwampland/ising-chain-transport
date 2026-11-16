# Endpoint closure around the permutation bulk

Date: 2026-11-15. Status: exact exclusion for arbitrary independent first/last-letter endcaps with completely unrestricted span envelopes, and a complete finite boundary equation for every fixed physical cap width. General wider-cap kernels remain unresolved. No general Hilbert inverse exclusion is asserted.

## Unrestricted span envelope

The strongest conclusion no longer requires a geometric coefficient or a fixed permutation parameter. Let $b\in D(\delta)$ have, outside finitely many spans, canonical coefficients

$$
\boxed{
b(aUb)=\operatorname{tr}\bigl(K_{a,b,|U|}\,\mathcal M(U)\bigr),
\qquad a,b\in\{X,Y,Z\},\qquad
\mathcal M(U)=\prod_{s\in U}\sigma_s.}
\tag{A1}
$$

The nine complex $2\times2$ matrices $K_{a,b,m}$ may depend arbitrarily on the interior length $m$. Every interior Pauli letter is allowed. Finite local corrections and short-span exceptions are unrestricted.

**Theorem.** At the actual couplings, if a Hilbert domain vector of the form (A1) has a finite local derivative, then the vector itself is finite local.

Consequently no vector in this class can be a primitive of a nonzero combination of $p_1,p_2$, even after finite local correction. This covers geometric tails with arbitrary one-letter endcaps, arbitrary span envelopes, and any well-defined infinite geometric mixture whose coefficients have the form (A1). No interchange of a mixture with the generator is needed.

The proof uses the same two polynomial minors computed below. Their gcd yields a constant-coefficient recurrence for the unrestricted 36-component sequence. That recurrence forces an eventually affine sequence, whereas its exact Hilbert norm requires exponential square summability. The detailed argument appears in the unrestricted-envelope proof below. The remaining sections first give the explicit boundary matrix and its geometric realization.

## Geometric endpoint realization

Let

$$
\delta=i[H,\,\cdot\,],\qquad
H=\sum_j(Z_jZ_{j+1}+gX_j+hZ_j),\qquad
g=\frac75,\quad h=\frac{1809}{2000},
$$

and use the stable [permutation bulk](permutation-bulk-source.md),

$$
A_s=r\sigma_s,\qquad r=\lambda/2,\qquad
0<|\lambda|<1,\qquad s\in\{I,X,Y,Z\}.
$$

The extension tested here gives the first and last physical letters independent endpoint tensors. In an intentionally larger linear parametrization, its canonical coefficients are

$$
\boxed{
b_{r,K}(aUb)=r^{|U|}\operatorname{tr}(K_{a,b}\,\mathcal M(U)),
\quad a,b\in\{X,Y,Z\},\qquad
\mathcal M(U)=\prod_{s\in U}\sigma_s.}
\tag{1}
$$

Each of the nine $K_{a,b}$ is an arbitrary complex $2\times2$ matrix. Ordinary separate left/right endpoint tensors produce a factorized subset of these tables; allowing every table can only enlarge the ansatz. Finite linear combinations at the same $r$ are also included. The one-site coefficients may be set arbitrarily, because they change only a finite local vector.

**Theorem.** For the actual couplings, if $r\ne0,1$ and $\delta(b_{\rm loc}+b_{r,K})$ is finite local, where $b_{\rm loc}$ is finite local and $b_{r,K}\in D(\delta)$, then every $K_{a,b}=0$.

In particular this holds throughout $0<|\lambda|<1$. The [finite-local range theorem](adjoint-short-source-range.md) therefore implies

$$
\boxed{
\delta(b_{\rm loc}+b_{r,K})=\alpha p_1+\beta p_2
\quad\Longrightarrow\quad \alpha=\beta=0,}
\tag{2}
$$

where $p_1=XIZ-ZIX$ and $p_2=XZZ-ZZX$. Independent end tensors do not repair the uniform-boundary failure. The proof is an exact polynomial boundary certificate, rather than a parameter sample or a support truncation.

## Hilbert norm and domain

Put

$$
k_{a,b,q}=\operatorname{tr}(K_{a,b}\sigma_q),
\qquad
\|k\|^2=\sum_{a,b,q}|k_{a,b,q}|^2.
$$

For an interior of length $m\ge1$, each Pauli product $\sigma_q$ occurs, up to a unit-modulus phase, exactly $4^{m-1}$ times. Hence the shell norm is exactly

$$
\boxed{
\|P_{m+2}b_{r,K}\|^2
=4^{m-1}|r|^{2m}\|k\|^2
=\frac{|\lambda|^{2m}}4\|k\|^2.}
\tag{3}
$$

At span two the norm is $\sum_{a,b}|k_{a,b,I}|^2$. Thus the complete tail norm is

$$
\|b_{r,K}\|^2
=\sum_{a,b}|k_{a,b,I}|^2
+\frac{|\lambda|^2}{4(1-|\lambda|^2)}\|k\|^2,
\tag{4}
$$

apart from any independently assigned one-site coefficient. The exponential shell bound also makes $\sum_n(n+1)^2\|P_n b\|^2$ finite, so the local commutator bound gives graph-domain convergence. This is the same domain argument as in [the transfer criterion](product-bulk-divergence-obstruction.md).

At $r=1$, equivalently $\lambda=2$, every nonzero table instead has exponentially growing shell norm by (3). At $r=0$ the tail reduces to a finite local term. Neither exceptional algebraic value supplies a missing nonzero stable tail.

## Complete boundary equation

Use the 36 coordinates $k_{a,b,q}$. For each test word

$$
W=a\,c\,q\,I^m\,d\,b,
\qquad a,b\in\{X,Y,Z\},\quad
c,q,d\in\{I,X,Y,Z\},\quad m\ge1,
\tag{5}
$$

expand the full scaled derivative

$$
i[2000H,W]=\sum_V c_{V,W}V.
$$

Every $c_{V,W}$ is an integer, and all interior, endpoint, contracting, and exterior bonds are retained. If the ordered interior product of $V$ is $\omega_V\sigma_{q_V}$, with $\omega_V\in\{1,i,-1,-i\}$, define the row

$$
\boxed{
B_W(r)_{(a',b',q')}
=\sum_{\substack{V:\operatorname{first}(V)=a'\\
\operatorname{last}(V)=b',\ q_V=q'}}
c_{V,W}\,\omega_V\,r^{|V|-|W|+1}.}
\tag{6}
$$

Only the exponents $0,1,2$ occur. For $n=|W|$,

$$
b_{r,K}(\delta W)=\frac{r^{n-3}}{2000}B_W(r)k.
\tag{7}
$$

The row is independent of the identity-padding length $m$. Interior onsite commutators obey the Leibniz identity after ordered multiplication. Interior Ising-bond images telescope: if $P_1\cdots P_N$ is an ordered interior product, the image of the bond at $j,j+1$ is

$$
i(C_j-C_{j+1}),\qquad
C_j=P_1\cdots P_{j-1}ZP_jZP_{j+1}\cdots P_N.
\tag{8}
$$

All remaining terms inspect only the first two letters, last two letters, and ordered middle product. Consequently padding can make the word arbitrarily long without changing (6). If $\delta(b_{\rm loc}+b_{r,K})$ is finite local, skew-adjointness forces every padded row to vanish, so

$$
B(r)k=0.
\tag{9}
$$

Conversely, the four choices of $q$ span all $2\times2$ matrices. Any middle product is a scalar multiple of one of them. Thus (9) annihilates the derivative at every span at least five: these are complete far-tail boundary equations, not merely selected necessary output rows. A separate finite-span source equation would remain if (9) had a nonzero kernel.

There are 576 rows before eliminating zero and duplicate rows, leaving a $394\times36$ matrix. A fixed span-six motif implements (5); the arbitrary-padding argument supplies the infinite-span conclusion.

## Exact rank certificate

The script [permutation_endpoint_closure.py](permutation_endpoint_closure.py) constructs (6) exactly. Two sets of 36 rows give square minors. After dividing each determinant by its nonzero leading constant, their determinants are

$$
\boxed{
\begin{aligned}
D_1(r)&=\frac{r^{42}(r-1)^2}{4000000}
\bigl(4000000r^3-160000r^2-22792481r-7526400\bigr),\\
D_2(r)&=\frac{r^{15}(r-1)^2(r+1)(2r-1)}2.
\end{aligned}}
\tag{10}
$$

Their exact monic greatest common divisor is

$$
\boxed{\gcd(D_1,D_2)=r^{15}(r-1)^2.}
\tag{11}
$$

Therefore for every complex $r\ne0,1$, at least one minor is nonsingular and $B(r)$ has full column rank 36. Since the Pauli trace coordinates determine each $K_{a,b}$, equation (9) forces all nine matrices to vanish. This proves the theorem.

One rational value, $r=1/4$, is used only to select independent rows. The retained symbolic determinants and their gcd, not that evaluation, establish the parameter-wide conclusion. The two row selections, test words, complete square matrices, and determinants are retained in [permutation-endpoint-closure.json](permutation-endpoint-closure.json).

```sh
uv run research/ising-energy-diffusion/work/permutation_endpoint_closure.py
```

The cubic factor of the first determinant alone would leave an exceptional point in the stable interval. The second determinant removes that artificial limitation. Neither an isolated-rank calculation nor the first minor alone proves the theorem stated here.

## Unrestricted-envelope proof

For (A1), define the unrestricted coordinate sequence

$$
k_m=\bigl(\operatorname{tr}(K_{a,b,m}\sigma_q)\bigr)_{a,b,q}
\in\mathbb C^{36},\qquad m\ge1.
$$

Write the previously constructed matrix as

$$
B(r)=B_0+rB_1+r^2B_2.
$$

For a padded test word with interior length $\ell$, a commutator output of span change $j-1$ has interior length $\ell-1+j$. Therefore the exact unrestricted boundary equation is

$$
\boxed{B_0k_{\ell-1}+B_1k_\ell+B_2k_{\ell+1}=0}
\tag{A2}
$$

for every sufficiently large $\ell$. The shift by one is essential: the exponent $j$ in (6) includes the factor used to clear the contracting term. Finite local corrections and a finite target disappear from these padded tests once their span is exceeded.

Let $S$ denote the forward shift, $(Sk)_n=k_{n+1}$. Equation (A2) says

$$
B(S)k_n=0
\quad\text{for every sufficiently large }n.
\tag{A3}
$$

Take the two square row selections whose determinants are (10). Polynomial entries in $S$ commute. Multiplication by their polynomial adjugates gives

$$
D_1(S)k_n=D_2(S)k_n=0
\quad\text{eventually}.
\tag{A4}
$$

Their nonzero determinant normalization constants do not affect these equations. Polynomial Bezout and the exact gcd (11) then give

$$
\boxed{S^{15}(S-1)^2k_n=0\quad\text{eventually}.}
\tag{A5}
$$

All these operations involve only finitely many forward shifts, so eventual vanishing is preserved. There is no boundary condition imposed at $m=0$, no inverse shift, and no need to invert an operator on a sequence space. Removing the harmless eventual index delay yields

$$
k_{n+2}-2k_{n+1}+k_n=0
\quad\text{eventually},
\qquad
k_n=u+n v
\quad\text{for all sufficiently large }n,
\tag{A6}
$$

with fixed vectors $u,v\in\mathbb C^{36}$.

The exact shell norm now has no geometric factor:

$$
\boxed{\|P_{m+2}b\|^2=4^{m-1}\|k_m\|^2\quad\text{for all sufficiently large }m.}
\tag{A7}
$$

This follows from the same uniform count of ordered Pauli products used in (3). A nonzero affine tail in (A6) is incompatible with $\sum_m4^{m-1}\|k_m\|^2<\infty$. Therefore $u=v=0$, all sufficiently long $K_{a,b,m}$ vanish, and $b$ is finite local. This proves the unrestricted-envelope theorem.

The factor $r^{15}$ in the determinant gcd permits finitely many initial coefficients; it does not permit a nonzero infinite tail. The double root at $r=1$ is exactly what allows the formal affine tail, which the Hilbert norm eliminates. Thus the proof reaches beyond sums of separated geometric modes without any additional matrix computation.

## Arbitrary fixed cap width

There is a complete boundary criterion for each finite physical cap width $k\ge1$. It does not yet prove that every such kernel is zero.

Let $P,S$ be words of length $k$, with the first letter of $P$ and last letter of $S$ nonidentity. For sufficiently long canonical words, prescribe

$$
\boxed{
b(PUS)=r^{|U|}\operatorname{tr}(K_{P,S}\mathcal M(U)),}
\tag{12}
$$

where each $K_{P,S}$ is arbitrary. Coefficients at short spans can be assigned independently and contribute only a finite local vector. The table has $36\cdot16^{k-1}$ complex Pauli-trace coordinates.

Take words with $(k+1)$-letter end blocks $P',S'$ and a middle word $U$. The cap operations and span-changing terms inspect at most these end blocks. Equations (8) and the onsite Leibniz identity show that the remaining dependence on $U$ is linear in $\mathcal M(U)$. Thus, after dividing out the common power of $r$, all far-tail equations are obtained from

$$
P'\,q\,I^m\,S',
\qquad q\in\{I,X,Y,Z\},\qquad m\ge1.
\tag{13}
$$

There are at most $36\cdot16^k$ such rows. The same coefficient rule as (6), using the width-$k$ cap table, gives a matrix $B_k(r)$ of degree at most two. The exact equivalence is

$$
\boxed{
B_k(r)K=0
\quad\Longleftrightarrow\quad
P_{\ge2k+3}\,\delta b=0,
\qquad r\ne0.}
\tag{14}
$$

A derivative with any finite support also forces (14), because identity padding eventually passes that support. Hence the matrix is a complete finite test for whether a fixed-width endcap table can have a finite local derivative. Once its kernel is known, matching $p_1,p_2$ modulo finite local derivatives is a separate low-span equation. The width-one theorem gives a zero kernel throughout the stable region. No width grid or larger matrix calculation is used here.

The shell norm argument also extends directly: for an interior of length $m\ge1$, its squared norm is $|\lambda|^{2m}/4$ times the sum of squared Pauli-trace coordinates of the cap table. Thus any fixed table at $|\lambda|<1$ is a Hilbert domain vector; the unresolved issue at greater width is exact closure and source matching, rather than convergence of the proposed bulk.

## Finite transition and multiple bulk

A finite auxiliary construction with one recurrent permutation-bulk block, acyclic states before entry and after exit, and no return to the bulk after exit reduces to (12), modulo a finite local vector. Choose $k$ to bound the lengths of the acyclic paths. Every sufficiently long accepted word traverses the bulk throughout its middle. The finitely many surplus bulk letters at either end can be absorbed into the cap table, and fixed differences in bulk length contribute only powers of nonzero $r$. Paths that avoid the recurrent block have bounded length.

This covers bounded physical endcaps and finite acyclic entry/exit transitions. A cyclic endpoint block that can emit arbitrarily many letters before entry or after exit is not covered by that reduction.

Finite direct sums of distinct nonzero geometric parameters cannot cancel each other's far-tail defects. For each padded motif, the derivative is a finite sum $\sum_j r_j^m C_j$. Vanishing for every sufficiently large $m$ separates all coefficients by Vandermonde independence. In particular, any finite sum of width-one endpoint tails at distinct stable parameters is excluded as well. Multiple returns to the permutation block or more general recurrent auxiliary sectors remain outside the theorem.

## Scope

Independent first/last physical letters with completely arbitrary span envelopes have now been fully included and excluded. The exact polynomial certificate forces eventual affine dependence on span, and Hilbert summability forces that tail to terminate. Fixed wider caps and finite acyclic transitions have a complete finite boundary equation, but its general kernel and the remaining source-matching problem are open. No primitive for either adjoint input has been constructed, and no conclusion about arbitrary finite-bond MPS primitives, general Hilbert inverses, output invariant weight, or diffusion follows.

The subsequent [cap-gauge analysis](permutation-cap-peeling.md) identifies exact finite contacts and a nonzero return from discarded cap components. These terms prevent an ordinary homogeneous-intertwiner or orthogonal-projection argument from reducing the unresolved wider-cap equation to the solved one-letter case.
