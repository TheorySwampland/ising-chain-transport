# Transfer through a second source corrector

Date: 2026-11-15. Status: conditional theorem and analytic diagnosis of comparison families. A critical corrector for the source produced by the momentum perturbation extends energy freezing from $o(|k|^{-3/2})$ to $o(|k|^{-7/4})$. A subsequent [two-channel construction](second-vertex-counterexample.md) proves this new exponent sharp even under the full two-parameter hypothesis. The added source-family condition has not been proved for the Ising Hamiltonian.

## Two-level hypothesis

Use the full common-space generators and normalized density from [the first transfer theorem](critical-corrector-transfer.md):

$$
s=\sqrt{d(k)}=2|\sin(k/2)|,\qquad
L_k=L_0+sW_k,\qquad \|W_k\|\le2,
\qquad \delta_0=iL_0,
$$

$$
\|p\|=1,\quad L_0p=0,\quad
L_kp=\gamma_ku,\quad |\gamma_k|^2=cs^2,
\quad c=\frac{4g^2}{\chi}.
$$

For all sufficiently small $\eta>0$, suppose a selected family $a_\eta\in D(L_0)\cap p^\perp$ satisfies

$$
r_\eta=u-\delta_0a_\eta,
\qquad
\boxed{\eta\|a_\eta\|^2+\eta^{-1}\|r_\eta\|^2\le C_1,}
\tag{1}
$$

with $C_1>0$ independent of $\eta$. Define its momentum descendant

$$
w_{\eta,k}=W_ka_\eta.
$$

The additional hypothesis is that, for all sufficiently small $\eta,\rho>0$ and $k\ne0$, there are $b_{\eta,\rho,k}\in D(L_0)$ with

$$
v_{\eta,\rho,k}=w_{\eta,k}-\delta_0b_{\eta,\rho,k},
\qquad
\boxed{
\rho\|b_{\eta,\rho,k}\|^2
+\rho^{-1}\|v_{\eta,\rho,k}\|^2
\le\frac{C_2}{\eta}.
}
\tag{2}
$$

The constants and parameter ranges are uniform. The choice of the initial family is part of the hypothesis: a bound for the infimum in (1) does not automatically give (2) for its optimizers or for another selected family.

The descendant in (2) is the full vector $W_ka_\eta$. An invariant or energy component must not be discarded by projection. In fact, boundedness in $\rho$ forces its projection onto $\ker L_0$ to vanish. No domain assumption on $W_ka_\eta$ itself is needed, since $W_k$ is bounded and the second corrector approximates it in Hilbert norm.

For the canonical first corrector of the actual source, the energy component can be checked algebraically. The source $u=ZY$ has odd linear $Y$ parity, while $a_\eta=-\delta_0(\eta^2-\delta_0^2)^{-1}u$ has even $Y$ parity. Hence $\langle u,a_\eta\rangle=0$. The identity $L_kp=\gamma_ku$ then gives $\langle p,W_ka_\eta\rangle=0$. This removes only the known energy vector; overlap with any other invariant vector remains part of hypothesis (2).

## Finite-parameter bound

Let $U_k(t)=e^{itL_k}$ and $T>0$. For every $\eta,\rho$ in the assumed ranges,

$$
\begin{aligned}
\|U_k(T)p-p\|
\le\sqrt c\,s\Bigg[&\frac{2\sqrt{C_1}}{\sqrt\eta}
+T\sqrt{C_1\eta}\\
&+s\sqrt{\frac{C_2}{\eta}}
\sqrt{\frac{(2+2sT)^2}{\rho}+T^2\rho}\Bigg].
\end{aligned}
\tag{3}
$$

Choose

$$
\rho_*=2/T+2s.
$$

Then (3) becomes

$$
\|U_k(T)p-p\|
\le\sqrt c\,s
\left[
\frac{2\sqrt{C_1}+2s\sqrt{C_2}\sqrt{T+sT^2}}{\sqrt\eta}
+\sqrt{C_1}T\sqrt\eta
\right].
\tag{4}
$$

Its minimizing initial parameter is

$$
\boxed{
\eta_*=\frac2T+2\sqrt{\frac{C_2}{C_1}}\,
s\sqrt{\frac1T+s}.
}
\tag{5}
$$

Whenever these choices are in the hypothesis ranges,

