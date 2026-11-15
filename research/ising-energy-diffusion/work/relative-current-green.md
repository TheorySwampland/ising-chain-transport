# A spatial Green bound for the relative-current channel

The contact primitive strengthens the relative-current source estimate to an operator inequality on coefficient space. This retains cancellations between coefficients and interpolates between a fixed-separation $O(\rho)$ bound and a bound uniform in separation. It concerns only the relative-current channel, not the entire balanced descendant sector.

## Channel and boundary condition

Use the symmetric energy density and local current from [relative-current-bound.md](relative-current-bound.md). For $r\ge4$ set

$$
P_r=e_0e_r,\qquad
\mathcal D_r=j_0e_r-e_0j_{r+1},
\qquad \delta_0P_r=\mathcal D_r-\mathcal D_{r-1}.
$$

The [Jordan contact calculation](relative-current-contact.md) supplies centered local vectors $B_r$ such that

$$
B_r=\tfrac12P_0+\sum_{m=1}^rP_m,
\qquad \delta_0B_r=\mathcal D_r,
$$

where $P_m=\{e_0,e_m\}/2$ at overlapping separations and its trace component is removed. Only $B_4$ is needed here. The [exact contact archive](relative-contact-check.json) gives

$$
\|B_4\|^2=\frac{7242280969285469}{128000000000000}.
$$

Index the separated channel by $n\ge0$ and write

$$
\mathcal D f=\sum_{n\ge0}f_n\mathcal D_{n+4},
\qquad
A^2=4g^2\chi,\qquad B^2=\|B_4\|^2+\chi^2.
\tag{1}
$$

Here $A,B$ are positive scalar constants, not operators. The exact Gram theorem gives $\|\mathcal D f\|\le A\|f\|_2$ and $\|\sum_{r\ge5}h_rP_r\|\le\chi\|h\|_2$.

For $w\in D(\delta_0)$, put $F_n=\langle\mathcal D_{n+4},w\rangle$. Define the one-sided Dirichlet difference

$$
(\nabla_DF)_0=F_0,\qquad
(\nabla_DF)_n=F_n-F_{n-1}\quad(n\ge1).
$$

The contact and continuity identities imply

$$
F_0=-\langle B_4,\delta_0w\rangle,
\qquad
F_n-F_{n-1}=-\langle P_{n+4},\delta_0w\rangle.
$$

Consequently

$$
\boxed{\|F\|_2\le A\|w\|,
\qquad \|\nabla_DF\|_2\le B\|\delta_0w\|.}
\tag{2}
$$

The boundary entry $F_0$ is essential. Retaining only differences between adjacent separated coordinates would instead produce a Neumann problem and lose the fixed-separation $O(\rho)$ information.

## Positive operator comparison

Let $\Delta_D=\nabla_D^\dagger\nabla_D$. On $\ell^2(\mathbb N_0)$ it is the nearest-neighbor Laplacian with diagonal $2$, off-diagonal $-1$, and a zero boundary value at index $-1$. For every $\rho>0$ and $f\in\ell^2$,

$$
\boxed{
\left\langle\mathcal D f,\frac{\rho}{\rho^2+L_0^2}\mathcal D f\right\rangle
\le\left\langle f,
\left(\frac\rho{A^2}I+\frac{\Delta_D}{\rho B^2}\right)^{-1}f
\right\rangle.}
\tag{3}
$$

Indeed, for the vector $F=\mathcal D^\dagger w$, (2) bounds the positive denominator in the Abel Rayleigh quotient from below:

$$
\rho\|w\|^2+\rho^{-1}\|\delta_0w\|^2
\ge\frac\rho{A^2}\|F\|_2^2
+\frac1{\rho B^2}\|\nabla_DF\|_2^2.
$$

Relaxing the quotient's supremum from realizable $F$ to all $\ell^2$ vectors proves (3). In operator form this is a positive-form upper bound on $\mathcal D^\dagger[\rho/(\rho^2+L_0^2)]\mathcal D$. It makes no assumption about time-dependent separation or independent propagation.

## Explicit Green kernel

Set

$$
\mu=\frac{\rho B}{A},\qquad
q_\mu=\frac{2+\mu^2-\mu\sqrt{\mu^2+4}}2\in(0,1).
$$

The right side of (3) has kernel

$$
\boxed{
K_\rho(i,j)=
\frac{\rho B^2}{\mu\sqrt{\mu^2+4}}
\left(q_\mu^{|i-j|}-q_\mu^{i+j+2}\right),
\qquad i,j\ge0.}
\tag{4}
$$

This follows by solving the homogeneous second-order recurrence for $\Delta_D+\mu^2$ and subtracting the image at index $-j-2$ to enforce the boundary condition. The diagonal recurrence has unit jump, fixing the denominator $\mu\sqrt{\mu^2+4}$.

The kernel is nonnegative entrywise and positive as an operator. Its norm is at most $A^2/\rho$. For fixed indices, the small-frequency behavior is

$$
\frac{K_\rho(i,j)}\rho\longrightarrow
B^2\min(i+1,j+1).
\tag{5}
$$

The exact upper bounds

$$
K_\rho(i,i)\le\rho B^2(i+1),
\qquad
K_\rho(i,j)\le\frac{AB}{2}
$$

show the two regimes explicitly. For a single source $\mathcal D_r$, (3) gives

$$
m_{\mathcal D_r}(\rho)
\le\min\{\rho B^2(r-3),AB/2\}.
$$

