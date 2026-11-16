# Goal certificate for the canonical output descendant

Date: 2026-11-15. The target is the canonical matrix $\mathcal G_\epsilon=\epsilon(a_*^V)^\dagger C^2a_*^V$ and its largest eigenvalue $\chi_V(\epsilon)$. A short goal-source adjoint gives a new product-error lower certificate using the saved first-pair gap without repeating its commutator actions. A stationary quadratic adjoint and an exact penalty family give complementary upper certificates, with explicit limitations from unresolved canonical error. No new solve is performed in this note.

## Target and saved information

Write

$$
\delta=iL_0,\qquad
E=\epsilon-\delta^2/\epsilon,\qquad
h=-\delta V/\epsilon,\qquad
a_*=E^{-1}h,
$$

$$
\boxed{\mathcal G_\epsilon=\epsilon(Ca_*)^\dagger Ca_*\succeq0,
\qquad \chi_V=\lambda_{\max}(\mathcal G_\epsilon).}
\tag{1}
$$

Here $V=(q_1,q_2)/\sqrt2$ is the normalized physical output map, and $C$ is the balanced endpoint vertex with $\|C\|=\kappa=2g$. The normal operator is interpreted through its coercive graph form, so local trials need only first commutators.

For a saved primal–dual pair $(A,B)$ define

$$
e_1=V-\delta A-\epsilon B,
\qquad e_2=\delta B+\epsilon A,
\qquad
\Delta=\epsilon^{-1}(e_1^\dagger e_1+e_2^\dagger e_2).
$$

Then

$$
(a_*-A)^\dagger E(a_*-A)\preceq\Delta.
\tag{2}
$$

The [saved endpoint postprocess](output-descendant-cost.md) uses (2) only through $\epsilon(C(a_*-A))^\dagger C(a_*-A)\preceq\kappa^2\Delta$. At $\epsilon=0.1$, this yields no positive lower bound and a final canonical upper bound about $1.125394$. The selected trial value about $0.064955$ is not substituted for (1).

## Short goal-source adjoint

Choose a finite local goal vector $w$ of odd $Y$ parity and odd reflection. Set

$$
f=Cw,
$$

which has even $Y$ parity and even reflection. Let $R_\epsilon=(\epsilon-\delta)^{-1}$ and let $S$ be linear $Y$ parity. Since $R_\epsilon V=b_*-a_*$, with $b_*$ odd and $a_*$ even,

$$
\boxed{z:=w^\dagger Ca_*=-f^\dagger R_\epsilon V.}
\tag{3}
$$

One may replace $f$ by $Q_0Cw$ for the known energy-complement projection $Q_0$: both $a_*$ and $R_\epsilon V$ are orthogonal to the conserved energy vector. The projection preserves the required symmetries. This removes a known irrelevant source component without discarding any unknown invariant projection.

This row has two source coordinates. The saved right trial is $X_V=B-A$, and its residual is $E_V=e_1+e_2$. The two defects have opposite $Y$ parity, hence their cross Gram vanishes exactly and

$$
E_V^\dagger E_V=\epsilon\Delta.
\tag{4}
$$

Choose one new right trial $x_f$ for $R_\epsilon f$, with full residual

$$
r_f=f-(\epsilon-\delta)x_f,\qquad
\Gamma_f=\|r_f\|^2/\epsilon.
$$

Chiral stationarity gives the row center

$$
\widehat z=-\bigl[f^\dagger X_V+(Sx_f)^\dagger E_V\bigr].
$$

The identity $(\epsilon-\delta)^\dagger S=S(\epsilon-\delta)$ provides an implementation form requiring only the new residual:

$$
\boxed{\widehat z=x_f^\dagger V-(Sr_f)^\dagger X_V.}
\tag{5}
$$

Thus saved $X_V$ and $\Delta$ suffice. No old $\delta A$, $\delta B$, or old residual vector needs to be recomputed. The exact error identity and its matrix consequence are

$$
z-\widehat z=-(Sr_f)^\dagger R_\epsilon E_V,
\qquad
\boxed{(z-\widehat z)^\dagger(z-\widehat z)\preceq\Gamma_f\Delta.}
\tag{6}
$$

The uncertainty is a product of the new goal residual and the saved source residual. It contains no global $2g$ norm-transfer factor.

Since orthogonal projection onto $w$ cannot increase descendant norm, every nonzero coefficient vector $c$ gives the rigorous canonical bound

