# Descendant residual certificate

Date: 2026-11-15. Status: exact stationary and primal–dual identities, with retained-data feasibility estimates. No new source solve, large contraction, or parameter grid was run.

Two different questions have useful certificates. A three-pair stationary functional controls the descendant of a **fixed canonical first corrector**, including uncertainty in that corrector. A simpler joint quadratic functional certifies an **explicitly selected first corrector and descendant pair**, with four exact defect squares. The latter avoids canonical approximation entirely and fits a pointwise transfer argument that permits the selected first vector to depend on both frequencies.

The formulas below use an arbitrary fixed source $f$ and bounded self-adjoint vertex $\mathsf C$. The intended balanced Ising specialization is

$$
f=j=g(YZ-ZY),\qquad
\mathsf C=\mathsf T_-=(\mathsf T_L-\mathsf T_R)/2,
\qquad \|\mathsf C\|\le2g.
$$

Here $\mathsf T_R$ is the reflection of the left-endpoint operator $\mathsf T_L$ onto the right endpoint of an anchored word.

They also apply algebraically to the earlier source $u=ZY$ and left vertex $\mathsf T_L$ in [boundary-descendant.md](boundary-descendant.md), but those define a different canonical observable. No equivalence between the two descendant bounds is assumed here. In particular the removable balanced-gauge component $\mathsf T_+$ need not be controlled by the intended computation.

## Canonical target

Work with the full zero-momentum generator, writing $\delta=iL_0$. For $\eta,\rho>0$ define

$$
a_*=-\delta(\eta^2-\delta^2)^{-1}f,\qquad
H_f^{\mathsf C}(\eta,\rho)
=\eta\left\langle\mathsf Ca_*,
\frac{\rho}{\rho^2-\delta^2}\mathsf Ca_*\right\rangle,
\qquad \kappa\ge\|\mathsf C\|.
$$

For any source $s$ introduce the [usual pair functionals](corrector-variational.md)

$$
P_{\nu,s}(v)=\nu\|v\|^2+\nu^{-1}\|s-\delta v\|^2,
\qquad
D_{\nu,s}(w)=2\operatorname{Re}\langle s,w\rangle
-\nu\|w\|^2-\nu^{-1}\|\delta w\|^2.
$$

Their exact gap is

$$
G_{\nu,s}(v,w)
=\frac{\|s-\delta v-\nu w\|^2+\|\delta w+\nu v\|^2}{\nu}.
\tag{1}
$$

All sources and trials may be complex; the source need not have unit norm.

## Stationary enclosure

Choose three finite local pairs in this order:

* $(a,b_0)$ for source $f$ at frequency $\eta$;
* $(p,b)$ for the selected source $\mathsf Ca$ at frequency $\rho$;
* $(r,c)$ for the selected adjoint source $\mathsf Cb$ at frequency $\eta$.

The two auxiliary sources are known from selected trials, rather than assumed exact canonical descendants. Set

$$
\Gamma_0=G_{\eta,f}(a,b_0),\qquad
\Gamma_1=G_{\rho,\mathsf Ca}(p,b),\qquad
\Gamma_2=G_{\eta,\mathsf Cb}(r,c),
$$

$$
e_1=f-\delta a-\eta b_0,\qquad e_2=\delta b_0+\eta a.
$$

Define

$$
\boxed{\Phi=
\eta D_{\rho,\mathsf Ca}(b)
+2\operatorname{Re}\langle e_1,\delta c\rangle
-2\eta\operatorname{Re}\langle e_2,c\rangle.}
\tag{2}
$$

Then

$$
\boxed{
\max\{0,\Phi-\Delta\}\le H_f^{\mathsf C}(\eta,\rho)
\le\Phi+\Delta+\Theta,}
\tag{3}
$$

where

$$
\Delta=2\eta\sqrt{\Gamma_0\Gamma_2},\qquad
\Theta=\left(\sqrt{\eta\Gamma_1}
+\kappa\sqrt{\frac{\Gamma_0}{\rho}}\right)^2.
\tag{4}
$$

If the middle and adjoint pairs are exact for their selected sources, this reduces to

