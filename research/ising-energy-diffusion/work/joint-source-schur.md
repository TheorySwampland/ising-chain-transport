# Schur representation of the joint source cost

Date: 2026-11-15. Status: exact operator identities for the joint corrector problem, specialized to the actual balanced Ising vertex. The required bound along the transfer path remains unproved. No comparison dynamics or numerical extrapolation is used.

## Result

Use $\delta=iL_0$, the physical symmetric current $j=g(YZ-ZY)$, and the balanced vertex $C=(\mathsf T_L-\mathsf T_R)/2$ from [the balanced gauge](balanced-descendant.md). Thus $\delta^\dagger=-\delta$, $C^\dagger=C$, and $\|C\|=2g$. For $\eta,\rho,\lambda>0$, write

$$
\begin{aligned}
J_\lambda(a,b)={}&\eta\|a\|^2+\eta^{-1}\|j-\delta a\|^2\\
&+\lambda\eta\left[\rho\|b\|^2+\rho^{-1}\|Ca-\delta b\|^2\right],
\qquad
\mathcal J_\lambda(\eta,\rho)=\inf_{a,b\in D(\delta)}J_\lambda(a,b).
\end{aligned}
\tag{1}
$$

Set

$$
E_\nu=\frac{\nu}{\nu^2+L_0^2},\qquad
A_\nu=E_\nu^{-1}=\nu+\frac{L_0^2}{\nu},\qquad
m_j(\nu)=\langle j,E_\nu j\rangle.
$$

There are three useful exact representations.

* With $M_\rho=I+\lambda CE_\rho C$ and the positive closed-form operator $H_\rho=\delta^\dagger M_\rho^{-1}\delta$,

    $$
    \boxed{\mathcal J_\lambda(\eta,\rho)
    =\eta\langle j,(\eta^2+H_\rho)^{-1}j\rangle.}
    \tag{2}
    $$

* If $a_0=-\delta(\eta^2+L_0^2)^{-1}j$ is the canonical first corrector, $w=Ca_0$, and $t=\lambda\eta$, then

    $$
    \boxed{\mathcal J_\lambda-m_j(\eta)
    =t\langle w,(A_\rho+tCE_\eta C)^{-1}w\rangle.}
    \tag{3}
    $$

    The additional positive term in the denominator records the permitted adjustment of the first corrector. Controlling (3) is potentially weaker than controlling the canonical descendant $t\langle w,E_\rho w\rangle$.

* There is a fixed skew-adjoint operator on four copies of the fluctuation space whose resolvent, with explicitly unequal damping in its four copies, has scalar response $\mathcal J_\lambda$. Its construction is given below. It is not an ordinary fixed-generator Abel limit on the transfer path.

The actual identity $\delta j=2hC(XY+YX)$ further turns a uniform joint bound into a precise stability condition for one fixed local-source matrix element, rather than an estimate for a canonical moving source. This does not prove that condition.

## Elimination and positive spectrum

For each fixed $a$, minimizing over $b$ gives

$$
\inf_b\left[\rho\|b\|^2+\rho^{-1}\|Ca-\delta b\|^2\right]
=\langle Ca,E_\rho Ca\rangle.
$$

Therefore

$$
\mathcal J_\lambda
=\inf_a\left[\eta\langle a,M_\rho a\rangle
+\eta^{-1}\|j-\delta a\|^2\right].
\tag{4}
$$

For fixed positive parameters $M_\rho$ is bounded, positive, and boundedly invertible. The form

$$
h_\rho[x]=\|M_\rho^{-1/2}\delta x\|^2,
\qquad x\in D(\delta),
$$

is closed, because its form norm is equivalent to the graph norm of $\delta$. This defines the self-adjoint positive operator $H_\rho$ in (2), without assuming that $C$ commutes with $L_0$ or preserves every generator domain.

At the unique minimizer put $x=(j-\delta a)/\eta$. The normal equation is

$$
\eta M_\rho a+\delta x=0,
\qquad
(\eta+H_\rho/\eta)x=j.
$$

The minimized quadratic form is $\langle j,x\rangle$, proving (2). Equivalently, define

$$
D_{\eta,\rho,\lambda}
=\eta^2+L_0^2+\lambda\eta^2 CE_\rho C.
$$

