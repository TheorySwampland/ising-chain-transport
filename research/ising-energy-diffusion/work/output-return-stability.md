# Output return and physical source stability

Date: 2026-11-15. A second corrector converts the ordinary output-descendant norm into a low-frequency return cost. The resulting trial retains the cosine term and moving energy projection exactly. A bounded joint output cost, together with no input atom, implies relative stability of the physical finite contact without an a priori current bound. The needed output estimate remains unproved for the Ising chain; no numerical solve is used here.

## Return criterion

Use the physical baseline bath and source maps from [physical-two-source-resolvent.md](physical-two-source-resolvent.md). Write

$$
\epsilon=|s|=2|\sin(k/2)|,\qquad
t=\cos(k/2)-1,\qquad \eta=s^2z,
\qquad z\in[z_0,z_1]\subset(0,\infty).
$$

Let $a_\eta^V$ be the zero-momentum canonical corrector of the normalized output map $V$. Define the matrix response and return cost

$$
M_V(\eta)=V^\dagger\frac\eta{\eta^2+L_0^2}V,
$$

$$
\boxed{
\mathcal R_V(s,z)=
\epsilon\,(Ca_\eta^V)^\dagger
\frac\epsilon{\epsilon^2+L_0^2}Ca_\eta^V.
}
\tag{1}
$$

The dressed output matrix $Q(k,\eta)=V^\dagger\eta(\eta^2+K_*^2)^{-1}V$ obeys

$$
\boxed{
Q(k,\eta)\preceq K_zM_V(\eta)+L_z\mathcal R_V(s,z),
}
\tag{2}
$$

where, for $|s|\le1$, safe explicit constants are

$$
K_z=4+\frac{g^2[3+(g^2+h^2)/2]}{z^2},
\qquad
L_z=z+\frac{14g^2+4}{z}.
\tag{3}
$$

Thus bounded source response and bounded return cost imply a uniformly bounded dressed output matrix. The return hypothesis concerns a canonical first corrector, but an intrinsic joint formulation below permits an independently selected first corrector and requires only one parameter curve.

## Exact physical trial

Set $\delta=iL_0$, $F_{\rm on}=gX+hZ$, and

$$
E_k=q+tF_{\rm on},\qquad q=ZZ+gX+hZ,
\qquad e_k=\|E_k\|^2,
$$

$$
L_*(k)=L_0+sC_{\rm rem}+t\mathsf F_\Sigma,
\qquad C_{\rm rem}=C-C_b,
\qquad \delta_*=iQ_kL_*(k)Q_k.
$$

Take graph-domain two-column trials $a,b$ satisfying

$$
\delta a=V-r,\qquad \delta b=Ca-d.
\tag{4}
$$

Require $a$ to have even $Y$ parity, even reflection, and $a\perp q$. Require $b$ to have even $Y$ parity and odd reflection. These are the parities of the corresponding canonical correctors. In particular $C_ba=0$, so $C_{\rm rem}a=Ca$, while $b\perp E_k$ automatically.

Define the two-component row

$$
\alpha=\frac{E_k^\dagger a}{e_k}
=\frac{tF_{\rm on}^\dagger a}{e_k},
\qquad
\boxed{x=Q_ka-is b.}
\tag{5}
$$

The exact physical continuity identity is $L_*(k)E_k=-sj$. All derivative terms below have odd $Y$ parity and hence are already orthogonal to $E_k$. Therefore

$$
\begin{aligned}
\delta_*Q_ka
&=\delta a+isCa+it\mathsf F_\Sigma a+isj\alpha,\\
\delta_*(-is b)
&=-is\delta b+s^2C_{\rm rem}b+st\mathsf F_\Sigma b.
\end{aligned}
$$

Substitution of (4) cancels the leading descendant exactly:

$$
\boxed{
\delta_*x
=V-r+it\mathsf F_\Sigma a+is(d+j\alpha)
+s^2C_{\rm rem}b+st\mathsf F_\Sigma b.
}
\tag{6}
$$

