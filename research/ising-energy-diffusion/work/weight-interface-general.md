# Fixed-weight interface at arbitrary separation

Date: 2026-11-15. The weight-four Boolean-block argument extends to every fixed Pauli weight. It gives an explicit uniform positive singular gap, a rational polynomial kernel projection with finite support propagation, and a reduction of bounded-weight critical families to the exact interface kernel. These statements do not solve the coupled current-corrector equations inside that kernel.

## Result

In the zero-momentum susceptibility Hilbert space, let $P_m$ project onto Pauli weight $m$ and set

$$
J_M=P_{M+1}\delta P_M,\qquad \delta=i[H,\cdot],\qquad M\ge1.
$$

The interface is a bounded orthogonal sum of finite weighted Boolean raising maps. Its nonzero singular spectrum is a finite set independent of occupied-site separation. In particular,

$$
\boxed{
\|J_Mv\|\ge \underline\kappa_M\operatorname{dist}(v,\ker J_M),
\qquad
\underline\kappa_M=2^{\,1-\lfloor(2M-1)/5\rfloor}>0,
\quad v\in P_M\mathcal H.
}
\tag{1}
$$

A safe general upper bound is

$$
\boxed{\|J_M\|\le\sqrt2(M+2).}
\tag{2}
$$

Neither bound is claimed sharp. In particular, the sharp weight-four norm from the [earlier interface note](weight-interface-coercivity.md) is not extrapolated to higher weight.

There is an explicitly specified finite rational polynomial $p_M$ such that

$$
\Pi_M=p_M(J_M^\dagger J_M)
$$

is the orthogonal projection onto $\ker J_M$ within $P_M\mathcal H$. Applied to a finite word combination, this projection only rearranges occupied $Z$ sites among the nearest neighbors of the existing active sites. Its support interval grows by at most one site at each end.

## Boundary catalog

Only an Ising-bond commutator can raise Pauli weight. At each active $X/Y$ site use the orthonormal basis

$$
e_\sigma=(X+i\sigma Y)/\sqrt2,\qquad i[Z,e_\sigma]=2i\sigma e_\sigma,
\qquad \sigma\in\{+1,-1\}.
$$

The active sites, their charges, and every spectator occupancy outside a nonzero birth slot are preserved by $J_M$. At an inactive neighbor $y$ the birth coefficient is $2i s_y$, where

$$
s_y=\sum_{x\text{ active},\ |x-y|=1}\sigma_x\in\{0,\pm1,\pm2\}.
$$

Zero-coefficient slots have frozen occupancy. Signs of nonzero coefficients can be removed by a diagonal unitary on the boundary-subset basis. A block with $z$ occupied nonzero slots therefore has the form

$$
J_{\rm block}=2iU_{\alpha,z},\qquad
U_{\alpha,z}|S\rangle=\sum_{i\notin S}\alpha_i|S\cup\{i\}\rangle,
\qquad |S|=z,\quad \alpha_i\in\{1,2\}.
\tag{3}
$$

Anchor at the leftmost active site to identify these blocks. This relabels translation orbits unitarily and makes distinct active/spectator data orthogonal. Pure $Z$ words have no active site and lie in the kernel.

The exact catalog, up to permutation of slots, is

$$
\boxed{
\alpha=1^{2N}2^c,\qquad
N\ge1,\quad c,z\ge0,\quad z\le b:=2N+c,\quad N+c+z\le M.
}
\tag{4}
$$

To prove necessity, consider consecutive active sites. A gap of one contributes no slot. A gap of two contributes one weight-two slot for equal charges or one frozen zero slot for opposite charges. A gap of at least three contributes two distinct weight-one slots. There are also two exterior weight-one slots. Thus $N$ is one plus the number of long gaps, while $c$ counts equal-charge gaps of length two. If there are $a$ active sites, then $N+c\le a$, and the weight constraint gives $a+z\le M$.

Conversely, every triple in (4) occurs. Take $a=N+c$ equally charged active sites, with $N-1$ long gaps and $c$ gaps of length two. Occupy any $z$ of their nonzero slots and add $M-a-z$ frozen $Z$ spectators sufficiently far away. This realizes the entire Boolean level, not merely one column of its matrix.

There are at most $\binom{M+2}{3}$ triples before the condition $z\le b$ is imposed. No separation cutoff or exhaustive spatial matrix grid is needed. Each listed block is finite, and only finitely many matrix types occur, although their spatial multiplicities are infinite.