The earlier uniform constant $2g\chi^{3/2}$ and the exact individual primitive bound $\rho\|B_r\|^2$ can be smaller. Equation (3) is useful because it controls the entire coefficient quadratic form, including sign cancellations, rather than because its scalar constants are optimal.

## Cumulative-coefficient control

For a finite coefficient sequence let

$$
H_n=\sum_{j\ge n}f_j.
$$

The zero-mass Dirichlet Green form is

$$
\sum_{i,j\ge0}\overline f_i\min(i+1,j+1)f_j
=\sum_{n\ge0}|H_n|^2.
$$

By positive resolvent ordering, (3) therefore implies

$$
\boxed{m_{\mathcal D f}(\rho)
\le\rho B^2\|H\|_2^2.}
\tag{6}
$$

This extends to every $f$ admitting a square-summable cumulative sequence $H$ with $f_n=H_n-H_{n+1}$. No zero-sum condition is needed: $H_0$ is absorbed by the contact primitive. In fact

$$
b_f=H_0B_4+\sum_{n\ge1}H_nP_{n+4}
$$

belongs to the generator domain and satisfies $\delta_0b_f=\mathcal D f$, with $\|b_f\|\le B\|H\|_2$. To justify the domain assertion, truncate $H$ at $N$. The primitives converge in Hilbert norm by the packet bound. Compared with the source sum through index $N$, their commutators have endpoint remainder $H_{N+1}\mathcal D_{N+4}$, whose norm is at most $A|H_{N+1}|\to0$; the omitted source tail also converges to zero in norm. Closedness of $\delta_0$ gives the claim.

For a parameter-dependent component $\mathcal D f_\eta$, a sufficient condition on the transfer curve $\rho=\eta^{2/3}$ is consequently

$$
\eta\rho\|H_\eta\|_2^2=O(1).
\tag{7}
$$

The full massive form (3) can be better when cumulative coefficients are not square summable. The coefficient condition (7), or its massive counterpart, has not been derived from the actual first-corrector equation.

## Finite contact extension

Let $\Pi_{\rm sep}$ project onto the closed span of $\mathcal D_r$, $r\ge4$, and let $\Pi_{\rm all}$ include $r=0,1,2,3$ as well. Their difference is the orthogonal projection onto the finite-dimensional space

$$
W=\operatorname{span}\{q_i:0\le i\le3\},
\qquad q_i=(I-\Pi_{\rm sep})\mathcal D_i.
$$

Every $q_i$ has a fixed primitive in $D(\delta_0)$. To see this, its separated projection has coefficients obtained from the half-line Gram matrix

$$
G=4g^2\left[\frac{\chi+1}{2}I
+\frac{\chi-1}{4}(S+S^\dagger)\right].
$$

The overlap sequence of the local $\mathcal D_i$ is finitely supported. Beyond that forcing, $G^{-1}$ has an alternating geometric tail with ratio $-(\sqrt\chi-1)/(\sqrt\chi+1)$. The resulting coefficient sequence has a square-summable cumulative sequence, so (6) and its primitive construction apply. Thus $q_i=\delta_0b_i$ for fixed quasilocal $b_i$.

Choose any independent basis $q_\alpha$ of $W$, let $S_W$ be its Gram matrix, and choose the corresponding primitives $b_\alpha$. The bounded finite-rank map

$$
\mathcal A_c a
=\sum_{\alpha,\beta}b_\alpha(S_W^{-1})_{\alpha\beta}
\langle q_\beta,Ca\rangle,
\qquad C=\mathsf T_-,
$$

satisfies

$$
\boxed{(\Pi_{\rm all}-\Pi_{\rm sep})Ca
=\delta_0\mathcal A_ca.}
\tag{8}
$$

No assumption of independence of all four original contacts is needed; the basis is taken in their actual span. The separated range is closed by its exact Gram lower bound, and adjoining a finite-dimensional space preserves closedness.

If a first-corrector family obeys $\eta\|a_\eta\|^2\le C_J$, then

$$
\boxed{
\eta m_{(\Pi_{\rm all}-\Pi_{\rm sep})Ca_\eta}(\rho)
\le C_J\|\mathcal A_c\|^2\rho.}
\tag{9}
$$

The positive square-root triangle inequality consequently bounds the difference between the square roots of the two weighted projected-source costs by $\sqrt{C_J}\|\mathcal A_c\|\sqrt\rho$. It vanishes as $O(\eta^{1/3})$ on the transfer curve. This conclusion allows the added contact coefficients to grow with the first-corrector norm; their exact derivative structure supplies the suppression.

Completing the channel can materially change its Hilbert-space projection at finite parameters. Such a static change does not by itself identify a leading low-frequency contribution. The weighted bound (9) is the appropriate statement for a critical family, and it still leaves the infinite-channel and orthogonal-complement estimates open.

## Scope

This is a source-channel estimate based on conservation and exact static geometry. It does not contradict the divergent full balanced-channel norm: the relative-current range is only one closed subspace of the relevant symmetry sector. Orthogonal source decomposition is not generally orthogonal in the Abel metric, so response bounds for a channel and its complement must still be combined with the positive square-root triangle inequality.

The saved-trial projection uses the separate Gram inverse of $\mathcal D^\dagger\mathcal D$. That static inverse and the upper Green kernel (4) solve different problems and must not be identified. Neither the projection nor (3) controls the entire descendant outside this channel.

The [implemented decomposition](relative-current-projection.md) retains the exact infinite tail in that static inverse and the finite contact Schur complement. It reports primitive-based source bounds alongside the Hilbert-space fractions. Those finite selected sources do not establish the uniform coefficient estimate (7) for a first-critical family.