$$
0\le H_f^{\mathsf C}-\Phi\le\frac{\kappa^2\Gamma_0}{\rho}.
\tag{5}
$$

Thus the first-corrector error enters quadratically. There is no linear first-error term multiplied by the size of the descendant solution, and $\Delta$ has no explicit inverse power of $\rho$.

### Proof

Let

$$
E=\eta-\delta^2/\eta,\qquad B=\rho-\delta^2/\rho,
\qquad h=-\delta f/\eta.
$$

Here $h$ is the form functional $\langle h,v\rangle=\eta^{-1}\langle f,\delta v\rangle$, so $f\in\mathcal H$ suffices. Then $a_*=E^{-1}h$. The corresponding graph norm is

$$
\|v\|_E^2=\eta\|v\|^2+\eta^{-1}\|\delta v\|^2,
$$

and similarly for $B$. Define normal residuals in the form-dual sense:

$$
R_0=h-Ea,\qquad R_1=\mathsf Ca-Bb,\qquad
R_2=\mathsf Cb-Ec.
$$

No second commutator needs to be evaluated. Indeed

$$
R_0=-\eta^{-1}\delta e_1-e_2,
\qquad
\langle R_0,c\rangle
=\eta^{-1}\langle e_1,\delta c\rangle-\langle e_2,c\rangle.
\tag{6}
$$

Consequently $\Phi=\eta D_{\rho,\mathsf Ca}(b)+2\eta\operatorname{Re}\langle R_0,c\rangle$, stationary at

$$
a=a_*,\qquad b=B^{-1}\mathsf Ca_*,\qquad c=E^{-1}\mathsf Cb.
$$

Writing $x=E^{-1}R_0=a_*-a$, expansion and square completion give exactly

$$
\boxed{
H_f^{\mathsf C}-\Phi=
\eta\bigl\|B^{-1/2}(R_1+\mathsf Cx)\bigr\|^2
+2\eta\operatorname{Re}\langle R_0,E^{-1}R_2\rangle.}
\tag{7}
$$

The three pair gaps bound $\|E^{-1/2}R_0\|^2$, $\|B^{-1/2}R_1\|^2$, and $\|E^{-1/2}R_2\|^2$ by $\Gamma_0,\Gamma_1,\Gamma_2$, respectively. Since $E\ge\eta$ and $B\ge\rho$,

$$
\sqrt\eta\|B^{-1/2}\mathsf C E^{-1}R_0\|
\le\kappa\sqrt{\Gamma_0/\rho}.
$$

Cauchy–Schwarz proves (3)–(4). Form-dual notation permits trials in $D(\delta)$, without requiring $D(\delta^2)$ regularity. Every displayed computable quantity uses only first commutators.

The remaining $\kappa^2\Gamma_0/\rho$ term is not a proof of descendant regularity. Making it vanish on $\rho=\eta^2$ by this bound requires $\Gamma_0=o(\eta^2)$, equivalently $\|e_1\|^2+\|e_2\|^2=o(\eta^3)$. Bounded first primal cost alone gives no such approximation accuracy. Improved control of the particular propagated residual $\mathsf C E^{-1}R_0$ would be additional information.

### Positive comparison

The simpler two-pair enclosure can be intersected with (3). With

$$
L_1=\eta\max\{0,D_{\rho,\mathsf Ca}(b)\},\quad
U_1=\eta P_{\rho,\mathsf Ca}(p),\quad
s_0=\kappa\sqrt{\Gamma_0/\rho},
$$

source perturbation gives

$$
\bigl[\max\{0,\sqrt{L_1}-s_0\}\bigr]^2
\le H_f^{\mathsf C}\le(\sqrt{U_1}+s_0)^2.
\tag{8}
$$

The stationary correction is useful when the adjoint solve makes $\Delta$ small; it need not dominate every endpoint of (8).

## Flexible-family primal and dual

If the transfer argument permits selecting a first vector separately for each $(\eta,\rho)$, fix $\lambda>0$ and optimize

$$
\boxed{
J_\lambda(a,b)=\eta\|a\|^2+\eta^{-1}\|f-\delta a\|^2
+\lambda\eta\rho\|b\|^2
+\frac{\lambda\eta}{\rho}\|\mathsf Ca-\delta b\|^2.}
\tag{9}
$$