$$
\boxed{
\|U_k(T)p-p\|^2
\le8c\left[
C_1s^2T+\sqrt{C_1C_2}\,s^3T\sqrt{T+sT^2}
\right].
}
\tag{6}
$$

For $T\ge s^{-1}$, $\eta_*$ is comparable to $T^{-1}+s^{3/2}$ when $C_2>0$. In particular, for any diverging $T(k)=o(s^{-7/4})$, both chosen parameters tend to zero and the right side of (6) tends to zero. The same bound controls every $0\le t\le T$ by choosing the correctors at the endpoint $T$. Therefore

$$
\boxed{
\sup_{0\le t\le T(k)}\|U_k(t)p-p\|\longrightarrow0,
\qquad T(k)=o(|k|^{-7/4}).
}
\tag{7}
$$

Bounded time scales follow directly from $\|L_kp\|=\sqrt c\,s$. For the Ising density correlation, (7) gives $S_q(k,T(k))/\chi\to1$; the established uniform density-gauge estimate transfers the result to the specified symmetric density.

## Exact integrated identity

For any $a\in D(L_0)$ and $r=u-\delta_0a$, write $I_f(T)=\int_0^TU_k(t)f\,dt$. Since $\delta_0=iL_k-isW_k$,

$$
I_u(T)=(U_k(T)-I)a-isI_{W_ka}(T)+I_r(T).
\tag{8}
$$

Apply the same identity to $w=W_ka=\delta_0b+v$:

$$
I_w(T)=(U_k(T)-I)b-isI_{W_kb}(T)+I_v(T).
\tag{9}
$$

Unitarity and $\|W_k\|\le2$ imply

$$
\|I_w(T)\|\le(2+2sT)\|b\|+T\|v\|.
$$

Weighted Cauchy–Schwarz together with (2) gives

$$
\|I_w(T)\|^2
\le\frac{C_2}{\eta}
\left[\frac{(2+2sT)^2}{\rho}+T^2\rho\right].
\tag{10}
$$

At $\rho_*$ the bracket is $4(T+sT^2)$. Equation (1) separately gives $\|a\|\le\sqrt{C_1/\eta}$ and $\|r\|\le\sqrt{C_1\eta}$. Finally,

$$
U_k(T)p-p=i\gamma_k I_u(T).
$$

Combining these identities proves (3)–(4). Minimizing an expression $A/\sqrt\eta+B\sqrt\eta$ gives (5)–(6). No perturbation insertion has been omitted: the second insertion remains in $I_{W_kb}$ and is bounded using its actual norm.

For the exponent, one may use

$$
s^3T\sqrt{T+sT^2}
\le s^3T^{3/2}+s^{7/2}T^2.
$$

When $T=o(s^{-7/4})$, all three terms $s^2T$, $s^3T^{3/2}$, and $s^{7/2}T^2$ vanish. This proves the asserted scale without an interchange of long-time and momentum limits.

## Equivalent source spectral condition

For a vector $w$, define its zero-momentum Abel cost

$$
m_w(\rho)=
\inf_{b\in D(L_0)}
\left(\rho\|b\|^2+\rho^{-1}\|w-\delta_0b\|^2\right)
=\left\langle w,\frac{\rho}{\rho^2+L_0^2}w\right\rangle.
\tag{11}
$$

The optimizer is $b=-\delta_0(\rho^2+L_0^2)^{-1}w$, which belongs to the generator domain. Thus (2) is equivalently the source-family estimate

$$
\eta\,m_{w_{\eta,k}}(\rho)\le C_2.
\tag{12}
$$

For all positive window widths $r$, a sufficient condition is

$$
\boxed{
\eta\|\mathbf1_{[-r,r]}(L_0)w_{\eta,k}\|^2\le Cr.
}
\tag{13}
$$

Indeed, with $F(r)=\|\mathbf1_{[-r,r]}(L_0)w\|^2$, integration by parts gives

$$
\eta m_w(\rho)
=\eta\int_0^\infty\frac{2\rho r}{(\rho^2+r^2)^2}F(r)\,dr
\le\frac\pi2C.
$$

Conversely, the Abel kernel is at least $1/(2\rho)$ on $[-\rho,\rho]$, so (12) implies (13) with $C=2C_2$. These implications are up to fixed constants, not an equality of optimal constants.

