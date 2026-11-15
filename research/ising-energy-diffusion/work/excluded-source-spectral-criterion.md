# Selected spectral criterion for the excluded local source

Date: 2026-11-15. This note gives a two-dimensional, source-specific sufficient condition for controlling the excluded local descendant and a quantitative finite-ring version of its canonical coefficient test. Exact reflection and antiunitary symmetries do not establish the needed exponent. No ETH, level-statistics assumption, or interchange of fixed-volume and zero-frequency limits is used.

## Exact input-output pair

Retain the physical current $j=g(YZ-ZY)$, the skew-adjoint generator $\delta=i[H,\cdot]$, and the self-adjoint balanced vertex $C=\mathsf T_-$. Define

$$
p_1=XIZ-ZIX,\qquad p_2=XZZ-ZZX,
$$

$$
q_1=XIY+YIX,\qquad q_2=XZY+YZX.
$$

The input vectors are reflection odd and even in $Y$ parity; the output vectors have the opposite two parities. Each pair is orthogonal with squared norms two. Endpoint flips give both directions of the exact relation

$$
Cp_i=gq_i,\qquad Cq_i=gp_i.
$$

Let $U,V:\mathbb C^2\to\mathcal H$ be the isometries $Ue_i=p_i/\sqrt2$, $Ve_i=q_i/\sqrt2$. Then

$$
CU=gV,\qquad CV=gU,\qquad
P_{\rm bad}Ca=gV U^\dagger a,
\quad P_{\rm bad}=VV^\dagger.
\tag{1}
$$

Thus only the selected two-component coefficient $c_\eta=U^\dagger a_\eta$ is needed to bound this source block. The identity is valid for every vector $a$, not only for vectors in the two-dimensional input space.

For the positive Abel operator $S_\rho=\rho(\rho^2-\delta^2)^{-1}$, define the output matrix $G_q(\rho)=V^\dagger S_\rho V$. Positivity gives the exact formula and unconditional bound

$$
\eta m_{P_{\rm bad}Ca_\eta}(\rho)
=g^2\eta\,c_\eta^\dagger G_q(\rho)c_\eta
\leq\frac{g^2\eta}{\rho}\|c_\eta\|^2.
\tag{2}
$$

No regularity of the output sources $q_i$ is assumed in this bound.

## Input spectral hypothesis

Take the canonical current corrector

$$
a_\eta=-\delta(\eta^2-\delta^2)^{-1}j.
$$

Assume first-current criticality in the form

$$
m_j(r)=\langle j,S_rj\rangle\leq C_J,
\qquad 0<r\leq r_0.
\tag{3}
$$

Let $L=-i\delta$, and suppose the following **punctured** spectral-window matrix bound holds for some $\gamma>0$:

$$
\boxed{
B_p(r):=U^\dagger\mathbf1_{\{0<|L|\leq r\}}U
\leq C_P r^\gamma I_2,
\qquad 0<r\leq r_0.}
\tag{4}
$$

The zero-frequency projection is intentionally omitted. The canonical corrector has no invariant component, so any atom of the input vectors $p_i$ is irrelevant to these coefficients. Equation (4) is the operator-norm statement $\|\mathbf1_{\{0<|L|\leq r\}}U\|^2\leq C_Pr^\gamma$ on a specified two-dimensional source map. It is not a full-bath limiting-absorption or mixing hypothesis. Simultaneous unitary changes of the input and output bases leave it and (2) unchanged.

### Quantitative coefficient bound

For $0<\eta<r_0/2$, put

$$
N=\left\lfloor\log_2(r_0/\eta)\right\rfloor,
\qquad \beta=\frac{\gamma-1}{2}.
$$

Then

$$
\boxed{
\|c_\eta\|\leq\frac{2\|j\|}{r_0}
+\sqrt{2C_PC_J}\left[
\frac12\eta^\beta
+2^{(\gamma+1)/2}\sum_{n=0}^{N-1}(2^n\eta)^\beta
\right].}
\tag{5}
$$

To prove this, (3) and the positive Abel kernel imply $\mu_j([-r,r])\leq2C_Jr$. On a spectral set $E$ and for any unit vector $v\in\mathbb C^2$, Cauchy–Schwarz bounds the cross spectral functional by the product of the spectral masses of $Uv$ and $j$.

On $0<|L|\leq\eta$, the corrector multiplier $|\omega|/(\eta^2+\omega^2)$ is at most $1/(2\eta)$. This gives the first term inside the brackets in (5). On $2^n\eta<|L|\leq2^{n+1}\eta$, it is at most $(2^n\eta)^{-1}$; applying the two window bounds at the upper endpoint gives the corresponding summand. The remaining spectral set starts at $2^N\eta>r_0/2$, where the multiplier is at most $2/r_0$. Taking the supremum over $v$ proves the vector bound.

In particular,