The cancellation has not discarded the moving-density term $isj\alpha$, the cosine action on either trial, or the second application $s^2C_{\rm rem}b$.

## Matrix estimate

Reflection makes $Q_ka$ and $b$ orthogonal, so

$$
x^\dagger x\preceq a^\dagger a+s^2b^\dagger b.
$$

The full residual splits into two orthogonal reflection sectors:

$$
V-\delta_*x=
\underbrace{r-it\mathsf F_\Sigma a-s^2C_{\rm rem}b}_{\text{even reflection}}
+\underbrace{-is(d+j\alpha)-st\mathsf F_\Sigma b}_{\text{odd reflection}}.
$$

For column combinations, use the three-term square bound on the first sector. On the second sector first separate $d+j\alpha$ from $t\mathsf F_\Sigma b$, then separate $d$ from $j\alpha$. The physical bounds are

$$
\|C_{\rm rem}\|\le2g,\quad
\|\mathsf F_\Sigma\|\le4g,\quad
\|j\|^2=2g^2,\quad
|t|\le s^2/4,\quad e_k\ge1,
$$

$$
\alpha^\dagger\alpha
\preceq t^2(g^2+h^2)a^\dagger a.
$$

Write

$$
A=\eta a^\dagger a,\quad R=\eta^{-1}r^\dagger r,
\quad B=s^2b^\dagger b,\quad D=d^\dagger d.
$$

The positive variational upper bound for the physical output source then gives

$$
\boxed{
Q(k,\eta)\preceq
\left[1+\frac{g^2[3+(g^2+h^2)/2]}{z^2}\right]A+3R
+\left[z+\frac{14g^2}{z}\right]B+\frac4zD.
}
\tag{7}
$$

This is a matrix inequality because every step holds for every common source coefficient vector. It does not take separate operator norms of the two source columns.

For the canonical $a=a_\eta^V$ and the canonical second corrector $b$ of $Ca$ at frequency $\epsilon$,

$$
A+R=M_V(\eta),\qquad B+D=\mathcal R_V(s,z).
$$

Equation (7) proves (2)–(3). If smaller constants matter, replace $K_z$ by the maximum of its two coefficients in (7), and $L_z$ by the maximum of its two return coefficients.

## Intrinsic joint cost

For arbitrary trials with the stated parities and $a\perp q$, define

$$
\mathfrak J_\epsilon(a,b)=
\epsilon^2a^\dagger a+\epsilon^{-2}(V-\delta a)^\dagger(V-\delta a)
+\epsilon^2b^\dagger b+(Ca-\delta b)^\dagger(Ca-\delta b).
\tag{8}
$$

The coercive quadratic problem has a common minimizing two-column map; denote its minimum matrix by $\mathcal J_V(\epsilon)$ and set $J_V(\epsilon)=\|\mathcal J_V(\epsilon)\|$. Equivalently, one can use any explicit family with uniformly bounded norm of (8). No canonical identification of its first trial is required.

Equation (7) gives for every admissible pair

$$
\boxed{
Q(k,s^2z)\preceq C_z\mathfrak J_\epsilon(a,b),
\quad
C_z=\max\left\{
z+\frac{g^2[3+(g^2+h^2)/2]}z,
z+\frac{14g^2}z,\frac4z
\right\}.
}
\tag{9}
$$

The same inequality holds with the minimum matrix. Therefore $\sup_{0<\epsilon<\epsilon_0}J_V(\epsilon)<\infty$ supplies bounded $Q$ uniformly on every compact positive $z$ interval. It is a single curve of zero-momentum quadratic problems.

One sufficient canonical version also needs only a single curve: at $\eta_0=\epsilon^2$, choose $a=a_{\eta_0}^V$ and the second canonical corrector at $\epsilon$. Then