$$
\boxed{
\chi_V\ge\frac{\epsilon}{\|w\|^2\|c\|^2}
\left[|\widehat zc|-\sqrt{\Gamma_f\,c^\dagger\Delta c}\right]_+^2.
}
\tag{7}
$$

This certifies a feature of the canonical corrector even if the rest of its Hilbert-space uncertainty remains large.

### Stopping criterion

If $\Delta>0$, the source-error ellipsoid excludes a zero exact row precisely when

$$
\boxed{\widehat z\Delta^{-1}\widehat z^\dagger>\Gamma_f.}
\tag{8}
$$

The direction $c=\Delta^{-1}\widehat z^\dagger$ realizes this separating test. Singular $\Delta$ is handled by its pseudoinverse together with the error range condition; a nonzero center component outside that range already excludes a zero row.

For a desired lower bound $L>0$, a chosen unit direction $c$ succeeds once

$$
\sqrt{\Gamma_f\,c^\dagger\Delta c}
<|\widehat zc|-\sqrt{L\|w\|^2/\epsilon},
$$

with a positive right side. The center and residual are recomputed for the new goal trial only. This gives an assessable stopping rule for one targeted solve, unlike a requirement to make the entire original primal–dual gap small.

Scaling $w$ changes both sides of (8) by the same factor. Goal choice should therefore use overlap and achievable residual, rather than its arbitrary normalization. A short portion of the saved $CA$ can nominate a goal; the resulting selected overlap is only a proposal until (6)–(8) certify the canonical row.

## Cayley refinement

The resolvent occupies a smaller operator disk than the norm bound used in (6). For every skew-adjoint $\delta$,

$$
R_\epsilon=\frac{I+\mathcal U_\epsilon}{2\epsilon},
\qquad
\mathcal U_\epsilon=(\epsilon+\delta)(\epsilon-\delta)^{-1}
\quad\text{is unitary}.
$$

Consequently

$$
\left\|R_\epsilon-\frac{I}{2\epsilon}\right\|
=\frac1{2\epsilon}.
$$

Retain the known cross-residual contraction in the exact error identity (6), and shift the row center to

$$
\boxed{
\widetilde z=\widehat z-\frac{r_f^\dagger S E_V}{2\epsilon}.
}
\tag{8a}
$$

The remaining uncertainty is halved in norm and quartered as a Gram bound:

$$
\boxed{
(z-\widetilde z)^\dagger(z-\widetilde z)
\preceq\frac{\Gamma_f}{4}\Delta.
}
\tag{8b}
$$

Every bound and stopping test above therefore improves by replacing $\widehat z$ with $\widetilde z$ and $\Gamma_f$ with $\Gamma_f/4$. In particular, the refined positive-row test is

$$
\widetilde z\Delta^{-1}\widetilde z^\dagger>\Gamma_f/4.
\tag{8c}
$$

The center must be shifted; dividing the old error radius by two without (8a) is invalid. The improvement needs no new resolvent solve or assumption about the canonical corrector.

For finite local goal trials, integration by parts evaluates the cross term without applying the generator to the old source trials:

$$
\boxed{
r_f^\dagger S E_V
=r_f^\dagger S V
-[S(\epsilon r_f-\delta r_f)]^\dagger X_V.
}
\tag{8d}
$$

Only the new goal residual derivative is needed. When forming the last inner product, only its projection onto the saved $X_V$ support contributes. This is an exact contraction identity; it does not truncate the residual norm used in $\Gamma_f$. If $r_f$ itself was not retained, reconstructing it first requires the action on the new goal trial $x_f$, but still no action on old $A,B$.

For raw source columns $q_j$ with normalized $V_j=q_j/\sqrt2$, write $\widetilde z=\widetilde r/\sqrt2$. Using the normalized saved $\Delta$, the rational direction $d=\Delta^{-1}\widetilde r^\dagger$ gives the test $\widetilde r\Delta^{-1}\widetilde r^\dagger/2>\Gamma_f/4$. The squared directional signal is $|\widetilde r d|^2/(2\|d\|^2)$ and the error squared is $(\Gamma_f/4)d^\dagger\Delta d/\|d\|^2$, so outward rational square-root bounds suffice without adjoining $\sqrt2$.

The same refinement applies to a full chiral stationary matrix. If its exact error is $E^\dagger S R_\epsilon E$, shift its Hermitian center by $E^\dagger S E/(2\epsilon)$. The remaining Loewner radius is $E^\dagger E/(2\epsilon)$. For the finite goal frame below, shift $\widehat Z$ by $-R_F^\dagger S E_V/(2\epsilon)$ and replace $\Gamma_F$ by $\Gamma_F/4$ in its contraction factorization and all subsequent frame bounds.