Its last term is a bounded positive perturbation for each positive parameter pair. The optimum and minimum are

$$
a_*=-D_{\eta,\rho,\lambda}^{-1}\delta j,
$$

$$
\boxed{\mathcal J_\lambda
=\frac1\eta\left[\|j\|^2
-\langle\delta j,D_{\eta,\rho,\lambda}^{-1}\delta j\rangle\right].}
\tag{5}
$$

The cancellation in (5) is exact; treating its two terms separately gives a useless inverse-$\eta$ bound. Formula (2) is its manifestly positive version. For each fixed $\rho,\lambda$ it is a scalar spectral transform of $H_\rho$. As $\rho\downarrow0$, that operator changes, so a theorem for a single fixed spectral measure does not settle the joint limit.

## Adjustment of the canonical corrector

The one-source completion of squares gives

$$
\eta\|a\|^2+\eta^{-1}\|j-\delta a\|^2
=m_j(\eta)+\|A_\eta^{1/2}(a-a_0)\|^2.
\tag{6}
$$

Set $y=A_\eta^{1/2}(a-a_0)$, $h_0=E_\rho^{1/2}Ca_0$, and

$$
K_{\eta,\rho}=E_\rho^{1/2}CE_\eta CE_\rho^{1/2}\ge0.
$$

Minimizing the resulting squared norm plus $t$ times another squared norm gives

$$
\mathcal J_\lambda-m_j(\eta)
=t\langle h_0,(I+tK_{\eta,\rho})^{-1}h_0\rangle.
\tag{7}
$$

Conjugation by $E_\rho^{1/2}$ proves (3). The selected first vector is explicitly

$$
\boxed{a_*=a_0-tE_\eta C(A_\rho+tCE_\eta C)^{-1}Ca_0.}
\tag{8}
$$

Thus the change in the first corrector is determined by a second positive solve. It can depend on both $\eta$ and $\rho$, as allowed in the pointwise transfer theorem in [the joint certificate](descendant-certificate.md).

Suppose the initial response is bounded. Then a uniform bound on (7) along the actual transfer path is equivalent to a uniform joint bound. It is sufficient to bound the canonical cost $\eta m_{Ca_0}(\rho)$, but the exact criterion only asks for its response after the denominator in (7) is included. No assertion is made that the two conditions separate for this particular Ising generator; the exact comparison has a frequency-dependent loss.

## Canonical cost from coupled secants

Define $H_{\rm can}=\eta\|h_0\|^2=\eta m_{Ca_0}(\rho)$. Since

$$
\|K_{\eta,\rho}\|
\le\frac{\|C\|^2}{\eta\rho},
$$

equation (7) gives

$$
\boxed{
\frac{\lambda H_{\rm can}}{1+\lambda\|C\|^2/\rho}
\le\mathcal J_\lambda-m_j(\eta)
\le\lambda H_{\rm can}.}
\tag{9}
$$

In particular,

$$
\frac{\mathcal J_\lambda-m_j(\eta)}\lambda
\le H_{\rm can}
\le\left(1+\frac{4\lambda g^2}{\rho}\right)
\frac{\mathcal J_\lambda-m_j(\eta)}\lambda.
\tag{10}
$$

The function $\lambda\mapsto\mathcal J_\lambda$ is increasing and concave, and

$$
\left.\frac{d\mathcal J_\lambda}{d\lambda}\right|_{\lambda=0+}
=H_{\rm can}.
\tag{11}
$$

These statements follow either by differentiating (7) or because (1) is an infimum of affine functions of $\lambda$. At positive $\lambda$ its derivative equals $\eta m_{Ca_*}(\rho)$, the descendant cost of the adjusted optimizer.

Consequently certified coupled and uncoupled values can bound the canonical cost by a secant. For example, if $L_\lambda\le\mathcal J_\lambda\le U_\lambda$ and $L_0\le m_j(\eta)\le U_0$, then

$$
\frac{(L_\lambda-U_0)_+}{\lambda}
\le H_{\rm can}
\le\left(1+\frac{4\lambda g^2}{\rho}\right)
\frac{U_\lambda-L_0}{\lambda}.
\tag{12}
$$