Only small windows need be checked. Equation (1) and $\|W_k\|\le2$ already give $\eta\|w_{\eta,k}\|^2\le4C_1$; this extends a small-window estimate to all larger windows with an adjusted constant. If the descendant lies in the energy-orthogonal bath, $L_0$ may be replaced by its restriction $K_0$. Otherwise the full spectral projection in (13) is required.

This hypothesis controls only the selected descendants $W_ka_\eta$. It is not a uniform operator-norm limiting-absorption estimate on the bath, and the slow-product obstruction to such a full-operator estimate does not by itself contradict it. It is nevertheless additional dynamical information, not a consequence of boundedness of the initial source response.

If the Abel bound is imposed at all $\rho>0$, the [homogeneous source criterion](abel-perturbation-bound.md) gives an equivalent formulation with the exact constant: $\eta|\langle w_{\eta,k},v\rangle|^2\le2C_2\|v\|\,\|L_0v\|$ for every $v\in D(L_0)$. This is another source-family condition, not an operator lower bound for the entire bath.

## Failure in the dyadic Gaussian family

Consider the single-bath construction in [the sharp example](critical-transfer-counterexample.md), with $L_0=0\oplus M_x$, source $u(x)=1$, and fixed perturbation

$$
V=
\begin{pmatrix}0&\langle u,\cdot\rangle\\u&M_b\end{pmatrix}.
$$

The multiplier $b$ is odd, has $1\le|b(x)|\le2$ for $0<|x|<1$, and vanishes for $|x|\ge1$. The canonical critical corrector is

$$
a_\eta(x)=-\frac{ix}{\eta^2+x^2}.
$$

A fixed nonzero rescaling of this linear perturbation enforces the theorem's norm constant two, if desired, and multiplies every descendant cost below by a fixed positive constant. It does not change the failure exponent.

Its overlap with $u$ is zero, so the full descendant is $Va_\eta=0\oplus b a_\eta$. At $\rho=\eta$, its Abel cost is

$$
m_{Va_\eta}(\eta)
=\eta\int\frac{b(x)^2x^2}{(\eta^2+x^2)^3}\,d\mu(x).
$$

For $0<\eta\le1/2$, integrating over $\eta\le|x|\le2\eta$ gives a lower bound, while $|b|\le2$ and $\rho(x)\le\pi^{-1/2}$ give an upper bound:

$$
\boxed{
\frac{2e^{-1}}{125\sqrt\pi}\,\eta^{-2}
\le m_{Va_\eta}(\eta)
\le\frac{\sqrt\pi}{2}\,\eta^{-2}.
}
\tag{14}
$$

The upper integral uses $\int_{\mathbb R}y^2(1+y^2)^{-3}dy=\pi/8$. Thus the descendant cost is of order $\eta^{-2}$ and violates the required $C_2/\eta$ bound.

The mechanism cannot be removed merely by choosing another bath corrector with the same critical residual bound. Let $\|u-\delta_0a_\eta\|^2\le C_1\eta$, put $\rho_*=e^{-1}/\sqrt\pi$, and choose $A\ge\max(1,2C_1/\rho_*)$. On the annulus $A\eta\le|x|\le2A\eta$, for sufficiently small $\eta$, its measure is at least $4C_1\eta$. The triangle inequality gives

$$
\|xa_\eta\|_{\rm annulus}
\ge\tfrac12\sqrt{\mu(\rm annulus)}.
$$

Since $|b|\ge1$ there, it follows that

$$
m_{Va_\eta}(\eta)
\ge\frac{\rho_*}{8A(1+4A^2)}\,\eta^{-2}.
\tag{15}
$$

Any generated energy component adds a nonnegative zero-frequency contribution; it is not projected away in this bound. The even-momentum doubled construction has the same concentration mechanism.

Notably, the bath multipliers commute, $[M_b,M_x]=0$. For the full perturbation,

$$
[V,L_0]=
\begin{pmatrix}0&\langle xu,\cdot\rangle\\-xu&0\end{pmatrix},
\qquad \|[V,L_0]\|=\|xu\|=1/\sqrt2.
$$

Thus bounded commutator regularity does not prevent the descendant from concentrating in an $\eta$-sized spectral window. The second corrector condition detects exactly the failure that the initial Gaussian correlation and this commutator bound miss.

## Remaining task for the Ising chain

Neither (1) as an all-scale bound for the actual current nor the descendant condition (2) is established by the retained finite calculations. The new theorem specifies a narrower target than full-bath mixing: find a critical family for the source whose momentum descendants satisfy a linear spectral-window bound with the displayed $\eta$ weight.

