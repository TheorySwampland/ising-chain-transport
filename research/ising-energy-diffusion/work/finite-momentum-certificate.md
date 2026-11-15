# Finite-momentum variational certificate

This note extends the [zero-momentum variational principle](corrector-variational.md) to the actual projected bath at nonzero momentum. It gives a necessary-and-sufficient local-trial formulation of the diffusion target, exact residual tolerances, and a rational-arithmetic implementation. No family satisfying the required all-scale estimates has yet been constructed.

## Exact projection and source

Use the fixed density gauge established in [memory-kernel.md](memory-kernel.md):

$$
q=|ZZ\rangle+g|X\rangle+h|Z\rangle,
\quad \|q\|^2=\chi,
\quad Q=1-|q\rangle\langle q|/\chi.
$$

On the common anchored-Pauli Hilbert space define

$$
K_k=QL_kQ\big|_{Q\mathcal H},\qquad
\delta_k=iK_k,\qquad u=|ZY\rangle,\qquad c=\frac{4g^2}{\chi}.
$$

The vector $u$ has unit norm and lies in $Q\mathcal H$. The generator $K_k$ is self-adjoint on a common domain. Its exact memory response is

$$
M_q(k,\eta)=c\langle u,(\eta-\delta_k)^{-1}u\rangle.
\tag{1}
$$

Let $d(k)=4\sin^2(k/2)$. The exact density resolvent is

$$
\int_0^\infty e^{-\eta t}\frac{S_q(k,t)}{\chi}\,dt
=\frac1{\eta+d(k)M_q(k,\eta)}.
$$

The target is equivalent to $M_q(k,k^2z)\to D\in(0,\infty)$ for every $z>0$. We may equivalently use $\eta=d(k)z$, as justified below.

The source and normalization here differ from those for the symmetric density. A primitive for $YZ-ZY$, its factor $g^2/\chi$, and its momentum-dependent symmetric-density projection cannot be substituted into (1) without the corresponding exact gauge conversion. This note consistently uses the fixed $q$, source $u$, and factor $c$.

## Reality of the actual response

Although finite-momentum vectors and matrices are complex, $M_q(k,\eta)$ is real for real $\eta>0$. Complex conjugation in the spin-$Z$ basis fixes both $H$ and every $q_x$ and reverses time evolution. The trace of the product of two Hermitian operators is real. Therefore

$$
\tau(\alpha_t(q_x)q_0)=\tau(\alpha_{-t}(q_x)q_0).
$$

Stationarity and translation invariance then make the same correlation even in $x$. Hence $S_q(k,t)$ is real and time-even. Its Laplace transform is a strictly positive real number by temporal spectral positivity. For $k\ne0$ sufficiently small, the exact density resolvent above shows that $M_q(k,\eta)$ is real. Continuity at fixed $\eta>0$ gives the same conclusion at $k=0$.

The current spectral measure of $K_k$ is consequently symmetric, and

$$
M_q(k,\eta)=c\left\langle u,\frac{\eta}{\eta^2+K_k^2}u\right\rangle\geq0.
\tag{2}
$$

This symmetry is substantive: the variational formulas below always determine the real part, and an arbitrary complex bath would need an additional phase check.

## Exact primal-dual enclosure

For complex trial vectors $a,b\in D(K_k)\cap Q\mathcal H$, define

$$
P_{k,\eta}(a)=\eta\|a\|^2+\eta^{-1}\|u-\delta_ka\|^2,
$$

$$
D_{k,\eta}(b)=2\Re\langle u,b\rangle
-\eta\|b\|^2-\eta^{-1}\|\delta_kb\|^2.
$$

Put $m_k(\eta)=\Re\langle u,(\eta-\delta_k)^{-1}u\rangle$. The same square completion as at zero momentum gives

$$
D_{k,\eta}(b)\leq m_k(\eta)\leq P_{k,\eta}(a),
\qquad \inf_aP_{k,\eta}(a)=\sup_bD_{k,\eta}(b)=m_k(\eta).
\tag{3}
$$

The exact optimizers are

$$
a_*=-\delta_k(\eta^2-\delta_k^2)^{-1}u,
\qquad b_*=\eta(\eta^2-\delta_k^2)^{-1}u.
$$

For the two first-order defects

$$
e_1=u-\delta_ka-\eta b,
\qquad e_2=\delta_kb+\eta a,
$$

one has the exact gap

$$
\boxed{\Gamma_{k,\eta}(a,b):=P_{k,\eta}(a)-D_{k,\eta}(b)
=\frac{\|e_1\|^2+\|e_2\|^2}{\eta}.}
\tag{4}
$$

For the actual chain this yields the complete scalar enclosure

$$
\boxed{c\max\{0,D_{k,\eta}(b)\}\leq M_q(k,\eta)\leq cP_{k,\eta}(a).}
\tag{5}
$$

The proof works for complex trials because only real parts of mixed inner products occur in the squares. No zero-momentum reflection or $Y$-parity restriction on the trial space is assumed.

