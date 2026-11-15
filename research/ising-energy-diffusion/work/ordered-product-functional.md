# Ordered-product stationary functional

Date: 2026-11-15. Status: an exact algebraic quotient of the zero-momentum Ising generator, together with a precise obstruction to turning the simplest finite-ring lifts into fixed-weight dual certificates. This does not prove or disprove an obstruction at every fixed Pauli weight.

## Result

For an anchored Pauli word $W=P_0P_1\cdots P_{r-1}$, define a matrix-valued linear map by multiplying its letters in reverse spatial order:

$$
\mathcal M(W)=P_{r-1}\cdots P_1P_0\in M_2(\mathbb C).
$$

Identity gaps have no effect. The map respects common translation and hence is well defined on the finite zero-momentum density space. It is a linear map of density vectors, not an algebra homomorphism from the spin chain.

With $F=gX+hZ$ and $\delta=i[H,\cdot]$, the exact intertwining relation is

$$
\boxed{\mathcal M\delta=i[F,\mathcal M(\cdot)].}
\tag{1}
$$

In particular the two real stationary functionals

$$
\Phi_I(W)=\frac12\operatorname{Im}\operatorname{tr}\mathcal M(W),
\qquad
\Phi_F(W)=\frac12\operatorname{Im}\operatorname{tr}[\mathcal M(W)F]
\tag{2}
$$

obey $\Phi_I\delta=\Phi_F\delta=0$. They are defined first on individual Hermitian Pauli words and extended linearly to real coefficient vectors; their complex-linear extensions are obtained by extending those real coefficients, rather than taking the imaginary part of a complex coefficient sum.

The current-coupled functional reproduces the field-stationary two-body seed of the [weight-four witness](weight-four-current-obstruction.md). However, it is unbounded already on the weight-two separation space. Thus this finite auxiliary quotient supplies an exact formal stationary object, not a finite or Hilbert-space dual at any fixed weight containing the current.

Direct unfolding of a finite-ring conserved translation witness has a separate defect: its wrapped adjacent-current coefficient creates a unique weight-three exterior output. Increasing the ring size or truncating its Pauli weight does not remove that defect. A successful use of the ring construction would require retuning the spatial-gap coefficients.

## Intertwining proof

The onsite terms are immediate from the product rule. For the same matrix $F$ at every site,

$$
\sum_iP_{r-1}\cdots P_{i+1}\,i[F,P_i]\,P_{i-1}\cdots P_0
=i[F,\mathcal M(W)].
\tag{3}
$$

For the Ising interaction, assign

$$
s_i=\begin{cases}
+1,&P_i\in\{I,Z\},\\
-1,&P_i\in\{X,Y\},
\end{cases}
\qquad ZP_iZ=s_iP_i.
$$

Consider a bond between sites $i,i+1$, filling all sites outside the word by identity. Its two product orders give, inside the reverse product,

$$
(ZP_{i+1})(ZP_i)=s_{i+1}P_{i+1}P_i,
\qquad
(P_{i+1}Z)(P_iZ)=s_iP_{i+1}P_i.
$$

All other factors retain their order. Consequently

$$
\mathcal M\bigl(i[Z_iZ_{i+1},W]\bigr)
=i(s_{i+1}-s_i)\mathcal M(W).
\tag{4}
$$

Summing over every overlapping bond, including both exterior bonds, telescopes to zero:

$$
\sum_{i=-1}^{r-1}(s_{i+1}-s_i)=s_r-s_{-1}=1-1=0.
$$

Equations (3)–(4) prove (1). Keeping the exterior bonds is essential. Taking the trace against any matrix commuting with $F$ gives a stationary algebraic functional. Among real Hermitian matrices this commutant is $\operatorname{span}_{\mathbb R}\{I,F\}$ when $F\ne0$, giving (2).

Both functionals have the dual's required symmetries. Reflection reverses the factor order, so $\mathcal M(\mathscr RW)=\mathcal M(W)^\dagger$; the imaginary trace changes sign. Complex conjugation of the Pauli matrices multiplies a word by $(-1)^{\#Y}$, while $I,F$ are real. Therefore the same functionals are odd under linear $Y$ parity. These statements concern the algebraic coefficient functionals and do not assert that they have Hilbert-space representatives.

## The current seed and its gap obstruction

For every separation $r\ge1$, let

$$
j_r=Y_0Z_r-Z_0Y_r,
\qquad k_r=X_0Y_r-Y_0X_r.
$$

Pauli multiplication gives

$$
\Phi_I(j_r)=\Phi_I(k_r)=0,
\qquad
\Phi_F(j_r)=-2g,
\qquad \Phi_F(k_r)=-2h.
\tag{5}
$$

Thus $-\Phi_F/g$ has two-body Pauli coefficients

$$
j_r+\frac hg k_r
$$

at every separation. At $r=1$ this is exactly the nearest-neighbor seed $j_0+(h/g)(XY-YX)$ of the finite weight-four certificate, with the earlier notation $j_0=YZ-ZY$. The complete weight-two component of that finite witness also has a separated $YIZ-ZIY$ term. The formal functional fixes no decay of its own coefficients as the gap grows.

Distinct $j_r$ are orthogonal and have norm squared two. Hence

$$
b_L=\frac1{\sqrt{2L}}\sum_{r=1}^Lj_r,
\qquad \|b_L\|=1,
\qquad |\Phi_F(b_L)|=|g|\sqrt{2L}\longrightarrow\infty.
\tag{6}
$$

