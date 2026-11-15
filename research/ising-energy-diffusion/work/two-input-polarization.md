# Energy polarization for the two canonical input coefficients

Date: 2026-11-15. Status: exact source-specific Ward identities, finite-box boundary terms, and explicit sufficient spatial-transfer estimates. No bounded or logarithmic coefficient estimate is proved for the actual dynamics.

## Result

Use the normalized local inputs

$$
u_1=(XIZ-ZIX)/\sqrt2,\qquad
u_2=(XZZ-ZZX)/\sqrt2,
\qquad Ue_i=u_i,
$$

and the physical current $j=g(YZ-ZY)$. For the canonical corrector and its two coefficients,

$$
a_\eta=-\delta(\eta^2-\delta^2)^{-1}j,
\qquad c_\eta=U^\dagger a_\eta,
\qquad \delta=i[H,\cdot],
$$

define an ordinary tracial cross-density response and its signed spatial dipole:

$$
E_i(x,t)=\tau\big(u_i\alpha_t(e_x)\big),
\qquad
\mathcal P_i(t)=\sum_{x\in\mathbb Z}(x-\tfrac12)E_i(x,t).
$$

Then

$$
\boxed{c_\eta=-\eta\int_0^\infty e^{-\eta t}\mathcal P(t)\,dt.}
\tag{1}
$$

The dipole is the response to a specified local energy-orthogonal perturbation, not the second moment of the energy-energy correlator. A bound $\|\mathcal P(t)\|=O(1)$ would give bounded coefficients; a bound $O(1+\log(1+t))$ would give $O(1+\log(1/\eta))$. Either would control the bad local block on the existing transfer curve without assuming a spectral bound for its two output sources.

A concrete sufficient input can be stated as a spatial bound on energy transported across a cut. Set

$$
\mathcal A_i(n,t)
=\tau\left(u_i\int_0^t\alpha_s(j_n)\,ds\right),
\qquad n\ge1.
$$

The exact relation is

$$
\boxed{\mathcal P(t)=2\sum_{n\ge1}\mathcal A(n,t)-\mathcal A(1,t).}
\tag{2}
$$

A summable spatial bound on $\sup_t\|\mathcal A(n,t)\|$ proves bounded coefficients. The weaker bound $\sup_t\|\mathcal A(n,t)\|\le K/(1+n)$, combined with the finite-speed tail used only to justify summation, proves logarithmic growth. These are explicit source-specific dynamical requirements. Neither follows here from conservation or static tracial clustering.

## Density, current, and symmetry

Use the specified symmetric density and its current,

$$
e_x=Z_xZ_{x+1}+\frac g2(X_x+X_{x+1})
+\frac h2(Z_x+Z_{x+1}),
$$

$$
j_x=g(Y_xZ_{x+1}-Z_{x-1}Y_x),
\qquad \delta e_x=j_x-j_{x+1}.
$$

The operators $u_i$ are anchored on sites $0,1,2$ and are odd under reflection about site one. Under that reflection,

$$
e_x\longmapsto e_{1-x},\qquad
j_x\longmapsto-j_{2-x},\qquad u_i\longmapsto-u_i.
$$

Consequently, with $K_i(x,t)=\tau(u_i\alpha_t(j_x))$,

$$
E_i(1-x,t)=-E_i(x,t),\qquad
K_i(2-x,t)=K_i(x,t).
\tag{3}
$$

Pauli orthogonality gives $E_i(x,0)=0$ for every $x$, not just after summing. Conservation also gives

$$
\sum_xE_i(x,t)=0
\tag{4}
$$

at every finite time. The zero in (4) is the energy-orthogonality of $u_i$; it does not constrain the dipole in (1).

At each fixed time, locality and the product trace make the spatial sums and moments absolutely convergent. Their tails outside a finite-speed cone decay exponentially. This supplies the domain and summation justification for the following identities. It is not used as a decay theorem inside the cone.

## Canonical coefficient identity

In the zero-momentum fluctuation Hilbert space,

$$
\sum_xK_i(x,t)=\langle u_i,e^{t\delta}j\rangle_0.
$$

The even part of the current resolvent has odd $Y$ parity and is orthogonal to $u_i$. Therefore

$$
\langle u_i,(\eta-\delta)^{-1}j\rangle_0
=\langle u_i,\delta(\eta^2-\delta^2)^{-1}j\rangle_0
=-(c_\eta)_i.
\tag{5}
$$

Continuity and discrete summation by parts give

$$
\mathcal P_i'(t)
=\sum_x(x-\tfrac12)\big(K_i(x,t)-K_i(x+1,t)\big)
=\sum_xK_i(x,t),
\qquad \mathcal P_i(0)=0.
\tag{6}
$$

Taking the Laplace transform of (6) and using (5) proves (1). In particular it is the signed dipole itself, not its time derivative or an unsigned energy-energy variance, whose Abel average controls the two coefficients.

There is an unconditional but insufficient consequence. Equation (6) gives