Choosing $\lambda\lesssim\rho/(4g^2)$ controls the multiplicative loss. It also divides the value uncertainty by a small $\lambda$, so accurate differences are needed. This is a computational bridge to the existing stationary canonical certificate, not an all-scale estimate.

## Fixed skew-adjoint enlargement

Let $F=(j,0,0,0)$ and define, on $D(\delta)^4$,

$$
\mathbb K=
\begin{pmatrix}
0&\delta&0&0\\
\delta&0&C&0\\
0&-C&0&\delta\\
0&0&\delta&0
\end{pmatrix},
\qquad
\mathbb D=
\operatorname{diag}\left(\eta,\eta,
\frac{\rho}{\lambda\eta},\lambda\eta\rho\right).
\tag{13}
$$

The operator $\mathbb K$ is skew-adjoint: its two diagonal $2\times2$ blocks are unitarily equivalent to $\delta\oplus(-\delta)$, and the coupling through $C$ is a bounded skew-adjoint perturbation. It is independent of all three positive parameters. The positive diagonal matrix $\mathbb D$ makes $\mathbb D+\mathbb K$ invertible.

At the optimum set

$$
x=\frac{j-\delta a}{\eta},
\qquad
y=\frac{\lambda\eta}{\rho}(Ca-\delta b).
$$

The four normal equations are exactly

$$
(\mathbb D+\mathbb K)(x,a,y,b)=F.
$$

Taking the real part of its quadratic form proves

$$
\boxed{
\mathcal J_\lambda
=\operatorname{Re}\langle F,(\mathbb D+\mathbb K)^{-1}F\rangle
=\|\mathbb D^{1/2}(\mathbb D+\mathbb K)^{-1}F\|^2.}
\tag{14}
$$

The four copies can be restricted exactly to the following symmetry subspaces, in order:

| Copy | Linear $Y$ parity | Reflection |
| --- | --- | --- |
| $x$ | Odd | Odd |
| $a$ | Even | Odd |
| $y$ | Odd | Even |
| $b$ | Even | Even |

The restrictions are invariant under the corresponding block action: $\delta$ changes $Y$ parity and preserves reflection, while $C$ changes both. No unknown invariant spectral projection has been discarded.

In the late part of the transfer path, $\eta\asymp s^{3/2}$, $\rho\asymp s$, and fixed $\lambda$ give

$$
\mathbb D\asymp
\operatorname{diag}(s^{3/2},s^{3/2},s^{-1/2},s^{5/2}).
\tag{15}
$$

One copy has increasing damping while another has much smaller damping than $\eta$. Hence (14) is a singular anisotropic resolvent problem, not an ordinary Abel limit for the fixed $\mathbb K$. When $\rho=\eta$ and $\lambda=1/\eta$, all four entries instead equal $\eta$, but that choice changes the weighted corrector problem. The enlarged operator does not represent an additional physical Ising Hamiltonian.

## Fixed local-source criterion

Here the actual Ising algebra gives more than a generic quadratic representation. Put $d=XY+YX$. The exact identities in [the vertex-kernel obstruction](vertex-kernel-obstruction.md) are

$$
\delta j=2hCd,
\qquad Cd=g(XZ-ZX),
\qquad \|j\|^2=2g^2.
\tag{16}
$$

Define the positive operator

$$
G_\lambda=C D_{\eta,\rho,\lambda}^{-1}C.
$$

Equation (5) becomes

$$
\boxed{
\mathcal J_\lambda
=\frac{2g^2-4h^2\langle d,G_\lambda d\rangle}{\eta},
\qquad
\langle d,G_\lambda d\rangle
=\frac{g^2}{2h^2}-\frac{\eta\mathcal J_\lambda}{4h^2}.}
\tag{17}
$$

Also $0\le G_\lambda\le G_0$ and

$$
\boxed{
\mathcal J_\lambda-m_j(\eta)
=\frac{4h^2}{\eta}\langle d,(G_0-G_\lambda)d\rangle.}
\tag{18}
$$

Thus, conditional on bounded initial response, the needed joint bound is equivalent to

$$
\langle d,(G_0-G_\lambda)d\rangle=O(\eta)
\tag{19}
$$

along the transfer path. It is a quantitative stability condition for a single fixed local-source matrix element under the positive perturbation $\lambda\eta^2CE_\rho C$. Its coefficient is small, but its unperturbed resolvent is singular; smallness of the coefficient alone does not prove (19). The ordinary resolvent inequality gives