## Finite goal frame and matrix bound

For several independent local goals, write $W=(w_1,\ldots,w_r)$ and $N=W^\dagger W>0$. Let $Z=W^\dagger Ca_*$, and let $\widehat Z$ be the stationary matrix obtained from their goal trials. Their full residual Gram, divided by $\epsilon$, is $\Gamma_F$. The error has a contraction factorization

$$
Z-\widehat Z=\Gamma_F^{1/2}K\Delta^{1/2},\qquad \|K\|\le1.
$$

Put $\rho_F=\|N^{-1/2}\Gamma_FN^{-1/2}\|$. Projection onto the goal frame gives $\mathcal G_\epsilon\succeq\epsilon Z^\dagger N^{-1}Z$. Consequently, for every $\theta>0$,

$$
\boxed{
\mathcal G_\epsilon\succeq
\frac{\epsilon}{1+\theta}\widehat Z^\dagger N^{-1}\widehat Z
-\frac{\epsilon\rho_F}{\theta}\Delta.
}
\tag{9}
$$

No positive-part clipping of a matrix lower bound is used. A scalar lower endpoint is $\max(0,\lambda_{\max}$ of the right side$)$, or the sharper directional bound (7).

For a complementary upper certificate, let $Q_W=WN^{-1}W^\dagger$ and compute only the selected endpoint Gram

$$
H_\perp=\epsilon(CA)^\dagger(I-Q_W)CA.
$$

For arbitrary $\theta,\phi>0$,

$$
\boxed{\begin{aligned}
\mathcal G_\epsilon\preceq{}&
\epsilon(1+\phi)\widehat Z^\dagger N^{-1}\widehat Z
+(1+\theta)H_\perp\\
&+\left[\epsilon(1+\phi^{-1})\rho_F
+(1+\theta^{-1})\kappa^2\right]\Delta.
\end{aligned}}
\tag{10}
$$

This combines the measured goal component with the unmeasured complement, and can be intersected with the saved universal cap. If the goal frame spans $CA$, then $H_\perp=0$ and its limiting complement budget is still $\kappa^2\Delta$. Short goal adjoints can resolve a positive canonical component without necessarily resolving a small canonical upper endpoint.

## Stationary quadratic adjoint

There is also a direct stationary certificate for the full goal matrix. Set $\mathcal B=\epsilon C^2$, and define the form residual

$$
R_0=h-EA=-\delta e_1/\epsilon-e_2.
$$

Choose a two-column adjoint trial $Z$ for $E^{-1}\mathcal BA$, and let $R_1=\mathcal BA-EZ$. A standard primal–dual pair at frequency $\epsilon$ for the selected local source $\mathcal BA$ supplies a matrix gap $\Delta_1$ with

$$
R_1^\dagger E^{-1}R_1\preceq\Delta_1.
$$

The computable stationary matrix is

$$
\Phi=\epsilon(CA)^\dagger CA+R_0^\dagger Z+Z^\dagger R_0,
$$

where only first commutators are needed because

$$
R_0^\dagger Z=\epsilon^{-1}e_1^\dagger\delta Z-e_2^\dagger Z.
$$

Writing $e=a_*-A=E^{-1}R_0$, expansion gives the exact identity

$$
\boxed{
\mathcal G_\epsilon-\Phi
=\epsilon(Ce)^\dagger Ce
+R_0^\dagger E^{-1}R_1+R_1^\dagger E^{-1}R_0.
}
\tag{11}
$$

For every $\theta>0$ this yields

$$
\boxed{
\Phi-\theta\Delta-\theta^{-1}\Delta_1
\preceq\mathcal G_\epsilon
\preceq\Phi+(\kappa^2+\theta)\Delta+\theta^{-1}\Delta_1.
}
\tag{12}
$$

Directionally the cross uncertainty is $2\sqrt{(c^\dagger\Delta c)(c^\dagger\Delta_1c)}$. An accurate adjoint can therefore remove the linear goal error and certify a useful lower endpoint. Even an exact adjoint leaves the positive quadratic term $\epsilon(Ce)^\dagger Ce$. Its bound by $\kappa^2\Delta$ cannot be removed by stationarity alone; improving it requires information about that selected propagated residual or a reduction of the original error. This is the same unresolved complement visible in (10).

## Exact penalty family

A second approach differentiates a certified optimum. For $t>-1/\kappa^2$, define

$$
M_t=I+tC^2,\qquad E_t=\epsilon M_t-\delta^2/\epsilon,
$$