$$
\mathfrak J_\epsilon(a,b)=M_V(\epsilon^2)
+\epsilon\,(Ca_{\epsilon^2}^V)^\dagger
\frac\epsilon{\epsilon^2+L_0^2}Ca_{\epsilon^2}^V.
$$

Boundedness of this sum controls all the physical $z$ values through (9), without a separate uniformity assumption on a family of canonical first regularizers.

The restriction $a\perp q$ is substantive. Without it, $\alpha$ in (5) includes the unsuppressed row $q^\dagger a/e_k$. The term $isj\alpha$ would no longer be controlled by the weights in (8) with constants uniform in $s$. Projecting an arbitrary joint trial off $q$ also changes its descendant because $Cq=-j$; it cannot be declared harmless without an additional argument.

### Existing variational architecture

This is the [general joint descendant functional](descendant-certificate.md) at first frequency $\eta_0=\epsilon^2$, second frequency $\rho=\epsilon$, and coupling weight $\lambda=1/\epsilon$. The specialization changes the target source and weights, not the underlying variational principle.

The energy-complement restriction has a direct exact dual. Let $u$ have odd $Y$ parity and even reflection, let $v$ have odd $Y$ parity and odd reflection, and put

$$
Z=Q_0(\delta u+Cv).
$$

Then

$$
\mathfrak D_\epsilon(u,v)=
V^\dagger u+u^\dagger V-\epsilon^2u^\dagger u-v^\dagger v
-\epsilon^{-2}Z^\dagger Z-\epsilon^{-2}(\delta v)^\dagger\delta v
$$

is a lower bound on the minimum matrix, and expansion gives the exact four-defect gap

$$
\boxed{\begin{aligned}
\mathfrak J_\epsilon-\mathfrak D_\epsilon={}&
\epsilon^2(a+\epsilon^{-2}Z)^\dagger(a+\epsilon^{-2}Z)\\
&+\epsilon^2(b+\epsilon^{-2}\delta v)^\dagger(b+\epsilon^{-2}\delta v)\\
&+\epsilon^{-2}(V-\delta a-\epsilon^2u)^\dagger
(V-\delta a-\epsilon^2u)\\
&+(Ca-\delta b-v)^\dagger(Ca-\delta b-v).
\end{aligned}}
\tag{10}
$$

The inserted $Q_0$ is required by $a\perp q$. This certificate uses first commutators, bounded endpoint actions, and complete exterior residual rows. It makes (8) a concrete alternative future calculation; no such calculation is performed here.

## Relative contact stability

Assume the joint output cost is bounded, so $\|Q(k,s^2z)\|\le M_Q$ uniformly on compact $z$ intervals. Assume only that the input source pair has no zero atom:

$$
U^\dagger P_0(L_0)U=0.
\tag{11}
$$

No boundedness of either current response is needed for the following relative result. With

$$
\mu_U(\epsilon)=\left\|U^\dagger\frac\epsilon{\epsilon^2+L_0^2}U\right\|,
$$

finite-dimensional spectral calculus gives $\epsilon\mu_U(\epsilon)\to0$. Use the input canonical trial at the intermediate frequency $\epsilon=|s|$ as in [dressed-source-stability.md](dressed-source-stability.md). Its matrix and form-factor estimates imply

$$
s^2\|P\|=O(\epsilon\mu_U)=o(1),
\qquad
s^2\|T\|^2=O(\epsilon\mu_U\,\|Q\|)=o(1),
$$

$$
s^2\|a_{\rm form}\|^2
\le2\epsilon\mu_U\left[\|j\|^2+\frac{c_D^2}{z}m_*\right]
=o(1+m_*).
\tag{12}
$$

Here $a_{\rm form}=U^\dagger R_*j$ is the dressed current form factor, distinct from the output primitive in (4). The constants are uniform in the indicated $z$ interval. Since $A_{\rm Schur}=I+sgT\to I$, the selected Schur bounds give