$$
\mathcal P(t)=U^\dagger\int_0^t e^{s\delta}j\,ds,
\qquad \|\mathcal P(t)\|\le\|j\|t.
$$

The mean-ergodic theorem improves this to $\mathcal P(t)=o(t)$, because $U^\dagger P_0^{\rm inv}j=0$ by opposite $Y$ parity. It gives no rate. If first-current criticality is assumed, the usual integrated-source estimate gives $\mathcal P(t)=O(\sqrt t)$; that still does not imply bounded or logarithmic coefficients. These statements do not bypass the sharper source-specific estimate sought in (1).

## Finite-box boundary retained

For an integer $R\ge0$, define

$$
\mathcal P_R(t)=\sum_{x=-R}^{R+1}(x-\tfrac12)E(x,t),
\qquad
\mathcal K_R(t)=\sum_{y=-R+1}^{R+1}K(y,t),
$$

$$
\mathcal B_R(t)
=(R+\tfrac12)\big[K(-R,t)+K(R+2,t)\big]
=(2R+1)K(R+2,t).
$$

The last equality uses (3). Finite summation by parts is exactly

$$
\boxed{\mathcal P_R'(t)=\mathcal K_R(t)-\mathcal B_R(t).}
\tag{7}
$$

Writing $\widehat f(\eta)=\int_0^\infty e^{-\eta t}f(t)\,dt$ and retaining the omitted current tail $\mathcal T_R(t)=\sum_{y\notin[-R+1,R+1]}K(y,t)$, one obtains

$$
\boxed{
c_\eta=-\eta\widehat{\mathcal P_R}(\eta)
-\widehat{\mathcal B_R}(\eta)
-\widehat{\mathcal T_R}(\eta).}
\tag{8}
$$

For each fixed $\eta>0$, both boundary terms tend to zero as $R\to\infty$, and (8) becomes (1). This follows by splitting the time integral before and after the light cone reaches the boundary; the latter part is suppressed by the positive Laplace frequency. It does not justify dropping either term uniformly while $\eta\downarrow0$ with a fixed or inadequately growing box.

Equation (8) gives a finite-box sufficient test with no hidden boundary assumption: control the Abel dipole and both displayed boundary amplitudes at the chosen joint scale. The only unknown in the infinite-volume form (1) is the two-source dipole, after the boundary limit has actually been taken.

## Half-line transfer criterion

Let

$$
\mathcal A_i(n,t)=\sum_{x\ge n}E_i(x,t),\qquad n\ge1.
$$

Continuity gives $\partial_t\mathcal A_i(n,t)=K_i(n,t)$, while $\mathcal A_i(n,0)=0$. This proves the transported-energy representation stated above (2). Reflection (3) gives

$$
\mathcal P_i(t)=\sum_{x\ge1}(2x-1)E_i(x,t)
=2\sum_{n\ge1}\mathcal A_i(n,t)-\mathcal A_i(1,t),
$$

with absolutely convergent sums at every fixed time. In particular,

$$
\boxed{
\|c_\eta\|
\le3\eta\int_0^\infty e^{-\eta t}
\sum_{n\ge1}\|\mathcal A(n,t)\|\,dt.}
\tag{9}
$$

The right side is a specific amplitude of energy transfer across spatial cuts caused by the two local perturbations. It is sufficient to control its Abel average; a pointwise-in-time estimate is stronger than necessary.

For a more readily stated spatial condition, suppose for some $\sigma>0$ that

$$
\boxed{\sup_{t\ge0}\|\mathcal A(n,t)\|
\le K(1+n)^{-\sigma},\qquad n\ge1.}
\tag{10}
$$

The exponentially small finite-speed tail handles $n$ beyond a fixed multiple of $1+t$. Summing (10) inside that range then proves

$$
\|\mathcal P(t)\|=
\begin{cases}
O((1+t)^{1-\sigma}),&0<\sigma<1,\\
O(1+\log(1+t)),&\sigma=1,\\
O(1),&\sigma>1.
\end{cases}
$$

Hence

$$
\boxed{
\|c_\eta\|=
\begin{cases}
O(\eta^{\sigma-1}),&0<\sigma<1,\\
O(1+\log(1/\eta)),&\sigma=1,\\
O(1),&\sigma>1.
\end{cases}}
\tag{11}
$$

For example, if $\|\mathcal P(t)\|\le A+B\log(1+t)$, Jensen's inequality for the exponential averaging measure in (1) gives the explicit bound $\|c_\eta\|\le A+B\log(1+1/\eta)$.

The unconditional output-norm estimate from [the two-input criterion](excluded-source-spectral-criterion.md) is

$$
\eta m_{P_{\rm bad}Ca_\eta}(\eta^{2/3})
\le g^2\eta^{1/3}\|c_\eta\|^2.
$$

Thus (10) with $\sigma>5/6$ makes this bad local block vanish on the transfer curve; $\sigma=1$ gives a logarithmic coefficient bound. Alternatively the weaker signed-dipole condition $\mathcal P(t)=o(t^{1/6})$ suffices directly by (1). These are conditional routes for this source block, not assumptions of a heat kernel for energy.

Static clustering does not prove (10). Indeed the exact energy Gram multiplier is bounded by $\chi=1+g^2+h^2$, so product-trace Bessel gives only

$$
\sum_x\|E(x,t)\|^2\le2\chi.
\tag{12}
$$

Even after imposing the zero total response and odd reflection, this permits a growing signed dipole. For the finite box above, Cauchy–Schwarz alone gives

$$
\|\mathcal P_R(t)\|^2
\le\frac\chi3(R+1)(4R^2+8R+3).
$$

The estimate supplies neither spatial summability of the transported-energy amplitude nor uniform control of its first moment. Conservation fixes the total response, not the redistribution between its positive and negative spatial parts.

## Ring boost and its seam

The periodic energy boost provides an exact check on the boundary issue. On an $N$-site ring with $N\ge7$ to avoid short-support aliases, let

$$
B_N=\sum_{x=0}^{N-1}xe_x,\qquad
J_N=\sum_xj_x,
\qquad \delta_NB_N=J_N-Nj_0.
\tag{13}
$$

Here $j_0$ denotes the current density at site zero, not the unit anchored current. Take $P_{i,N}=\sum_x\tau_xu_i$ and $F_{N,\eta}=(\eta^2-\delta_N^2)^{-1}$. The canonical current vector satisfies

$$
-\delta_NF_{N,\eta}J_N
=(I-\eta^2F_{N,\eta})B_N-N\delta_NF_{N,\eta}j_0.
$$

Both pairings of $P_{i,N}$ with the boost term vanish. The static one vanishes by Pauli orthogonality. For the resolvent term, translation makes $\tau_N(P_{i,N}F_{N,\eta}e_x)$ independent of $x$, while its sum is $\tau_N(P_{i,N}H_N)/\eta^2=0$. Consequently the volume-normalized coefficient is

$$
\boxed{
\frac1N\tau_N\big(P_{i,N}[-\delta_NF_{N,\eta}J_N]\big)
=-\tau_N(P_{i,N}\delta_NF_{N,\eta}j_0).}
\tag{14}
$$

The right side is the original coefficient response, by translation. The boost Ward therefore leaves the full seam response; its factor $N$ cancels the volume normalization. Treating the periodic boost as an exact current primitive would incorrectly remove this term. No finite-ring simplicity or order-of-limits assumption is used in (13)–(14).

## Parameter Ward for the second input

There is also an exact parameter-response interpretation, but it does not bound the unknown slope. Let $\mathcal U_\theta$ be uniform onsite rotation about $Y$, with

$$
X\mapsto\cos(2\theta)X+\sin(2\theta)Z,
\qquad
Z\mapsto\cos(2\theta)Z-\sin(2\theta)X.
$$

The rotated Hamiltonian, current, and canonical family obey $a_\eta(\theta)=\mathcal U_\theta a_\eta$. Put

$$
k_X=XXZ-ZXX,\quad k_Y=YYZ-ZYY,\quad \ell=XYY-YYX.
$$

Exact rotation gives

$$
\mathcal U_\theta k_X=\cos(2\theta)k_X+\sin(2\theta)p_2,
\quad
\mathcal U_\theta k_Y=\cos(2\theta)k_Y+\sin(2\theta)\ell,
\quad \mathcal U_\theta p_1=p_1.
$$

For the fixed-observable responses $F_X(\theta)=\langle k_X,a_\eta(\theta)\rangle$ and $F_Y$ defined analogously,

$$
\boxed{(c_\eta)_2=-\frac{F_X'(0)}{2\sqrt2}.}
\tag{15}
$$

Their relative slope is controlled by the first residual. With $r_\eta=j-\delta a_\eta$ and the known finite primitive

$$
b_d=\frac{XYZ-ZYX-YXZ+ZXY}{2g},
\qquad \delta b_d=\ell-p_2,
$$

one has

$$
F_X'(0)-F_Y'(0)=2\langle b_d,r_\eta\rangle,
\qquad |F_X'(0)-F_Y'(0)|\le\frac{2}{g}\|r_\eta\|.
\tag{16}
$$

The common slope remains uncontrolled. Differentiability here requires no domain assumption for the global rotation generator: move $\mathcal U_{-\theta}$ onto the finite observable. Covariance controls the simultaneously rotated pairing $\langle\mathcal U_\theta k_X,a_\eta(\theta)\rangle$, which is constant; it does not control the derivative of the fixed-observable pairing in (15). The first input is rotation invariant and receives no additional equation from this Ward.

The useful remaining amplitudes are therefore explicit: the two signed energy dipoles in (1), their half-line transfer sum in (9), or the fixed-observable rotation slope for the second coefficient. Establishing their bounded or logarithmic behavior would be a new dynamical result. The exact conservation and parameter identities identify those targets but do not establish them.