No bounded functional on the weight-two Hilbert space can agree with $\Phi_F$. Any combination $\alpha\Phi_I+\beta\Phi_F$ that has nonzero current overlap has $\beta\ne0$, and the same test proves its unboundedness. Therefore the entire current-coupled stationary class supplied by this two-dimensional quotient fails to provide a Riesz vector on every cutoff $P_{\le M}\mathcal H$ with $M\ge2$.

This is stronger than observing that an untruncated formal series has many terms. Its coefficients already fail square summability within a single fixed weight. Truncating the constant current coefficient at separation $L$ produces a squared norm at least proportional to $L$, while leaving a nonzero boundary defect. A fixed-weight residual floor cannot be inferred by taking that truncation limit.

## Relation to the conserved translation witness

Let $T_N$ translate an $N$-site ring and set $S_N=(T_N-T_N^\dagger)/(2i)$. The single-cycle trace identity in [the translation-current obstruction](translation-current-obstruction.md) gives, for a fixed local Pauli word embedded in a sufficiently large ring,

$$
\tau_N(WT_N)=2^{-N}\operatorname{tr}\mathcal M(W).
$$

Thus

$$
\Phi_I(W)=2^{N-1}\tau_N(WS_N).
\tag{7}
$$

There is also an exact asymptotic relation to the energy-weighted witness. Every Hamiltonian term whose support is outside the fixed support interval of $W$ contributes one of the matrices $I,gX,hZ$ to the cyclic trace. There are $N+O_W(1)$ such terms of each type, while the omitted contact terms have bounded total number. Therefore

$$
\tau_N(WH_NT_N)
=N2^{-N}\operatorname{tr}[\mathcal M(W)(I+F)]
+O_W(2^{-N}),
$$

$$
\boxed{
\Phi_I(W)+\Phi_F(W)
=\lim_{N\to\infty}\frac{2^{N-1}}N\tau_N(WH_NS_N).}
\tag{8}
$$

The ring observables $S_N$ and $H_NS_N$ commute with $H_N$. This supplies a second derivation of stationarity for the limiting functionals. It also identifies why their nonzero current overlap is compatible with the exponentially weak finite-ring susceptibility bound: the rescaling in (7)–(8) does not produce a bounded infinite-volume functional.

## Wrapped-current defect of direct unfolding

The limitation can be made local and exact before taking a limit. Let $Q_N$ be any translation-invariant, reflection-odd Hermitian ring operator, with $N\ge3$, and suppose

$$
c_N:=\tau_N(Q_NY_0Z_1)\ne0.
$$

Reflection and translation imply

$$
\tau_N(Q_NZ_0Y_1)=-c_N,
\qquad
\tau_N(Q_NY_0Z_{N-1})=-c_N.
\tag{9}
$$

In particular $\tau_N(Q_Nj_N)=2Nc_N$. Every ring conserved witness with nonzero current overlap can be projected to this reflection sector without losing that overlap.

Define direct interval unfolding by expanding $Q_N$ in its $N$-site Pauli basis, discarding the identity, removing identity endpoints from each word, and adding coefficients of identical anchored words. Denote this finite density vector by $U_NQ_N$. The full-span word $YI^{N-2}Z$ has only one placement in the interval, so its coefficient is exactly $-c_N$. Meanwhile the adjacent $YZ$ coefficient is $(N-1)c_N$.

The left exterior Ising bond applied to $YI^{N-2}Z$ produces

$$
2ZXI^{N-2}Z.
$$

This output has span $N+1$ and Pauli weight three. It has a unique preimage among inputs of span at most $N$: a right exterior extension would require the output's penultimate letter to be $X$ or $Y$, whereas it is $I$. Onsite and interior-bond terms cannot increase span to $N+1$. Hence

$$
\boxed{
\langle ZXI^{N-2}Z,\delta(U_NQ_N)\rangle=-2c_N\ne0.}
\tag{10}
$$

Thus direct interval unfolding of a current-coupled ring charge never satisfies $P_{\le M}\delta w=0$ for $M\ge3$, irrespective of how large $N$ is. Truncating the unfolded vector to weight at most $M+1$ does not fix this: the unique preimage in (10) has weight two and remains present. The same defect occurs for the coefficient-normalized lift that assigns each anchored word its individual ring trace instead of summing its interval placements.

Cutting each cyclic word at its largest empty gap is a different prescription and avoids this particular long-gap coefficient, but it is not automatically an intertwiner. A local creation or contraction can change the largest gap; the ring equation then moves between cyclic cuts that represent distinct infinite-chain translation classes. A proof for that prescription would have to retain and cancel those changes of cut. No such cancellation is established here.

The conclusion is deliberately limited. Equation (10) excludes direct unfolding of a single current-coupled ring charge, including the previously used $H_Nf(T_N)$ family. It does not exclude retuned combinations with zero-current boundary corrections or a construction that changes the spatial-gap coefficients. Such retuning is precisely what the finite-weight dual problem still requires.

## Scope for a fixed-weight induction

The ordered-product quotient explains an exact algebraic stationary seed and its connection to conserved translation observables. It also identifies two failures of a direct induction from those observables: unboundedness in the gap direction, and an explicit low-weight seam under finite-ring unfolding.

Neither failure proves that a finite dual ceases to exist at some weight. The [weight-four certificate](weight-four-current-obstruction.md) and the subsequent [weight-five retuning](weight-five-retuning.md) show that suitable coefficient retuning can produce bounded local duals at those two cutoffs. The quotient gives a structural comparison object for further retuning, but no uniform norm bound, finite-support induction, or conclusion for every fixed weight follows from it alone. No numerical probe or new source search was used for this note.
