# A finite-ring criterion for the output spectral atom

Date: 2026-11-15. The locality and limit statements below are unconditional for the specified Ising chain. They reduce the invariant weight of the two excluded outputs to a controlled sequence of finite-ring spectral windows. No bound on those windows is proved here. Finite-ring reflection–time-reversal oddness removes simple joint diagonal blocks, but does not provide the required near-gap estimate.

## Result

Let

$$
q_1=XIY+YIX,\qquad q_2=XZY+YZX,
\qquad Ve_i=q_i/\sqrt2,
$$

so $V:\mathbb C^2\to\mathcal H$ is an isometry in the infinite-chain susceptibility Hilbert space. Write $L=[H,\cdot]$ for the zero-momentum self-adjoint generator and

$$
W=V^\dagger\mathbf1_{\{0\}}(L)V.
\tag{1}
$$

On a periodic ring of length $n$, use normalized Hilbert–Schmidt inner product $\langle A,B\rangle_n=2^{-n}\operatorname{Tr}(A^\dagger B)$ and set

$$
Q_{i,n}=\sum_{x=0}^{n-1}\tau_x(q_i),\qquad
V_ne_i=\frac{Q_{i,n}}{\sqrt{2n}},
\qquad L_n=[H_n,\cdot],
$$

$$
M_n(r)=V_n^\dagger\mathbf1_{[-r,r]}(L_n)V_n.
\tag{2}
$$

For sufficiently large $n$, $V_n^\dagger V_n=I_2$ exactly. Then, for **every** positive sequence $r_n\to0$ satisfying $nr_n\to\infty$,

$$
\boxed{W=\lim_{n\to\infty}M_n(r_n)}
\tag{3}
$$

in the two-dimensional operator norm. In particular,

$$
\boxed{P_0V=0\quad\Longleftrightarrow\quad
\|M_n(r_n)\|\longrightarrow0.}
\tag{4}
$$

One can take $r_n=n^{-a}$ for any fixed $0<a<1$, or $r_n=(\log n)/n$. The theorem includes all invariant vectors visible to these outputs, not just finite-support conserved densities. The source is energy orthogonal, and removing the conserved energy direction does not change its zero-momentum spectral measure.

The scale separation $nr_n\to\infty$ is a sufficient locality condition in (3). No claim is made that it is necessary for this particular chain or that the conclusion holds for every window of order $1/n$ or smaller.

## A compact-time comparison

The exact outward Pauli-span coupling has norm

$$
\beta=2\sqrt2
$$

by [support-resolvent-bound.md](support-resolvent-bound.md). Group all spans through three into the initial block. For $R\ge3$, let $P_R$ retain spans at most $R$, let $L_R=P_RLP_R$, and let $B_R=(1-P_R)L P_R$. Only the last shell contributes to $B_R$, whose norm is at most $\beta$.

Fix $\alpha>0$, and define

$$
v_\alpha=2\beta\sinh\alpha,
\qquad
\varepsilon_{\alpha,R}(T)
=\frac{2\beta}{v_\alpha}
 e^{-\alpha(R-3)}(e^{v_\alpha T}-1).
\tag{5}
$$

Whenever $n>2R+2$,

$$
\boxed{
\sup_{|t|\le T}
\left\|V^\dagger e^{itL}V
-V_n^\dagger e^{itL_n}V_n\right\|
\le\varepsilon_{\alpha,R}(T).}
\tag{6}
$$

To prove this, weight exact span $r>3$ by $e^{\alpha(r-3)}$ and the initial block by one. On the finite trial space the weighted skew generator differs from $iL_R$ in norm by at most $v_\alpha$. The within-shell generator commutes with the weight, so its potentially large norm does not enter. The bounded perturbation estimate for its evolution gives

$$
\|B_Re^{itL_R}V\|
\le\beta e^{-\alpha(R-3)}e^{v_\alpha|t|}.
$$

Duhamel's formula then bounds the difference between the infinite evolution of $V$ and this finite trial by

$$
\frac{\beta}{v_\alpha}
 e^{-\alpha(R-3)}(e^{v_\alpha|t|}-1).
$$

An anchored word of span at most $R+1$ maps isometrically to $n^{-1/2}$ times its translated ring sum when $n>2R+2$. The ring commutator on a span-$R$ trial agrees exactly with the local commutator through span $R+1$. Therefore the same trial has the same residual norm on the ring, and the same Duhamel bound applies. Comparing both evolutions with the common trial proves (6). All weighted manipulations occur on a finite space; no unbounded-weight domain assumption is used.

For a target error $\epsilon>0$, one explicit choice is

$$
R(T,\epsilon)=3+\left\lceil
\frac{[v_\alpha T+\log(2\beta/(v_\alpha\epsilon))]_+}{\alpha}
\right\rceil,
\qquad n\ge2R(T,\epsilon)+3.
\tag{7}
$$

