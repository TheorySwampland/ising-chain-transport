# Contact primitive for the relative energy current

Date: 2026-11-15. Status: exact contact identities and unconditional spectral bounds for every fixed relative-current source. The additional reduction from $XY+YX$ to $ZYZ$ is retained; both local sources are now resolved by the linked three-site inverse. No transport assumption or finite-ring spectral simplicity is used.

## Result

The separated relative currents in [the uniform Abel theorem](relative-current-bound.md) have exact finite-local primitives once the energy-pair contact at zero separation is retained. With the Hermitian contact convention below,

$$
\boxed{\mathcal D_r=\delta_0 B_r,
\qquad B_r=\frac12P_0+\sum_{m=1}^rP_m,
\qquad r\ge0.}
\tag{1}
$$

The formula includes the contacts $r=0,1,2,3$ and agrees with the original separated source for $r\ge2$. For each fixed $r$ it strengthens the earlier conclusion to

$$
\boxed{
m_{\mathcal D_r}(\rho)\le\rho\|B_r\|^2,
\qquad
\|\mathbf1_{[-\epsilon,\epsilon]}(L_0)\mathcal D_r\|^2
\le\epsilon^2\|B_r\|^2,}
\tag{2}
$$

$$
\boxed{
\left\|\int_0^T e^{t\delta_0}\mathcal D_r\,dt\right\|
\le2\|B_r\|\quad\text{for every }T.}
\tag{3}
$$

In particular $P_0^{\rm inv}\mathcal D_r=0$ and $m_{\mathcal D_r}(\rho)\to0$ as $\rho\downarrow0$ for every fixed separation. Here $P_0^{\rm inv}$ denotes the invariant spectral projection; it is distinct from the contact vector $P_0$.

The constants in (2)–(3) grow with separation. The previous bound $m_{\mathcal D_r}(\rho)\le2|g|\chi^{3/2}$ remains useful because it is uniform in both $\rho$ and $r\ge4$. Its spatially extended critical correctors were nonoptimal at a fixed separation, rather than incorrect.

The local vector $v=XY+YX$ is orthogonal to every contact-completed $\mathcal D_r$. It is not added to their span by this construction. Its exact residual source is

$$
\boxed{
v=\delta_0B_v+\frac2g ZYZ,
\qquad
B_v=\frac{Z}{g^2}+\frac{XZ+ZX}{2g}+\frac{hZZ}{2g^2}.}
\tag{4}
$$

Consequently a zero-atom or bounded-Abel theorem for $v$ is equivalent to the corresponding theorem for $ZYZ$, up to this local coboundary. The subsequent [three-site inverse](local-source-inverse.md) resolves both local questions: each source is an exact finite-local derivative with Abel response $O(\rho)$. Formula (4) remains the relation between their two primitives.

## Hermitian contact convention

Use the specified symmetric density and its current,

$$
e_x=Z_xZ_{x+1}+\frac g2(X_x+X_{x+1})+\frac h2(Z_x+Z_{x+1}),
$$

$$
j_x=g(Y_xZ_{x+1}-Z_{x-1}Y_x),
\qquad \delta_0e_x=j_x-j_{x+1}.
$$

Write $A\circ B=(AB+BA)/2$ and, for every integer $r$, define

$$
P_r=e_0\circ e_r-\tau(e_0e_r)I,
\qquad
\mathcal D_r=j_0\circ e_r-e_0\circ j_{r+1}.
\tag{5}
$$

The identity term must be removed before taking a fluctuation norm. It has zero derivative and never contributes to the formulas below. The current contacts already have zero trace by $Y$ parity. At $r\ge2$ the two factors in each product are disjoint and commute, so (5) is precisely the original unsymmetrized definition. Only $r=0,1$ require the Jordan convention; $r=2,3$ were previously excluded to simplify the separated Gram matrix.

In the zero-momentum fluctuation quotient, common translation is the identity. The Leibniz rule gives, without requiring separated supports,

$$
\begin{aligned}
\delta_0P_r={}&j_0\circ e_r-j_1\circ e_r
+e_0\circ j_r-e_0\circ j_{r+1}\\
={}&\mathcal D_r-\mathcal D_{r-1}.
\end{aligned}
\tag{6}
$$

Jordan symmetry and translation also give

$$
P_{-r}=P_r,
\qquad \mathcal D_{-r-1}=-\mathcal D_r.
\tag{7}
$$