$$
\|c_\eta\|=
\begin{cases}
O(\eta^{(\gamma-1)/2}),&0<\gamma<1,\\
O(1+\log(r_0/\eta)),&\gamma=1,\\
O(1),&\gamma>1.
\end{cases}
\tag{6}
$$

The constants are explicit in (5), and include the entire two-source block rather than separately fitted coefficients.

### Consequence on the transfer curve

For the existing curve $\rho=\eta^{2/3}$, equation (2) yields

$$
\eta m_{P_{\rm bad}Ca_\eta}(\eta^{2/3})=
\begin{cases}
O(\eta^{\gamma-2/3}),&0<\gamma<1,\\
O(\eta^{1/3}\log^2(1/\eta)),&\gamma=1,\\
O(\eta^{1/3}),&\gamma>1.
\end{cases}
\tag{7}
$$

Thus $\gamma=2/3$ suffices for a bounded contribution, and **any $\gamma>2/3$ makes this entire bad local block vanish** in the weighted descendant cost. A little-$o(r^{2/3})$ version of (4) also gives vanishing by the same geometric-sum argument.

The positive Abel-norm triangle inequality then removes this block at the square-root level without asserting that it is Abel-orthogonal to the remainder. Both (3) and (4) remain unproved for this Hamiltonian. This argument concerns the canonical corrector. An arbitrary critical family can contain an additional invariant component; the punctured-window hypothesis does not control that addition.

This is a statement on $\rho=\eta^{2/3}$, not on the diagonal $\rho=\eta$ or the final diffusive memory. The [isolated two-source resolvent calculation](two-source-vertex-resolvent.md) retains an exact positive Schur correction and shows how output invariant weight can survive at the finer scale even when the transfer-curve contribution vanishes. The present input estimate does not remove that distinction or control the other momentum vertices.

## Exact finite-ring symmetry

Let $H_n$ be the periodic $n$-spin Hamiltonian and let $\mathcal K$ denote complex conjugation in the spin-$Z$ basis. Spatial reflection $\mathscr R_n$ and translation $T_n$ commute with $H_n$, while $\mathcal K H_n\mathcal K=H_n$.

The antiunitary

$$
\Theta_n=\mathscr R_n\mathcal K
$$

satisfies $\Theta_n^2=1$ and preserves every momentum sector: conjugation changes the momentum sign, and reflection changes it back. Both summed input operators $P_{i,n}=\sum_xp_{i,x}$ and summed output operators $Q_{i,n}=\sum_xq_{i,x}$ are odd under $\Theta_n$. For $P_i$, the signs are reflection odd and conjugation even; for $Q_i$, they are reflection even and conjugation odd.

Within a momentum sector choose a $\Theta_n$-real energy eigenbasis. Each of these operators has a purely imaginary antisymmetric matrix and hence zero diagonal entries. The symmetry-required $p,-p$ degeneracy does not create a missing diagonal contribution after the momentum sectors are treated this way. A degenerate eigenspace within a sector may still carry a nonzero antisymmetric block; zero diagonal entries alone do not show that its full zero-frequency spectral weight vanishes.

More importantly, no energy-difference factor follows for an off-diagonal matrix element. A two-level real Hamiltonian with gap $\epsilon_n>0$ and an imaginary antisymmetric source has zero diagonal for every $n$, but response proportional to $\eta/(\eta^2+\epsilon_n^2)$. Taking $\epsilon_n\to0$ first can produce an Abel pole. This example diagnoses the symmetry inference only; it is not a claim about the Ising spectrum.

Accordingly, these exact sectors do not prove (4) for any positive exponent. They also do not justify exchanging $n\to\infty$ and $\eta\to0$.

## Quantitative canonical-coefficient bridge

A finite-ring test can preserve the required order of scales. In normalized Hilbert–Schmidt space on the ring, put

$$
j_n=\frac{J_n}{\sqrt n},\qquad J_n=\sum_xj_x,
\qquad U_ne_i=\frac{P_{i,n}}{\sqrt{2n}},
$$

$$
\delta_n=i[H_n,\cdot],\qquad
c_{\eta,n}=U_n^\dagger[-\delta_n(\eta^2-\delta_n^2)^{-1}j_n].
\tag{8}
$$

For sufficiently large rings these sources have exactly the same static Gram matrices as their infinite-chain counterparts. The finite-volume coefficients are regularized adiabatic-gauge-potential overlaps. In an energy eigenbasis they are the explicit weighted off-diagonal sums

$$
(c_{\eta,n})_i=
\frac1{\sqrt2\,n\,2^n}
\sum_{m,l}
\frac{-i(E_m-E_l)}{\eta^2+(E_m-E_l)^2}
(P_{i,n})_{lm}(J_n)_{ml}.
\tag{9}
$$

The formula automatically removes all exactly degenerate matrix elements, without assuming spectral simplicity.

Let $\beta_*=2\sqrt2$ be the exact outward Pauli-span coupling norm from [support-resolvent-bound.md](support-resolvent-bound.md). For any $R\geq3$ and ring size $n>2R+2$,