Every explicit pair directly bounds its own first cost and descendant response:

$$
P_{\eta,f}(a)\le J_\lambda(a,b),\qquad
\eta m_{\mathsf Ca}(\rho)\le\eta P_{\rho,\mathsf Ca}(b)
\le J_\lambda(a,b)/\lambda.
$$

There is no canonical-corrector approximation in this statement. A matching dual is

$$
\begin{aligned}
\mathcal D_\lambda(x,y)={}&2\operatorname{Re}\langle f,x\rangle
-\eta\|x\|^2-\frac{\rho}{\lambda\eta}\|y\|^2\\
&-\eta^{-1}\|\delta x+\mathsf C^\dagger y\|^2
-\frac1{\lambda\eta\rho}\|\delta y\|^2.
\end{aligned}
\tag{10}
$$

For arbitrary graph-domain trials the exact gap is

$$
\boxed{\begin{aligned}
J_\lambda-\mathcal D_\lambda={}&
\eta\left\|a+\frac{\delta x+\mathsf C^\dagger y}{\eta}\right\|^2
+\lambda\eta\rho\left\|b+\frac{\delta y}{\lambda\eta\rho}\right\|^2\\
&+\eta^{-1}\|f-\delta a-\eta x\|^2
+\frac{\lambda\eta}{\rho}
\left\|\mathsf Ca-\delta b-\frac{\rho y}{\lambda\eta}\right\|^2.
\end{aligned}}
\tag{11}
$$

Expansion cancels all mixed derivative and vertex terms by skew-adjointness of $\delta$. The resulting four squares certify the global minimum of (9), not merely a compressed finite-space objective. Strong duality follows from the unique coercive graph-form minimizer: its normal equations put $x=(f-\delta a)/\eta$ and $y=\lambda\eta(\mathsf Ca-\delta b)/\rho$ in $D(\delta)$ and make all four squares vanish. The dual maximizer is unique as well. No commutation of $\mathsf C$ with $\delta$ is assumed.

### Pointwise transfer

Suppose $D_k=L_k-L_0=\sigma s\mathsf C+R_k$, $|\sigma|=1$, with $\|D_k\|\le\beta s$, $\|R_k\|\le c_Rs^2$, and normalized energy vector $p_k$ satisfying $L_kp_k=-\sigma s f/\sqrt{s_e}$. For observation time $\tau$, two integrations of the chosen local correctors give

$$
\begin{aligned}
\|(e^{i\tau L_k}-1)p_k\|
\le\frac{s}{\sqrt{s_e}}\big[&
(2+c_Rs^2\tau)\|a\|+\tau\|f-\delta a\|\\
&+s(2+\beta s\tau)\|b\|+s\tau\|\mathsf Ca-\delta b\|\big].
\end{aligned}
$$

One weighted Cauchy–Schwarz inequality therefore yields

$$
\boxed{\begin{aligned}
\|(e^{i\tau L_k}-1)p_k\|^2
\le\frac{s^2}{s_e}J_\lambda(a,b)\Big[
&\frac{(2+c_Rs^2\tau)^2}{\eta}+\tau^2\eta\\
&+\frac{s^2}{\lambda\eta}
\left\{\frac{(2+\beta s\tau)^2}{\rho}+\tau^2\rho\right\}\Big].
\end{aligned}}
\tag{12}
$$

The pair may be selected anew at the parameters used for this observation time. With $s_e$ bounded below, $\lambda=1$, $\rho=2/\tau+\beta s$, and $\eta=1/\tau+s^{3/2}$, a uniform bound on the selected $J_\lambda$ gives freezing for $\tau=o(s^{-7/4})$. It does not require a parameter-independent canonical family. Such a uniform joint-cost bound remains unproved, and the conclusion is still weaker than diffusion.

## Exact evaluation

Equations (1)–(4) and (9)–(11) use only first commutators. For the Ising boundary vertices, which preserve support, every defect lies within the maximum trial support plus one site. The [integer contraction backend](tensor-certificate.md) can evaluate all corresponding complex rational inner products without dropping exterior rows. Rational frequencies, weights, vertices, and selected dyadic cores give rational functionals and squared defects. Integer square-root bounds suffice for (4); the joint gap (11) is rational without square roots.