$$
P_t(A)=\epsilon A^\dagger M_tA+
\epsilon^{-1}(V-\delta A)^\dagger(V-\delta A).
$$

Its exact minimum matrix is

$$
F(t)=\epsilon^{-1}V^\dagger V-h^\dagger E_t^{-1}h.
$$

It is Loewner-concave, and $F'(0)=\mathcal G_\epsilon$. The dual and exact gap are

$$
D_t(B)=V^\dagger B+B^\dagger V-\epsilon B^\dagger B
-\epsilon^{-1}(\delta B)^\dagger M_t^{-1}\delta B,
$$

$$
\boxed{
P_t-D_t=\epsilon^{-1}d_1^\dagger d_1+
\epsilon^{-1}d_2^\dagger M_t^{-1}d_2,
\quad d_1=V-\delta A-\epsilon B,
\quad d_2=\delta B+\epsilon M_tA.
}
\tag{13}
$$

The inverse is a local endpoint polynomial because $\operatorname{spec}(C^2)=\{0,g^2,4g^2\}$:

$$
\boxed{
M_t^{-1}=I-
\frac{t(1+5tg^2)}{(1+tg^2)(1+4tg^2)}C^2
+\frac{t^2}{(1+tg^2)(1+4tg^2)}C^4.
}
\tag{14}
$$

Thus rational $t$ and local rational trials give exact rational matrix certificates using first commutators and endpoint actions only.

For certified $L_t\preceq F(t)\preceq U_t$, concavity gives

$$
\frac{L_h-U_0}{h}\preceq\mathcal G_\epsilon
\preceq\frac{U_0-L_{-r}}r,
\qquad h>0,\quad0<r<1/\kappa^2.
\tag{15}
$$

Negative penalties are optional. Let $K=\epsilon E^{-1/2}C^2E^{-1/2}\preceq\kappa^2I$ and $Y=E^{-1/2}h$. The exact positive secant is

$$
S_h=\frac{F(h)-F(0)}h=Y^\dagger K(I+hK)^{-1}Y,
$$

so $S_h\preceq\mathcal G_\epsilon\preceq(1+h\kappa^2)S_h$. Therefore a positive penalty alone yields

$$
\boxed{
L_G:=\frac{L_h-U_0}{h}\preceq\mathcal G_\epsilon
\preceq U_G:=(1+h\kappa^2)\frac{U_h-L_0}{h}.
}
\tag{16}
$$

### Penalty stopping criterion

Write $\Gamma_t=U_t-L_t$. The exact matrix width satisfies

$$
0\preceq U_G-L_G
\preceq h\kappa^2\mathcal G_\epsilon
+\frac{1+h\kappa^2}{h}(\Gamma_0+\Gamma_h).
$$

If a previous certificate gives $\mathcal G_\epsilon\preceq q_{\rm cap}I$, a sufficient scalar tolerance budget is

$$
h\kappa^2q_{\rm cap}
+\frac{1+h\kappa^2}{h}
(\|\Gamma_0\|+\|\Gamma_h\|).
\tag{17}
$$

Decreasing $h$ before reducing the endpoint gaps increases the divided-gap term. A provisional balance is $h\approx\sqrt{(\|\Gamma_0\|+\|\Gamma_h\|)/(\kappa^2q_{\rm cap})}$; the actual rational endpoint width remains the stopping test.

At the saved point, $\kappa^2\|\Gamma_0\|$ is about $0.903754$. Keeping that baseline gap unchanged means the generic budget (17) cannot guarantee a narrow canonical interval, even if the new penalty gap becomes small. The negative step is restricted by $r<1/\kappa^2$ and has the analogous gap-division issue. This is a limitation of these independent-error budgets, not a lower bound on the true canonical cost or a proof that every correlated certificate must be broad.

## Proposed finite task

The most focused computation is a short goal vector and one new resolvent trial, with endpoint-only preselection. Use the Cayley-shifted stopping test (8c) when the additional cross-residual contraction is available. The target is a rigorous positive canonical component, not a relabeling of the selected trial cost. Equations (5) and (8d) reuse the saved source Gram and avoid old commutator actions.

A full quadratic adjoint or penalty solve is appropriate only after its residual budget predicts an improved upper endpoint. Their exact formulas are available above, but neither automatically eliminates the $\kappa^2\Delta$ uncertainty. All certificates retain full exterior residual rows and normalized source factors. No asymptotic statement about $\chi_V(\epsilon)$ follows from a single successful finite-regularizer certificate.