$$
\boxed{
\|c_\eta-c_{\eta,n}\|
\leq\frac{4\beta_*\|j\|}{\eta^2}
\exp\left[-\operatorname{arsinh}\!\left(\frac\eta{4\beta_*}\right)(R-3)\right].}
\tag{10}
$$

### Proof of the bridge

An anchored word of span at most $R+1$ maps to $n^{-1/2}$ times its translated sum on the ring. For $n>2R+2$ this is an isometry: two such short words cannot acquire a new translation identification or nontrivial periodic stabilizer. The full ring commutator on a span-$R$ trial is exactly the same local commutator through span $R+1$.

Use the common finite-span resolvent trial $x_R=(\eta-\delta_R)^{-1}j$, grouping all spans through three into the initial block. The outward coupling has norm $\beta_*$. With $a=\operatorname{arsinh}(\eta/(4\beta_*))$, the weighted estimate from the support note gives

$$
\|j-(\eta-\delta)x_R\|
\leq\frac{2\beta_*\|j\|}{\eta}e^{-a(R-3)}.
$$

The same residual and norm hold on the ring. Both exact resolvents have norm at most $1/\eta$. Each cross matrix element with the isometry $U$ or $U_n$ therefore differs from the common finite-span value by at most $2\beta_*\|j\|\eta^{-2}e^{-a(R-3)}$.

Finally, $U^\dagger\eta(\eta^2-\delta^2)^{-1}j=0$ by opposite $Y$ parity of the inputs and current; the finite-ring identity holds as well. Thus the canonical coefficients equal $-U^\dagger(\eta-\delta)^{-1}j$ and its finite-ring counterpart. Adding the two error bounds proves (10).

### A preserved-limit test

The norm-only strategy (2) makes

$$
\eta^{1/6}\|c_\eta\|\longrightarrow0
\tag{11}
$$

a sufficient condition for removing the bad block. Fix any $\varepsilon>0$, and choose

$$
R(\eta)=3+\left\lceil
\frac{\left[\log(4\beta_*\|j\|)+(11/6+\varepsilon)\log(1/\eta)\right]_+}
{\operatorname{arsinh}(\eta/(4\beta_*))}
\right\rceil,
\qquad n(\eta)\geq2R(\eta)+3.
$$

Then (10) gives $\eta^{1/6}\|c_\eta-c_{\eta,n(\eta)}\|\leq\eta^\varepsilon$. Hence (11) is equivalent to the finite-ring statement

$$
\eta^{1/6}\|c_{\eta,n(\eta)}\|\longrightarrow0.
\tag{12}
$$

The required size is $n(\eta)=O(\eta^{-1}\log(1/\eta))$. This is a quantitative spectral criterion, not a feasible proposal to diagonalize those asymptotic ring sizes on the present machine. Its content is that a uniform analytic estimate on the sums (9) at these sizes would transfer to the actual infinite-chain coefficients. Taking $\eta\to0$ at one fixed ring does not satisfy the criterion.

The coefficient condition (11) is sufficient, not necessary, for the true descendant cost to vanish: the output matrix $G_q$ might be much smaller than its worst-case bound $\rho^{-1}I$. Equation (12) is an equivalence only for this selected-coefficient test.

## Parameter Ward identity and its limitation

There is an exact rotation identity for the two excluded outputs. On a ring set

$$
S_z=\frac12\sum_xZ_x,\qquad
V_1=\sum_xX_xX_{x+2},\qquad
V_2=\sum_xX_xZ_{x+1}X_{x+2}.
$$

Direct Pauli commutation gives

$$
i[V_i,S_z]=Q_{i,n},\qquad
i[H_n+\lambda V_i,S_z]=g\sum_xY_x+\lambda Q_{i,n}.
\tag{13}
$$

Thus $q_i$ is the derivative of a local rotation Ward identity with respect to an interaction coupling. It is not the commutator of $H_n$ with the same fixed local rotation generator. Differentiating a resolvent also differentiates its dynamics, so (13) supplies no extra factor of $E_m-E_l$ for the $Q_i$ matrix elements of the unperturbed Hamiltonian.

Equivalently, one may always define a regularized gauge potential by dividing an off-diagonal source matrix element by its energy difference with the regulator in (9). Its existence at finite size is automatic; its low-frequency norm is the unknown estimate. The relevant quantities are the two-source projected spectral norm (4), or directly the canonical overlaps (9). A many-body operator-norm bound on the entire gauge potential or bath resolvent is neither supplied by symmetry nor required by this criterion.

## Remaining task

The concrete new target is (4) with exponent strictly greater than $2/3$, or the weaker direct coefficient test (11) with its preserved finite-ring form (12). Both concern two specified local inputs and their coupling to the canonical current orbit. They avoid demanding a uniform bound on the entire reflection sector and do not require an Abel estimate for the excluded outputs themselves. The exact symmetry and parameter identities locate the relevant matrix elements, but proving their required low-frequency control remains the substantive dynamical step.