$$
0\le\langle d,(G_0-G_\lambda)d\rangle
\le\lambda\eta^2\langle G_0d,E_\rho G_0d\rangle
=\frac{\lambda\eta}{4h^2}H_{\rm can},
$$

which recovers the sufficient canonical condition without showing it is necessary. The exact inverse in (18) retains adjustment of the first corrector.

The same local identity forces a static descendant form factor. If $r=j-\delta a$, then

$$
\langle d,Ca\rangle
=\frac{\langle j,r\rangle-2g^2}{2h}.
\tag{20}
$$

For a small first residual it approaches $-g^2/h$. This does not imply large low-frequency mass. Indeed weighted Cauchy–Schwarz gives only

$$
m_{Ca}(\rho)
\ge\frac{(2g^2-\sqrt2g\|r\|)_+^2}
{4h^2\left(2\rho+\|\delta d\|^2/\rho\right)}.
\tag{21}
$$

Direct Pauli algebra yields

$$
\delta d=2(ZXX+XXZ-ZYY-YYZ)
+4h(XX-YY)-2g(XZ+ZX),
$$

$$
\|\delta d\|^2=16+32h^2+8g^2.
$$

The lower bound (21) is only of order $\rho$ at small frequency, and its contribution to the joint cost is of order $\eta\rho$. The forced local form factor is therefore compatible with bounded joint cost. The unresolved content of (19) is spectral, not a norm or finite-word overlap condition.

There is an unconditional scalar lower certificate with the same scale. In the dual functional from [the joint certificate](descendant-certificate.md), choose $x=\alpha j$ and $y=-2h\alpha d$. Equation (16) cancels $\delta x+Cy$ exactly. Maximizing over the real scalar $\alpha$ gives

$$
\boxed{
\mathcal J_\lambda\ge
\frac{\lambda\eta(2g^2)^2}
{\lambda\eta^2(2g^2)+4h^2\left(2\rho+\|\delta d\|^2/\rho\right)}.}
\tag{22}
$$

This is again only of order $\eta\rho$ at small frequencies. It quantifies what the local cancellation proves without assigning it an unproved spectral implication.

## What initial criticality supplies automatically

Because $I\le M_\rho\le q_\rho^2I$, where

$$
q_\rho=\sqrt{1+\lambda\|C\|^2/\rho}
=\sqrt{1+4\lambda g^2/\rho},
$$

positive form ordering gives

$$
\frac{L_0^2}{q_\rho^2}\le H_\rho\le L_0^2,
\qquad
\boxed{m_j(\eta)\le\mathcal J_\lambda(\eta,\rho)
\le q_\rho m_j(\eta q_\rho).}
\tag{23}
$$

The upper bound can also be obtained constructively by setting $b=0$ and using the canonical first corrector at frequency $\eta q_\rho$. If the initial Abel response is uniformly bounded near zero, (23) supplies $\mathcal J_\lambda=O(\rho^{-1/2})$ whenever $\eta q_\rho\to0$. At $\rho\asymp s$ this is $O(s^{-1/2})$. For $s^{-1/2}\ll T=o(s^{-3/2})$, choosing $\eta\asymp1/T$ in the general transfer bound gives a displacement squared of order $s^{3/2}T$; shorter times follow directly from the source norm. Thus this automatic estimate recovers the earlier $3/2$ onset bound after choosing the frequencies appropriately. It does not produce the improvement supplied by a uniform joint cost, and keeping $\eta=s^{3/2}$ fixed in that comparison would leave a nonvanishing endpoint error.

The exact Schur reduction therefore identifies a smaller source problem without solving it. A usable improvement would establish (19), or directly bound (3) or (14), at the required pairs of frequencies. Uniform bounds on the whole $C$ channel are already excluded by [the odd-current slow vectors](odd-current-slow-sector.md). Neither that obstruction nor the static identity (20) decides the selected joint problem.

The [single-curve transfer estimate](joint-transfer-curve.md) further reduces the sufficient uniformity target to $\lambda=1$, $\eta=s^{3/2}$, $\rho=s$. A bounded joint cost on that curve gives the conditional $7/4$ conclusion; control of the whole two-frequency wedge is not required.