## Explicit gap

For a boundary subset $S$, define a positive diagonal matrix on level $\ell$ by

$$
D_\ell|S\rangle=\left(\prod_{i\in S}\alpha_i\right)|S\rangle,
\qquad |S|=\ell.
$$

Then

$$
U_{\alpha,z}=D_{z+1}U_{1,z}D_z^{-1}.
\tag{5}
$$

The uniform Boolean raising map has positive squared singular values

$$
(z+1-j)(b-z-j),\qquad
0\le j\le\min(z,b-z-1).
\tag{6}
$$

For completeness, let $U=U_1$ and $L=U^\dagger$. Their commutator on level $\ell$ is $[L,U]=b-2\ell$. Starting with $h\in\ker L$ at level $j$, induction gives

$$
LU^rh=r(b-2j-r+1)U^{r-1}h.
$$

The orthogonal raising-chain decomposition, obtained from each level's splitting into $\operatorname{ran}U$ and $\ker L$, gives (6) at level $z$. Thus for $0\le z<b$,

$$
\sigma_{\min}^+(U_{1,z})=\sqrt{1+|b-2z-1|},
\qquad
\operatorname{rank}U_{1,z}
=\min\left\{\binom bz,\binom b{z+1}\right\}.
\tag{7}
$$

The rank formula also holds for weighted raising by (5). The map at $z=b$ is zero and contributes no positive singular value.

For invertible square matrices on the two sides of a rectangular matrix, its smallest positive singular value is bounded below by the product of the three corresponding lower singular values. This remains true when the rectangular matrix has a kernel: apply the best rank-$(r-1)$ approximation characterization of its $r$th singular value to the inverse product, where $r$ is its rank.

For (5), the largest diagonal entry of $D_z$ is $2^{\min(z,c)}$, and the smallest diagonal entry of $D_{z+1}$ is $2^{\max(0,z+1-2N)}$. Consequently each nonzero block obeys the more specific estimate

$$
\sigma_{\min}^+(J_{\rm block})
\ge2^{1-d}\sqrt{1+|2N+c-2z-1|},
\qquad
d=\min(z,c)-\max(0,z+1-2N).
\tag{8}
$$

The exponent satisfies $d\le z$, $d\le c$, and $d\le2N-1$. Hence

$$
M\ge z+c+N\ge2d+\frac{d+1}{2},
\qquad
d\le\left\lfloor\frac{2M-1}{5}\right\rfloor.
$$

Using the square-root factor in (8) only through its lower bound one proves (1). This estimate is uniform over all active patterns, frozen spectators, and separations. It deteriorates with $M$ and supplies no gap uniform over unbounded Pauli weight.

## Norm bound

The Gram matrix $U_{\alpha,z}^\dagger U_{\alpha,z}$ has nonnegative entries. For the row indexed by $S$, write

$$
w=\sum_{i\in S}\alpha_i,\qquad A=\sum_i\alpha_i=2(N+c).
$$

Its row sum is exactly

$$
\sum_{i\notin S}\alpha_i^2+w(A-w).
$$

Since $\alpha_i^2\le2\alpha_i$, $A\le2(M-z)$, and $w\le2z$, this is at most

$$
(w+2)(A-w)
\le2(w+2)(M-w)
\le\frac{(M+2)^2}{2}.
$$

The operator norm of this symmetric nonnegative Gram matrix is bounded by its largest row sum. Multiplying by the factor four from (3) proves (2).

## Polynomial projection

For a nonzero catalog map $B=U_{1^{2N}2^c,z}$, let

$$
d_B=\binom bz,\qquad
r_B=\min\left\{\binom bz,\binom b{z+1}\right\},\qquad
q_B(x)=x^{-(d_B-r_B)}\det(xI_{d_B}-4B^\mathsf TB).
$$

The rank formula proves that $q_B$ is an integer polynomial with $q_B(0)\ne0$. Define the finite rational polynomial

$$
\boxed{
p_M(x)=\prod_{\substack{(N,c,z)\text{ satisfying }(4)\\ z<2N+c}}
\frac{q_B(x)}{q_B(0)}.
}
\tag{9}
$$

It equals one at zero and vanishes on every nonzero eigenvalue of every block Gram matrix. The orthogonal direct-sum decomposition therefore proves $p_M(J_M^\dagger J_M)=\Pi_M$. Repeated roots cause no problem because the Gram operator is self-adjoint. Formula (9) is a finite specification of the projector; it does not require diagonalizing or numerically sampling the catalog. A crude degree bound is $\binom{M+2}{3}2^{2M}$.