Thus compact-time comparison needs $n=O(T+\log(1/\epsilon))$. In particular polynomial accuracy in $T$ requires only linear growth in $T$, with an additive logarithmic buffer. This differs from the infinite-time Laplace coefficient bridge in [excluded-source-spectral-criterion.md](excluded-source-spectral-criterion.md).

## Mean-ergodic matrix and a finite certificate

Define the canonical time average and its positive matrix

$$
A_T=\frac1T\int_0^T e^{itL}\,dt,
\qquad F_T=V^\dagger A_T^\dagger A_TV
=V^\dagger f_T(L)V,
$$

$$
f_T(\omega)=\left[\frac{\sin(\omega T/2)}{\omega T/2}\right]^2,
\qquad f_T(0)=1.
\tag{8}
$$

Define $F_{T,n}$ in the same way on the ring. Spectral calculus gives

$$
0\preceq W\preceq F_T\preceq I_2,
\qquad F_T\longrightarrow W
\tag{9}
$$

in matrix norm. This is the mean-ergodic theorem on the selected two-source space. The triangular correlation representation is

$$
F_T=\frac1{T^2}\int_{-T}^T(T-|t|)
 V^\dagger e^{itL}V\,dt.
$$

Its nonnegative weights integrate to one. Consequently (6) gives

$$
\|F_T-F_{T,n}\|\le\varepsilon_{\alpha,R}(T),
\qquad
\boxed{W\preceq F_{T,n}+\varepsilon_{\alpha,R}(T)I_2.}
\tag{10}
$$

This is a rigorous finite-ring upper certificate for the entire invariant Gram matrix. Choosing (7) with an error tending to zero also gives

$$
W=\lim_{T\to\infty}F_{T,n(T)}.
\tag{11}
$$

At each fixed ring, $F_{T,n}$ instead converges to $M_n(0)$ as $T\to\infty$. Exchanging that limit with the thermodynamic limit is not justified by (10).

## Proof of the shrinking-window limit

Two elementary positive-filter inequalities suffice. For every $r,T>0$,

$$
F_{T,n}\preceq M_n(r)+\frac4{T^2r^2}I_2.
\tag{12}
$$

For $0<a<2\pi$, taking $T=a/r$ also gives

$$
c_aM_n(r)\preceq F_{a/r,n},
\qquad c_a=\left[\frac{\sin(a/2)}{a/2}\right]^2.
\tag{13}
$$

The first inequality uses $f_T\le1$ inside the window and $f_T\le4/(T^2r^2)$ outside. The second uses the minimum of $f_{a/r}$ on $[-r,r]$.

For a fixed $\alpha>0$, set

$$
R_n=\left\lfloor\frac{n-3}{2}\right\rfloor,
\qquad T_n=\theta n,
\qquad 0<\theta<\frac{\alpha}{2v_\alpha}.
$$

Then (5) gives $\varepsilon_{\alpha,R_n}(T_n)\to0$ exponentially. Equations (9), (10), and (12) imply

$$
W\preceq M_n(r_n)+
\left[\varepsilon_{\alpha,R_n}(T_n)+\frac4{T_n^2r_n^2}\right]I_2.
\tag{14}
$$

Both error terms vanish when $nr_n\to\infty$.

Conversely, fix $0<a<2\pi$. The shorter time $a/r_n$ tends to infinity and is eventually smaller than $T_n$. Equations (6), (9), and (13) imply that every subsequential matrix limit $X$ of $M_n(r_n)$ satisfies $c_aX\preceq W$. Such limits exist because $0\preceq M_n(r_n)\preceq I_2$. Equation (14) gives $W\preceq X$. Letting $a\downarrow0$ yields $X=W$. All subsequences have the same limit, proving (3).

## What reflection and time reversal remove

Let $T_n$ be ring translation and let $\mathcal K_n$ be complex conjugation in the spin-$Z$ basis. The antiunitary

$$
\Theta_n=\mathscr R_n\mathcal K_n
$$

satisfies $\Theta_n^2=1$, commutes with $H_n$, and sends $T_n$ to $T_n^{-1}$. Its anti-linearity makes it preserve each momentum eigenspace. Both $Q_{i,n}$ commute with translation and are odd under $\Theta_n$.

Choose a $\Theta_n$-real basis within each joint energy-momentum block. The restriction of a Hermitian $Q_{i,n}$ to that block is then purely imaginary and antisymmetric. Thus a one-dimensional joint $(E,p)$ block has zero diagonal restriction. A degenerate joint block can still have a nonzero antisymmetric restriction. The degeneracy between different momenta is irrelevant because the sources commute with translation.

Let $\Pi_{E,p}$ denote the joint spectral projection. The exact, basis-independent window matrix is