$$
E_0=o(1+m_*),\qquad B_{\rm eff}=o(m_*),
$$

using $\|\beta\|^2\le\|Q\|m_*$. The exact current-update bound therefore proves

$$
\boxed{|m-m_*|=o(1+m_*).}
\tag{13}
$$

Boundedness of either current-response family implies boundedness of the other: if $m$ is bounded, move the small multiple of $m_*$ in (13) to the left. Under either boundedness hypothesis their difference tends to zero. The susceptibility lies between one and $1+g^2+h^2$, so the same statements hold for the physical memories, which then share every finite limit. No baseline memory limit is supplied by this argument.

## Comparison with ordinary descendant norm

For $Z_\eta=Ca_\eta^V$, the return cost is exactly

$$
\mathcal R_V(s,z)=Z_\eta^\dagger
\frac{\epsilon^2}{\epsilon^2+L_0^2}Z_\eta.
\tag{14}
$$

It weights the descendant's low-frequency return, rather than its entire norm. In particular,

$$
\tfrac12 Z_\eta^\dagger\mathbf1_{[-\epsilon,\epsilon]}(L_0)Z_\eta
\preceq\mathcal R_V(s,z)\preceq Z_\eta^\dagger Z_\eta.
$$

A descendant uniformly separated from zero frequency, say $\mathbf1_{[-\omega_0,\omega_0]}(L_0)Z_\eta=0$, satisfies

$$
\|\mathcal R_V(s,z)\|
\le\frac{\epsilon^2}{\omega_0^2}\|Ca_\eta^V\|^2
=\frac{\chi_V(\eta)}{z\omega_0^2}.
$$

Thus bounded return is compatible with a positive limiting ordinary scaled cost $\chi_V(\eta)=\eta\|Ca_\eta^V\|^2$. The return condition and the earlier little-$o$ norm condition are alternative sufficient routes; no general implication between their full sets of hypotheses is asserted.

The existing [bounded-source resonance comparison](bounded-source-stability.md) fails the new condition explicitly. In its active output block,

$$
Ca_\eta^V(x)=-\frac{x}{\eta^2+x^2}z,
\qquad L_0z=0.
$$

Consequently every part of that descendant returns at zero frequency, and

$$
\boxed{
\mathcal R_V(s,z)=\int_0^1\frac{x^2}{(\eta^2+x^2)^2}\,dx
\sim\frac\pi{4\eta}=\frac\pi{4s^2z}\longrightarrow\infty.
}
\tag{15}
$$

This distinguishes the resonant mechanism from the allowed high-frequency descendant scenario. Canonical divergence alone would not exclude a differently selected joint first corrector. In this comparison, however, its nonvanishing physical update and bounded current responses, together with the input's atom exclusion, rule out bounded joint cost by (13).

The [atomless-bath extension](atomless-bath-comparison.md) has the same divergence without an invariant descendant. There $L_0$ pairs the descendant coordinate with frequency $x^p$, so

$$
\mathcal R_V(s,z)=\int_0^1
\frac{x^2}{(\eta^2+x^2)^2}
\frac{\epsilon^2}{\epsilon^2+x^{2p}}\,dx,
\qquad \eta=\epsilon^2z.
$$

After $x=\eta u$, the integrand for $\eta\mathcal R_V$ tends to $u^2/(1+u^2)^2$ and is bounded by that integrable function. Dominated convergence gives $\eta\mathcal R_V\to\pi/4$, uniformly on compact positive $z$ intervals. The source-dependent return estimate therefore distinguishes slow continuum weight as well as invariant weight.

## Remaining estimate

The new target is boundedness of the output-specific joint cost (8), or a suitable canonical return bound in (1). It avoids requiring the entire ordinary endpoint image to vanish and keeps every physical contact term. Establishing the input atom exclusion and an output return bound for the chain still requires dynamical information beyond finite local identities and finite-point certificates. This route proves conditional finite-contact stability, not diffusion.