For example, translating $j_0\circ e_{-r-1}$ by $r+1$ gives $e_0\circ j_{r+1}$, and translating $e_0\circ j_{-r}$ by $r$ gives $j_0\circ e_r$. Thus (6) at $r=0$ reads

$$
\delta_0P_0=2\mathcal D_0.
$$

Summing (6) from $1$ to $r$ proves (1). Equivalently,

$$
B_r=\frac12\sum_{m=-r}^rP_m.
$$

The lower endpoint in relative separation is the finite contact that closes the sum. No estimate at infinite separation is needed. Every $P_r$ and $B_r$ is Hermitian, reflection even, and even in linear $Y$ parity; every $\mathcal D_r$ is reflection even and odd in $Y$ parity.

## Explicit finite contact

The following expressions are anchored Pauli vectors, after removing the trace and identifying common translations:

$$
\boxed{
P_0=2hZ+\frac{g^2}{2}XX
+\frac{gh}{2}(XZ+ZX)+\frac{h^2}{2}ZZ,}
\tag{8}
$$

$$
\begin{aligned}
P_1={}&hZ+\frac{g^2}{2}XX
+\frac{gh}{2}(XZ+ZX)+\frac{h^2}{2}ZZ\\
&+\frac g2(XZZ+ZZX)+hZZZ+\frac{g^2}{4}XIX\\
&+\frac{gh}{4}(XIZ+ZIX)
+\left(1+\frac{h^2}{4}\right)ZIZ.
\end{aligned}
\tag{9}
$$

The first four primitives are therefore explicitly

$$
B_0=P_0/2,\qquad
B_1=P_0/2+P_1,\qquad
B_2=B_1+e_0e_2,\qquad
B_3=B_2+e_0e_3.
\tag{10}
$$

The last two products are already centered and Hermitian. In particular,

$$
\boxed{
\mathcal D_0=gh(Y-ZYZ)-\frac{g^2}{2}(XYZ+ZYX).}
\tag{11}
$$

For completeness, the next contact is

$$
\begin{aligned}
\mathcal D_1={}&\mathcal D_0
+\frac{g^2}{2}(XZY+YZX)+\frac{gh}{2}(YZZ+ZZY)
+g(YIZ+ZIY)\\
&-\frac{g^2}{2}(XIYZ+ZYIX)
-g(ZYZZ+ZZYZ)-\frac{gh}{2}(ZYIZ+ZIYZ).
\end{aligned}
\tag{12}
$$

Ordered contact products can also be retained if desired. In the zero-momentum quotient, $e_0e_1=P_1+\tau(e_0e_1)I-ij/2$, because $i[e_0,e_1]=j_1$. The raw contact $j_0e_0-e_0j_1$ equals $\mathcal D_0+(i/2)\delta_0j$, whereas the raw $r=1$ source equals $\mathcal D_1$. Hence the only change to the current contact is an explicit local coboundary, and the raw $r=0$ primitive is $B_0+ij/2$. The Hermitian convention in (5) directly matches the balanced descendant sector.

## Norm and spectral estimate

For any local $B$, functional calculus gives

$$
m_{\delta_0B}(\rho)
=\int\frac{\rho x^2}{\rho^2+x^2}\,d\mu_B(x)
\le\rho\|B\|^2.
$$

The same spectral calculation proves the window estimate in (2). Integrating the derivative of $e^{t\delta_0}B$ proves (3). In addition,

$$
\sup_{\rho>0}m_{\delta_0B}(\rho)
\le\frac12\langle B,|L_0|B\rangle
\le\frac12\|B\|\|\delta_0B\|,
\tag{13}
$$

because $\rho x^2/(\rho^2+x^2)\le|x|/2$. This gives an unconditional finite constant for each of the contacts $r=0,1,2,3$.

For growing separation, retain the separated-pair Gram estimate $\|\sum_{m\ge4}f_mP_m\|\le\chi\|f\|_2$ from the earlier note. Since

$$
B_r=B_3+\sum_{m=4}^rP_m,
$$

one obtains

$$
\boxed{\|B_r\|\le A+\chi\sqrt{r-3},\qquad r\ge3,
\qquad A=\|B_3\|.}
\tag{14}
$$

Thus the primitive's squared norm grows at most linearly in separation. Combining the new bound with the previous uniform theorem gives