### General complex response

There is also a useful phase certificate if a modified model lacks the reality property. Let $h_k(\eta)$ be the imaginary part of its scalar response before multiplying by $c$. Then

$$
\left|h_k(\eta)+\Im\langle u,a\rangle\right|
\leq\sqrt{P_{k,\eta}(a)\,\Gamma_{k,\eta}(a,b)}.
\tag{6}
$$

To prove this, set $A=\eta-\delta_k^2/\eta$. The primal square completion gives $\|a-a_*\|_A^2=P-m$, while $\|u\|_{A^{-1}}^2=m$. Also $\langle u,b_*\rangle=m$ is real and the exact resolvent vector is $b_*-a_*$. Weighted Cauchy–Schwarz gives the error bound $\sqrt{m(P-m)}\leq\sqrt{P\Gamma}$. Thus bounded $P$ and a vanishing gap control the complex response too, provided the computable phase $-\Im\langle u,a\rangle$ has the required limit. For the present chain the exact phase is already zero.

## Necessary-and-sufficient local certificate

Let $I=[z_-,z_+]$ be any compact subinterval of $(0,\infty)$, and take

$$
\eta=d(k)z.
$$

The target diffusion proposition holds if and only if there is one $D\in(0,\infty)$ such that, for every such $I$, there exist finite-support projected trials $a_{k,z},b_{k,z}\in Q\mathcal H$ with

$$
\sup_{z\in I}\left|cP_{k,d(k)z}(a_{k,z})-D\right|\longrightarrow0,
\tag{7}
$$

$$
\sup_{z\in I}
\frac{\|e_1(k,z)\|^2+\|e_2(k,z)\|^2}{d(k)}
\longrightarrow0
\qquad(k\to0).
\tag{8}
$$

At each fixed nonzero $k$, the trials can be chosen with one finite common support bound $R(k,I)$ for all $z\in I$. This statement supplies no bound on the growth of $R(k,I)$ as $k\to0$.

Condition (8) means that both defects are $o(|k|)$ uniformly on $I$, because $d(k)\sim k^2$. Bounds of order $|k|$ give only a bounded gap and do not suffice. The limiting value in (7) must be the same for all $z$: certifying a positive value at one scaled frequency alone does not identify the diffusion scaling function.

### Sufficiency and explicit error

Equations (4)–(5) squeeze $M_q(k,d(k)z)$ between the primal value and that value minus $c\Gamma$. For example, if the left side of (7) is bounded by $\epsilon(k)$ and the numerator in (8) is bounded by $d(k)\rho(k)^2$, then

$$
\sup_{z\in I}|M_q(k,d(k)z)-D|
\leq\epsilon(k)+\frac{c\rho(k)^2}{z_-}.
\tag{9}
$$

Thus $\epsilon(k),\rho(k)\to0$ prove the required joint resolvent limit. Strict positivity can be certified by an eventual positive lower bound on $cD_{k,d(k)z_0}$ at any fixed reference $z_0$, once the common limit is established. A bounded primal value and positive dual value alone do not prove existence of that limit.

### Necessity

If the target holds, the positive spectral representation makes the joint response converge uniformly on each compact $I$. A direct justification is the kernel comparison

$$
e^{-|\log(z/z_0)|}M_q(k,d(k)z_0)
\leq M_q(k,d(k)z)
\leq e^{|\log(z/z_0)|}M_q(k,d(k)z_0).
\tag{10}
$$

Together with pointwise convergence to $D$, this gives local equicontinuity and uniform convergence. The same comparison and $d(k)/k^2\to1$ prove equivalence of the $d(k)z$ and $k^2z$ formulations, whenever either converges to the finite limit.

For each fixed nonzero $k$ the exact optimizers above have zero gap and primal value $M_q/c$. Finite Pauli-word vectors projected by $Q$ form a graph core for $K_k$: the local core for $L_0$ remains a core under the bounded momentum perturbation and the finite-rank projection correction. Thus both optimizers can be approximated by projected local vectors as accurately as desired in the norm

$$
\|v\|_{k,\eta}^2=\eta\|v\|^2+\eta^{-1}\|\delta_kv\|^2.
$$

For fixed $k$, the optimizer curves are continuous in graph norm for $z\in I$. Their images are compact; the weighted graph norms on this interval are equivalent. A finite-cover argument therefore provides one finite support bound for simultaneous approximation over $I$. Choose the two squared approximation errors to tend to zero with $k$. The square-completion identities imply (7), and (4) gives (8). This proves necessity.

This use of the core is existential. A subsequent [support estimate](support-resolvent-bound.md) gives an explicit family with defects $o(|k|)$ at support $O(k^{-2}\log(1/|k|))$, uniformly on compact scaled-frequency intervals, without assuming diffusion. It does not prove the common finite positive primal limit (7) and can require exponentially large tensor rank. Fixed-frequency density of local trials and all-scale defect control must both be distinguished from that remaining limiting-value condition.

## Exact finite-support recipe