Even if both conditions were proved, (7) would still stop short of the diffusive time scale $s^{-2}$. A further iteration would require new estimates on descendants of the second correctors, with all parameter dependence retained. No hierarchy or diffusion theorem is inferred from the two-level result alone.

This limitation is intrinsic to the assumptions: the [second-vertex counterexample](second-vertex-counterexample.md) satisfies both conditions uniformly for all positive parameters yet has a nontrivial cosine limit precisely at $k^{-7/4}$. The target-channel perturbation responsible for this resonance is invisible to the first descendant's zero-momentum cost. Thus improving the estimates in (3) alone cannot establish a universally later onset.

## Fixed vertex corollary for the Ising chain

For the actual analytic momentum family, it suffices to control the descendants of the fixed derivative $V=\partial_kL_k|_{k=0}$, rather than every $W_k$. In the [common anchored representation](memory-kernel.md), put

$$
V=i(B^\dagger-B),\qquad V_2=B+B^\dagger,
\qquad \|V\|=\|V_2\|=2.
$$

For sufficiently small nonzero $k$, with $\sigma=\operatorname{sgn}(k)$,

$$
\boxed{
W_k=\sigma V+E_k,
\qquad
E_k=\sigma[\cos(k/2)-1]V-\frac s2V_2,
\qquad \|E_k\|\le2s.
}
\tag{16}
$$

Assume (1), but replace (2) by the zero-momentum source-family condition

$$
\boxed{
\rho\|b_{\eta,\rho}\|^2
+\rho^{-1}\|Va_\eta-\delta_0b_{\eta,\rho}\|^2
\le C_2/\eta,
}
\tag{17}
$$

uniformly for sufficiently small $\eta,\rho$. This hypothesis has no momentum-dependent descendant. The canonical parity check above also gives $Va_\eta\perp p$, while any other invariant component must still be controlled.

In (8), substitute $W_ka_\eta=\sigma Va_\eta+E_ka_\eta$. Apply the second integrated identity only to $Va_\eta$. It gives the same main bound (4); the extra term in the energy displacement is at most

$$
\sqrt c\,s^2T\|E_ka_\eta\|
\le2\sqrt{cC_1}\,\frac{s^3T}{\sqrt\eta}.
$$

Choose now $\rho=2/T+2s$ and $\eta=T^{-1}+s^{3/2}$. For $0<s\le1$, the resulting explicit bound is

$$
\begin{aligned}
\|U_k(T)p-p\|\le\sqrt c\Big[&
(3\sqrt{C_1}+2\sqrt{C_2})s\sqrt T\\
&+(\sqrt{C_1}+2\sqrt{C_2})s^{7/4}T
+2\sqrt{C_1}s^{9/4}T\Big].
\end{aligned}
\tag{18}
$$

Here $\eta^{-1/2}\le\sqrt T$ controls the first endpoint term, $\sqrt\eta\le T^{-1/2}+s^{3/4}$ controls the initial residual, and $\eta^{-1/2}\le s^{-3/4}$ controls the descendant and remainder. Every term vanishes when $T=o(s^{-7/4})$. Thus the same compact-uniform freezing conclusion (7) follows from (17), without assuming the full momentum-uniform condition (2).

Condition (17), or its equivalent weighted spectral-window estimate for $Va_\eta$, is the sufficient next source-specific estimate for this chain. It remains unproved; the deterministic $E_k$ remainder requires no new dynamical assumption.

The subsequent [bounded boundary gauge](boundary-descendant.md) narrows this actual-Ising target further. It replaces the momentum vertex by a support-preserving first-letter operator $\mathsf T$, preserves its descendant after an explicit local change of initial corrector, and needs the weighted Abel estimate only on $\eta^2\le\rho$. Its exact cosine vertex and endpoint-gauge error are retained. The new source estimate is still unproved.

The [balanced formulation](balanced-descendant.md) then removes the unnecessary reflection-preserving component of $\mathsf T$. Its exact source is the physical symmetric current and its required descendant uses only $\mathsf T_-$. The [joint corrector functional](descendant-certificate.md) also allows a first trial selected anew at each parameter pair; it has an exact four-defect gap and a direct pointwise transfer bound. Neither refinement supplies the missing uniform source estimate.