All stated sources must be retained. In the canonical certificate, if $a,b_0\in Q\mathcal H$ for a known projection commuting with $\delta$, then $R_0\in Q\mathcal H$. One may in that explicitly restricted version use the third source $Q\mathsf Cb$ and take $r,c\in Q\mathcal H$. Otherwise the full third source is required. For the joint objective, projecting a source or a vertex changes the optimized problem unless the corresponding invariant-subspace reduction has been justified. Unknown invariant components cannot be omitted.

## Retained-data feasibility

The [regularized current archives](regularized-current-pair.md) use $j_0=YZ-ZY$. Their reported physical multiplier is $p=g^2/\chi=7840000/15112481$, so the raw source-$j_0$ gap is $\Gamma_{j_0}=\texttt{gap\_exact}/p$. For the balanced physical source $f=j=gj_0$, scaling both retained trials by $g$ gives the exact first gap

$$
\Gamma_0=g^2\Gamma_{j_0}.
$$

The complete support-ten scalar certificates give the following conservative canonical-error budgets with $\kappa=2g$. These are decimal evaluations of saved exact fractions, not descendant responses.

| $\eta$ | $\Gamma_0$ for physical $j$ | $\kappa^2\Gamma_0/\eta^2$ | $s_0$ at $\rho=\eta^2$ |
| --- | ---: | ---: | ---: |
| $1$ | 0.009744753 | 0.076398864 | 0.276403445 |
| $0.3$ | 1.391401878 | 121.206563587 | 11.009385250 |
| $0.1$ | 9.135991479 | 7162.617319303 | 84.632247514 |

Only the complete support-ten $\eta=0.3$ pair is archived as vectors, in [abel-pair-span10-eta3_10.npz](abel-pair-span10-eta3_10.npz), with roughly 392,000 terms per vector. Complete support-eight pairs and support-ten $\eta=1,0.1$ pairs have scalar certificates but no retained vectors. There are no saved $\mathsf T_-$ descendant or adjoint pairs. The finite-momentum memory archives use a different source/generator and cannot inherit these zero-momentum residual bounds.

At $\eta=0.3,0.1$ the norm-transfer canonical uncertainty exceeds the norm of the selected first trial. Thus the available bounds cannot make the lower endpoint of (8) positive, and the conservative quadratic remainder of (3) is too large to resolve an order-one upper response near $\rho=\eta^2$. These statements concern the retained error budgets, not the actual errors or a lower bound on the best attainable certificate. A sufficiently accurate adjoint may still produce a useful stationary lower bound. At $\eta=\rho=1$ the first-error budget is potentially useful, but actual vectors and auxiliary source solves would still have to be obtained.

The earlier $(u=ZY,\mathsf T_L)$ target has a distinct exact reconstruction: with $p_0=QZZ/(4g)$, $\bar a=-a_{j_0}/2+p_0$ and $b_0=-b_{j_0}/2$, one gets

$$
\Gamma_u=\Gamma_{j_0}/4+\eta\|p_0\|^2,
\qquad \|p_0\|^2=\frac{277812025}{11848185104}.
$$

This accounts for its missing canonical even-reflection component instead of identifying $\bar a$ with the canonical optimizer. It does not transfer an old-$\mathsf T_L$ estimate to the balanced $\mathsf T_-$ observable.

No low-frequency canonical grid or large three-pair solve is justified by the retained data alone. The flexible-family objective (9) is the more direct option when only the pointwise transfer bound is sought: it optimizes the two required costs together and has the exact four-defect gap (11), without first resolving a canonical descendant. This note supplies the certificate and feasibility assessment; no new numerical solve or all-scale bound is claimed.

The subsequent [joint implementation](joint-descendant.md) certifies three finite cases of that flexible problem, preserving all four joint trials and both sequential comparison trials. The [single-curve theorem](joint-transfer-curve.md) reduces the sufficient uniformity target to $\rho=\eta^{2/3}$, while the [Schur representation](joint-source-schur.md) describes the exact adjustment of the first corrector. These developments do not turn the canonical error budgets above into bounds on a different observable.