The kernel itself has a simple block description:

$$
\ker U_{\alpha,z}=D_z\ker U_{1,z},\qquad
\dim\ker U_{\alpha,z}
=\max\left\{0,\binom bz-\binom b{z+1}\right\}.
\tag{10}
$$

Thus nontrivial active blocks have a kernel exactly when $2z\ge b$, including the saturated zero map at $z=b$. These kernels coexist with the pure-$Z$ kernel.

The locality assertion is stronger than a bound obtained by counting polynomial factors. Every power of $J_M^\dagger J_M$ preserves the active sites, their charges, and the frozen spectators. It only moves occupancy within their fixed nearest-neighbor slots. Those slots lie inside the original support interval enlarged by one site at each end. Therefore the same support bound holds for $\Pi_M$, regardless of the degree in (9). In the ordinary Pauli basis the projection has rational coefficients and preserves real coefficients, reflection symmetry, and linear $Y$ parity, because $J_M^\dagger J_M$ has these symmetries.

## Critical-family reduction

Let $M\ge2$, so the current $j$ belongs to $P_{\le M}\mathcal H$, and write

$$
\Gamma_M=P_{<M}+\Pi_M P_M,\qquad
\delta_{\mathrm L,M}=P_{\le M}\delta P_{\le M}.
$$

The compressed generator is bounded independently of spatial separation. A Pauli word of weight at most $M$ has at most $M$ nonzero onsite contributions per field and at most $2M$ adjacent bonds. Applying the row/column sum bound to its real skew-symmetric matrix gives

$$
B_M:=\|\delta_{\mathrm L,M}\|
\le2M(|g|+|h|+2).
\tag{11}
$$

For any $a=P_{\le M}a$, put $r=j-\delta a$ and $a_0=\Gamma_Ma$. Orthogonality of the weight decomposition gives

$$
r_{\mathrm L}=j-\delta_{\mathrm L,M}a,\qquad r_{\mathrm H}=-J_M P_Ma.
$$

Set $d=a-a_0$. Equations (1) and (9) imply

$$
\|d\|\le\underline\kappa_M^{-1}\|r_{\mathrm H}\|,
\qquad J_M P_Ma_0=0,\qquad \|a_0\|\le\|a\|.
$$

The new residual is entirely low weight and equals $r_{\mathrm L}+\delta_{\mathrm L,M}d$. Therefore

$$
\boxed{
\|j-\delta a_0\|
\le C_M\|j-\delta a\|,
\qquad
C_M=\sqrt{1+(B_M/\underline\kappa_M)^2}.
}
\tag{12}
$$

Existence of bounded-weight vanishing-residual families is consequently equivalent to existence within $\operatorname{ran}\Gamma_M$. The same equivalence holds for the critical upper-bound property

$$
\sup_{0<\eta<\eta_0}
\left[\eta\|a_\eta\|^2+\eta^{-1}\|j-\delta a_\eta\|^2\right]<\infty.
$$

Projection increases that bound by at most $C_M^2$. It does not preserve an optimal asymptotic constant or prove a matching primal-dual limit. For a critical family, $\|a_\eta-\Gamma_Ma_\eta\|=O(\sqrt\eta)$ at fixed $M$. Finite local trials remain finite local trials, with the support enlargement already stated.

## Remaining obstruction

The separation-dependent singular-value issue is finite algebra at every fixed weight. The unresolved content is whether the lower-weight equations coupled to the explicit interface kernel can approximate the current. The kernel is large and need not be invariant under the onsite fields or the compressed low generator. Pure-$Z$ words are one source of kernel vectors; for $M\ge3$, a single active site with both neighbors occupied and the remaining $Z$ spectators far away supplies another.

Interface coercivity alone gives no current residual floor. Lower-weight primitives already lie in $\operatorname{ran}\Gamma_M$ and can have nonzero overlap of their derivative with the current. The [weight-four local dual](weight-four-current-obstruction.md) and the subsequent [weight-five retuning](weight-five-retuning.md) exclude critical families through $M=5$ by additional coupled equations. The latter gives a precise kernel-compatibility condition for a further continuation; the interface theorem does not solve it.

For unrestricted correctors, high-weight components can cancel the interface output, so (12) cannot be applied to their low part in isolation. No current criticality, all-weight approximation theorem, or diffusion limit follows from this fixed-weight extension.