$$
\boxed{
m_{\mathcal D_r}(\rho)
\le\min\left\{2|g|\chi^{3/2},\;
\rho\left(A+\chi\sqrt{r-3}\right)^2\right\},
\qquad r\ge4.}
\tag{15}
$$

For the exact parameters $g=7/5$ and $h=1809/2000$, the contact constant and the next primitive have squared norms

$$
A^2=\frac{5415184313482581}{128000000000000}
\simeq42.3061274491,
$$

$$
\|B_4\|^2=\frac{7242280969285469}{128000000000000}
\simeq56.5803200725.
\tag{16}
$$

The finite contact norms are also explicit:

| Primitive | Squared norm, approximate |
| --- | ---: |
| $B_0$ | $1.30049225772$ |
| $B_1$ | $11.3033814522$ |
| $B_2$ | $27.6228747006$ |
| $B_3$ | $42.3061274491$ |
| $B_4$ | $56.5803200725$ |

All exact fractions and every anchored coefficient of $B_0,\ldots,B_4$ are retained in [the contact archive](relative-contact-check.json). No finite support is used to truncate the spectral arguments.

## The local source left outside the channel

Equations (11)–(12) have no $XY$ or $YX$ coefficient. For $r\ge2$, each nonzero monomial in $\mathcal D_r$ contains the two-letter current factor and at least one nonidentity letter in its disjoint energy factor, so its span is at least three. Thus

$$
\boxed{\langle XY+YX,\mathcal D_r\rangle=0
\quad\text{for every }r\ge0.}
\tag{17}
$$

The same orthogonality holds for the closed linear span of all these vectors. Consequently the forced local component of the balanced descendant is not supplied merely by adding the finite relative-current contacts.

An explicit local coboundary simplifies the remaining question. Direct Pauli algebra gives

$$
\delta_0Z=2gY,\qquad
\delta_0ZZ=2g(YZ+ZY),
$$

$$
\delta_0(XZ+ZX)
=-2h(YZ+ZY)+2g(XY+YX)-4Y-4ZYZ.
\tag{18}
$$

Combining these identities proves (4). Its primitive has norm

$$
\|B_v\|^2
=\frac{1+h^2/4}{g^4}+\frac1{2g^2}
=\frac{34952481}{61465600}
\tag{19}
$$

at the specified parameters. In particular,

$$
\boxed{P_0^{\rm inv}v=\frac2g P_0^{\rm inv}(ZYZ).}
\tag{20}
$$

The triangle inequality for the positive Abel norm gives, at every $\rho>0$,

$$
\boxed{
\left|\sqrt{m_v(\rho)}-\frac2{|g|}\sqrt{m_{ZYZ}(\rho)}\right|
\le\sqrt\rho\,\|B_v\|.}
\tag{21}
$$

The corresponding spectral-window difference is at most $\epsilon\|B_v\|$. Therefore bounded Abel response near zero for one of $v,ZYZ$ implies it for the other, and their invariant projections vanish together. The additional local cancellation in [local-source-inverse.md](local-source-inverse.md) now proves that both invariant projections vanish and both Abel responses are $O(\rho)$, with explicit finite constants.

For the actual joint transfer curve, the earlier bounded-coefficient estimate $\eta m_{\beta_\eta v}(\rho)\le2|\beta_\eta|^2\eta/\rho$ already controls the forced contact whenever $\rho=\eta^{2/3}$ and $\beta_\eta$ stays bounded. That observation does not require (20) or (21), and neither observation controls an arbitrary parameter-dependent component orthogonal to the relative-current channel.

## Exact finite check

[check_relative_contact.py](check_relative_contact.py) reuses the exact Pauli commutator in [current_moment.py](current_moment.py). It checks the displayed $P_0,P_1,\mathcal D_0,\mathcal D_1$ coefficients; verifies $\delta_0B_r=\mathcal D_r$ for $r=0,\ldots,4$; verifies (4); and checks the absent $XY,YX$ contact coefficients. All eleven checks pass. The argument (6)–(7), rather than finite extrapolation, proves the identities at every separation.

Reproduce from the repository root:

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_relative_contact.py --output research/ising-energy-diffusion/work/relative-contact-check.json
```

The exact primitives close the finite contact boundary of the relative-current channel and strengthen its fixed-source spectral behavior. The later three-site inverse also controls the additional local block containing $v$ and $ZYZ$. The unresolved issue is the larger balanced descendant beyond these controlled local and relative-current sources.