$$
\boxed{
M_n(r)_{ij}=\frac1{2n\,2^n}
\sum_{\substack{p,E,E'\\|E-E'|\le r}}
\operatorname{Tr}\!\left[
(\Pi_{E,p}Q_{i,n}\Pi_{E',p})^\dagger
(\Pi_{E,p}Q_{j,n}\Pi_{E',p})
\right].}
\tag{15}
$$

It is real symmetric and positive semidefinite. If every joint $(E,p)$ level is simple, $M_n(0)=0$. This does not bound (15) at nonzero $r$. Neither all-ring simplicity nor a suitable window estimate is established here for the fixed chain.

For example, conditional on such simplicity, (4) says that absence of the infinite output atom is equivalent to vanishing of the normalized **off-diagonal** sum in (15) over $0<|E-E'|\le r_n$, with $r_n\to0$ and $nr_n\to\infty$. The trace bound

$$
\frac1{2n\,2^n}
\sum_{\substack{m,l:\ p_m=p_l\\|E_m-E_l|\le r_n}}
\left(|(Q_{1,n})_{ml}|^2+|(Q_{2,n})_{ml}|^2\right)
\longrightarrow0
\tag{16}
$$

is sufficient and, in this two-dimensional setting, equivalent to the matrix norm condition. Without simplicity, the same formula must retain the exactly degenerate terms as written. Arbitrarily small gaps are allowed if their total source weight is small. A lower bound on every many-body gap is not required.

## A quantitative window condition

A uniform finite-ring gap-weight estimate also transfers an exponent. Choose $n(T)$ using (7), with a polynomially small locality error $\epsilon_{\rm loc}(T)$; then $n(T)=O(T)$. Suppose that, for some $0<\alpha_0<2$, $b\ge0$, $r_0>0$, and every sufficiently large $T$,

$$
M_{n(T)}(r)\preceq
\bigl[C\,n(T)^b r^{\alpha_0}+\epsilon_T\bigr]I_2,
\qquad T^{-1}\le r\le r_0.
\tag{17}
$$

This is a hypothesis on the specified matrix elements, not on level statistics. Splitting the Fejér integral into $|\omega|\le T^{-1}$, dyadic bands, and $|\omega|\ge r_0/2$ gives

$$
F_T\preceq
\left[
C_{\alpha_0}C\,n(T)^bT^{-\alpha_0}
+\frac{19}{3}\epsilon_T
+\frac{16}{r_0^2T^2}
+\epsilon_{\rm loc}(T)
\right]I_2,
$$

$$
C_{\alpha_0}=1+\frac{4\,2^{\alpha_0}}{1-2^{\alpha_0-2}}.
\tag{18}
$$

Indeed, on the band $2^\ell/T<|\omega|\le2^{\ell+1}/T$, use $f_T\le4\,2^{-2\ell}$ and the cumulative bound (17) at its upper endpoint. The geometric sum gives $C_{\alpha_0}$; the accumulated $\epsilon_T$ coefficient is $1+4\sum_{\ell\ge0}2^{-2\ell}=19/3$.

For the infinite-chain window $M(r)=V^\dagger\mathbf1_{[-r,r]}(L)V$, (13) with $a=1$ gives

$$
M(T^{-1})\preceq c_1^{-1}F_T.
\tag{19}
$$

Consequently, if $\gamma=\alpha_0-b>0$ and both errors in (18) are $O(T^{-\gamma})$, then

$$
\boxed{M(r)=O(r^\gamma),\qquad 0<\gamma<2.}
\tag{20}
$$

Any positive $\gamma$ excludes the output atom. The corresponding output Abel matrix satisfies

$$
V^\dagger\frac{\eta}{\eta^2+L^2}V
=O(\eta^{\gamma-1}),
$$

so $\gamma=1$ gives a bounded response and $\gamma>1$ gives a vanishing response. The same dyadic spectral split proves this last estimate. These are conditional consequences of (17), not measured or proved exponents for the Ising sources.

## Remaining estimate

The actual finite-volume task is now specific: prove a bound on the two-source weighted sum (15), either vanishing in one window sequence allowed by (3), or with the quantitative range and constants in (17). The antiunitary identity removes exact simple diagonals but says nothing quantitative about the remaining near-gap weight. The criterion can tolerate exponentially small gaps; their total normalized source matrix-element weight is what matters.

Equation (10) also provides a finite certificate without diagonalizing the ring: compute the positive Gram matrix of the two time-averaged sources and add the explicit locality error. Taking such upper bounds to zero would exclude the invariant output channel used by [the dressed-source counterexample](dressed-source-symmetry-counterexample.md). It would not by itself control the other dressed form factors or prove the diffusion proposition. No full-bath mixing estimate, ETH assumption, or finite-volume limit interchange is used.