Let $\mathcal H_R$ be the span of anchored words of support at most $R$, with $R\geq2$. Start with arbitrary complex finite vectors $\widetilde a,\widetilde b\in\mathcal H_R$ and enforce the energy projection exactly:

$$
a=Q\widetilde a,\qquad b=Q\widetilde b.
$$

Since $q\in\mathcal H_2$, this does not enlarge support. Evaluate

$$
K_ka=QL_ka
=L_ka-\frac q\chi\langle L_kq,a\rangle,
\qquad L_kq=2ig(e^{-ik}-1)u,
\tag{11}
$$

and the same expression for $b$. The contact subtraction in (11) is part of the generator and must be retained. The norms of optimizing vectors may grow as $1/|k|$, so the nominal $O(k)$ projection correction cannot be dropped by power counting alone.

For trials of support $R$, the full generators and both defects have support at most $R+1$. Their norms can therefore be evaluated exactly in the complete anchored-word space through $R+1$. Do not truncate exterior rows or replace $K_k$ by its square support-$R$ compression. Independent primal and dual vectors require only these first-order residuals; substituting the naive residual dual instead would require a second commutator and support $R+2$.

In an orthonormal basis of $Q\mathcal H_R$, let $C_R$ denote the rectangular map $iQL_kQ$ into the full output space $Q\mathcal H_{R+1}$. The regularized finite-space optimizers solve two systems with the same positive matrix:

$$
(\eta^2I+C_R^\dagger C_R)a=C_R^\dagger u,
\qquad
(\eta^2I+C_R^\dagger C_R)b=\eta u.
\tag{12}
$$

If a nonorthonormal rational projected basis is used, include its Gram matrix. Reuse of a factorization or preconditioner is possible. Numerical solutions may be rounded and projected again; the exact defects certify the resulting chosen vectors regardless of solver convergence.

### Rational momentum

For a rational parameter $t\ne0$, set

$$
k=2\arctan t,\qquad
e^{ik}=\frac{1-t^2+2it}{1+t^2},\qquad
d(k)=\frac{4t^2}{1+t^2}.
$$

With rational $z>0$, the choice $\eta=d(k)z$ is rational. The fixed projector is rational because $g,h,\chi$ are rational. Thus complex dyadic trial coefficients, exact momentum phases, the complete projected commutator, and the two defect norms all lie in rational or Gaussian-rational arithmetic. No approximation to a trigonometric function is required in the certificate.

Finite computations at rational $t$ do not prove a limit for all real $t\to0$. The missing all-scale estimate must cover a punctured interval, or provide rigorous interpolation/error bounds covering it. Density of rational samples by itself supplies no uniform bound.

### Finite frequency grid

The positive-kernel comparison (10) makes a finite geometric grid in $z$ useful. If $z_i\leq z\leq z_{i+1}$ and certified endpoint bounds are $\ell_i\leq M_q(k,d(k)z_i)\leq U_i$, then

$$
\max\left\{\frac{z_i}{z}\ell_i,\frac{z}{z_{i+1}}\ell_{i+1}\right\}
\leq M_q(k,d(k)z)
\leq
\min\left\{\frac{z}{z_i}U_i,\frac{z_{i+1}}{z}U_{i+1}\right\}.
\tag{13}
$$

Use nonnegative lower endpoints. If the grid covers $I$, its maximal adjacent ratio tends to one, and all endpoint enclosures converge uniformly to the same $D$, (13) gives uniform convergence throughout $I$. This reduces the continuum in $z$ to finitely many certified evaluations at each scale, while leaving the essential small-momentum proof obligation explicit.

## Required scale control

Bounded primal costs on the diffusive scale imply

$$
\|a_{k,z}\|=O(|k|^{-1}),\qquad
\|u-\delta_ka_{k,z}\|=O(|k|).
$$

The exact dual optimizers have the same $O(|k|^{-1})$ norm scale. These estimates explain why replacing $K_k$ by $K_0$ is uncontrolled: $\|K_k-K_0\|=O(|k|)$ times a trial norm $O(|k|^{-1})$ gives an $O(1)$ error, whereas the certificate requires $o(|k|)$ defects.

To transport a zero-momentum trial family directly, one would need additional estimates such as

$$
\|(K_k-K_0)a_{0,d(k)z}\|
+\|(K_k-K_0)b_{0,d(k)z}\|=o(|k|),
\tag{14}
$$

alongside the zero-momentum defect bounds and common value limit. Such estimates are not implied by scalar Green–Kubo convergence. Even the quadratic cosine part of $K_k-K_0$ can produce an $O(|k|)$ effect on $O(|k|^{-1})$ trials and remain relevant to the limiting gap.

Equations (7)–(8), or their finite-grid version with (13), therefore test the actual coupled limit rather than a scalar zero-momentum surrogate. The next useful computation is a regularized projected primal-dual search retaining all complex momentum channels and full exterior residuals; its finite certificates become a theorem only when their required scale bounds are proved.
