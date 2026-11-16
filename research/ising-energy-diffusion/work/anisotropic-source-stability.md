# Anisotropic stability of the physical short channel

Date: 2026-11-15. A matrix pairing criterion strictly sharpens the operator-norm source product in [dressed-source-stability.md](dressed-source-stability.md). It permits complementary singular source directions whose worst responses individually diverge. It still excludes every source atom for the actual full-rank contact. Orthogonality of two rank-deficient atom spaces is insufficient, as an explicit finite-dimensional example shows.

## Matrix criterion

Retain the physical family, moving projection, cosine term, and contact

$$
C_b=g(UV^\dagger+VU^\dagger)
$$

from [physical-two-source-resolvent.md](physical-two-source-resolvent.md). Write $\epsilon=|s|$, $\eta=\epsilon^2z$, with $z\in[z_0,z_1]\subset(0,\infty)$, and define the positive two-dimensional source matrices

$$
\mathsf U_\epsilon=U^\dagger\frac{\epsilon}{\epsilon^2+L_0^2}U,
\qquad
\mathsf V_\epsilon=V^\dagger\frac{\epsilon}{\epsilon^2+L_0^2}V.
$$

Assume the selected dressed current response satisfies $\sup_z m_*(k,\epsilon^2z)\le M$ for small $\epsilon$. Then the sufficient source condition can be weakened to

$$
\boxed{
\chi(\epsilon):=
\|\mathsf V_\epsilon^{1/2}\mathsf U_\epsilon^{1/2}\|^2
\longrightarrow0.
}
\tag{1}
$$

It implies, uniformly on the stated $z$ interval,

$$
E_0\to0,\qquad B_{\rm eff}\to0,
\qquad |\mathcal M-\mathcal M_*|\to0.
\tag{2}
$$

The matrix product in (1) acts in the contact's two-dimensional label space. Its angles compare which linear combinations of $(p_1,p_2)$ and $(q_1,q_2)$ the contact pairs. They are not Hilbert-space angles between the source ranges: those ranges are already orthogonal. In particular, the zero-momentum cross spectral measure $U^\dagger\mathbf1_I(L_0)V$ vanishes by reflection and does not measure the pairing in (1).

## Moving bath and matrix estimate

The exact lifted baseline bath remains

$$
\overline K_*(k)=L_0+s(C-C_b)+t\mathsf F_\Sigma
+\frac{s}{e_k}\bigl(|E_k\rangle\langle j|+|j\rangle\langle E_k|\bigr),
\qquad t=\cos(k/2)-1.
\tag{3}
$$

Its extension by zero on $E_k$ leaves all $U,V,j$ response forms unchanged. The bound $\|\overline K_*-L_0\|\le D\epsilon$, with $D=g(3+\sqrt2)$, therefore retains the moving density exactly.

The canonical source trial argument in the earlier note works as a matrix inequality, before taking any operator norm. With its constants

$$
C_R=z_1^2+2(1+D^2),\qquad c_D=1+D+z_1,
\qquad C_a=(\sqrt{z_1}\|j\|+c_D\sqrt M)^2,
$$

it gives

$$
\boxed{
P\preceq\frac{C_R}{z\epsilon}\mathsf U_\epsilon,
\quad Q\preceq\frac{C_R}{z\epsilon}\mathsf V_\epsilon,
\quad aa^{\mathsf T}\preceq\frac{C_a}{z\epsilon}\mathsf U_\epsilon,
\quad \beta\beta^{\mathsf T}\preceq\frac{MC_R}{z\epsilon}\mathsf V_\epsilon.
}
\tag{4}
$$

For example, apply the scalar canonical-trial inequality to every source column combination $Ux$. Its exact cost is $x^\dagger\mathsf U_\epsilon x$; polarization is unnecessary. The current estimate follows by applying the same columnwise Cauchy–Schwarz bound to $x^\dagger a$.

There is also a matrix factorization of the cross block. The exact identity $iT=D_U^\dagger R_*V$ has

$$
D_U^\dagger D_U\preceq c_D^2\epsilon\mathsf U_\epsilon,
\qquad
(R_*V)^\dagger R_*V=Q/\eta
\preceq\frac{C_R}{z^2\epsilon^3}\mathsf V_\epsilon.
$$

Consequently, for $\lambda=sg$,

$$
\boxed{
\lambda T=\mathsf U_\epsilon^{1/2}W\mathsf V_\epsilon^{1/2},
\qquad \|W\|\le c_T:=\frac{g c_D\sqrt{C_R}}{z_0}.
}
\tag{5}
$$

This follows by factoring each of the two maps through its positive source Gram. Both source matrices are positive definite for every $\epsilon>0$, so the finite-dimensional factorization has no kernel ambiguity.

## Weighted inverse

Put

$$
Z=\mathsf V_\epsilon^{1/2}\mathsf U_\epsilon^{1/2},
\qquad A=I+\lambda T.
$$

The exact push-through identity is

$$
\boxed{
\mathsf V_\epsilon^{1/2}A^{-1}\mathsf U_\epsilon^{1/2}
=Z(I+WZ)^{-1}.
}
\tag{6}
$$

If $c_T\sqrt\chi<1$, the inverse on the right exists, hence so does $A^{-1}$, and

$$
\left\|\mathsf V_\epsilon^{1/2}A^{-1}\mathsf U_\epsilon^{1/2}\right\|
\le\frac{\sqrt\chi}{1-c_T\sqrt\chi}.
\tag{7}
$$

No smallness of $\|\lambda T\|$ or boundedness of $\|A^{-1}\|$ is required. Either can diverge when the two source metrics are strongly anisotropic.

The exact selected Schur upper bounds are

$$
E_0\le\lambda^2a^{\mathsf T}A^{-\mathsf T}QA^{-1}a,
\qquad
B_{\rm eff}\le\lambda^2\beta^{\mathsf T}A^{-1}PA^{-\mathsf T}\beta.
$$

Use (4) and (7) in these two forms, retaining the source metrics. This gives

$$
\boxed{
E_0\le\frac{g^2C_RC_a}{z_0^2}
\frac{\chi}{(1-c_T\sqrt\chi)^2},
\qquad
B_{\rm eff}\le\frac{g^2MC_R^2}{z_0^2}
\frac{\chi}{(1-c_T\sqrt\chi)^2}.
}
\tag{8}
$$

Since $B\le m_*\le M$, the physical estimate
$|\Delta\mathcal M|\le E_0+B_{\rm eff}+2\sqrt{ME_0}$ proves (2). Quantitatively the costs are $O(\chi)$ and the memory difference is $O(\chi+\sqrt\chi)$.

## Directional rate and angle

In dimension two,

$$
\chi\le\operatorname{tr}(\mathsf U_\epsilon\mathsf V_\epsilon)\le2\chi.
$$

Writing the spectral decompositions of the two source matrices in their common contact-label space gives

$$
\boxed{
\operatorname{tr}(\mathsf U_\epsilon\mathsf V_\epsilon)
=\sum_{i,j}u_i(\epsilon)v_j(\epsilon)
|\langle e_i(\epsilon),f_j(\epsilon)\rangle|^2.
}
\tag{9}
$$

All four summands are nonnegative. Thus (1) holds precisely when each directional product in (9) vanishes. A pair with a growing response product must have a sufficiently vanishing contact angle. A singular direction can instead pair with a regular direction whose decay offsets its growth; no cancellation of positive terms is assumed.

For example, source spectral measures can have the diagonal Abel asymptotics

$$
\mathsf U_\epsilon\asymp
\begin{pmatrix}\epsilon^{-1/2}&0\\0&\epsilon\end{pmatrix},
\qquad
\mathsf V_\epsilon\asymp
\begin{pmatrix}\epsilon&0\\0&\epsilon^{-1/2}\end{pmatrix}.
\tag{10}
$$

A compactly supported density proportional to $|\omega|^{-1/2}$ near zero and a gapped spectral component realize these respective rates. The paired criterion has $\chi=O(\epsilon^{1/2})\to0$, while the product of operator norms grows as $\epsilon^{-1}$. This is a strict improvement over the earlier criterion.

If the two singular directions in (10) have a small overlap $\theta(\epsilon)$, their contribution to (9) is of order $\epsilon^{-1}\theta(\epsilon)^2$. It must satisfy $\theta=o(\epsilon^{1/2})$. Mere convergence of the directions to orthogonality supplies no adequate rate.

The contact must be retained when changing coefficient bases. Under independent orthogonal basis changes the contact becomes a matrix $J$, and the invariant pairing is

$$
\operatorname{tr}(\mathsf U_\epsilon J\mathsf V_\epsilon J^\dagger),
\qquad
\chi_J=\|\mathsf V_\epsilon^{1/2}J^\dagger\mathsf U_\epsilon^{1/2}\|^2.
\tag{11}
$$

For the original physical labels $J=I$. Diagonalizing each source independently and then forgetting $J$ would discard precisely the angle information needed here.

## Matrix spectral window

Define full window matrices, including any zero-frequency atom,

$$
F_U(r)=U^\dagger\mathbf1_{[-r,r]}(L_0)U,
\qquad F_V(r)=V^\dagger\mathbf1_{[-r,r]}(L_0)V.
$$

The exact layer-cake formula is

$$
\mathsf U_\epsilon=\int_0^\infty w_\epsilon(r)F_U(r)\,dr,
\qquad
w_\epsilon(r)=\frac{2\epsilon r}{(\epsilon^2+r^2)^2},
$$

and similarly for $V$. Hence a direct window version of the criterion is

$$
\boxed{
\int_0^\infty\!\int_0^\infty
w_\epsilon(r)w_\epsilon(t)
\operatorname{tr}[F_U(r)F_V(t)]\,dr\,dt\longrightarrow0.
}
\tag{12}
$$

This is equivalent to (1). It retains contact-angle information between windows of different widths; a same-width overlap alone is not substituted for the double integral. Positive matrix upper envelopes can be inserted directly because the trace of a product of positive matrices is monotone in either factor.

For a useful fixed-direction consequence, suppose both source atom matrices vanish and, for small $r$, there are positive matrix bounds

$$
F_U(r)\preceq\sum_i c_i r^{\alpha_i}\Pi_i,
\qquad
F_V(r)\preceq\sum_j d_j r^{\beta_j}\Lambda_j,
$$

where the fixed orthogonal projections resolve the respective two-dimensional label spaces. The Abel contribution for an exponent $\alpha$ is bounded by

$$
f_\alpha(\epsilon)=
\begin{cases}
O(\epsilon^{\alpha-1}),&0<\alpha<2,\\
O(\epsilon\log(1/\epsilon)),&\alpha=2,\\
O(\epsilon),&\alpha>2.
\end{cases}
$$

It is sufficient that

$$
f_{\alpha_i}(\epsilon)f_{\beta_j}(\epsilon)
\operatorname{tr}(\Pi_i\Lambda_j)\longrightarrow0
\quad\text{for every }i,j.
\tag{13}
$$

In particular, only pairs with nonzero contact overlap require
$\min(\alpha_i,2)+\min(\beta_j,2)>2$; equality requires additional little-$o$ information. Spectral mass outside a fixed small window contributes $O(\epsilon)I$. Its cross products vanish under the atom exclusions, since $\epsilon\mathsf U_\epsilon$ and $\epsilon\mathsf V_\epsilon$ then tend to zero.

## Atom limitation

The improved matrix criterion still excludes any invariant component of either physical source pair. Let

$$
A_U=U^\dagger P_0(L_0)U,\qquad A_V=V^\dagger P_0(L_0)V.
$$

Because the source maps are finite local isometries, their second moments are bounded. Cauchy–Schwarz, or compression of the positive inverse, gives

$$
\mathsf U_\epsilon\succeq
\frac{\epsilon}{\epsilon^2+\|L_0U\|^2}I,
\qquad
\mathsf V_\epsilon\succeq
\frac{\epsilon}{\epsilon^2+\|L_0V\|^2}I.
\tag{14}
$$

For $0<\epsilon\le1$, these are uniform floors $c_U\epsilon I,c_V\epsilon I$ with positive constants. Since $\mathsf U_\epsilon\succeq A_U/\epsilon$,

$$
\operatorname{tr}(\mathsf U_\epsilon\mathsf V_\epsilon)
\ge c_V\operatorname{tr}A_U,
$$

and symmetrically for $A_V$. Thus orthogonality $A_UA_V=0$ only removes the atom–atom term. Each atom still pairs with the other source's unavoidable regular $O(\epsilon)$ response, producing a nonvanishing constant in this source criterion.

For a possibly rank-deficient contact $J$, (11) and the same floors show that vanishing requires

$$
J^\dagger\operatorname{ran}A_U=\{0\},
\qquad J\operatorname{ran}A_V=\{0\}.
\tag{15}
$$

An atom must be annihilated by the entire contact, rather than merely be orthogonal to the other atom. For the actual contact $J=I$, (15) reduces to $A_U=A_V=0$. These are necessary conditions for the matrix source criterion, not necessary conditions for the selected current update itself.

## Orthogonal-atom example

The inadequacy of atom–atom orthogonality already appears in finite chiral Schur algebra. This example is not the Ising generator. Take orthonormal vectors $u_1,u_2,v_1,v_2,w_1,w_2$, set $U=(u_1,u_2)$, $V=(v_1,v_2)$, and use current $j=w_1$. Let $L_0$ have the matrix

$$
\begin{pmatrix}0&i\\-i&0\end{pmatrix}
$$

on $(u_1,w_1)$ and on $(w_2,v_2)$, and let it vanish on $u_2,v_1$. The even chiral vectors are $u_1,u_2,w_2$ and the odd ones are $v_1,v_2,w_1$. Reflection is odd on $u_1,u_2,w_1$ and even on $v_1,v_2,w_2$, so the same reflection and conjugation relations hold as in the physical finite-source formula. Remove the contact completely in the baseline bath, so $K_*=L_0$, and restore the actual pairing form $\lambda(UV^\dagger+VU^\dagger)$.

The two source matrices are

$$
\mathsf U_\epsilon=
\operatorname{diag}\left(\frac\epsilon{\epsilon^2+1},\frac1\epsilon\right),
\qquad
\mathsf V_\epsilon=
\operatorname{diag}\left(\frac1\epsilon,\frac\epsilon{\epsilon^2+1}\right).
$$

Their atom matrices are orthogonal rank-one projections. Nevertheless, $\operatorname{tr}(\mathsf U_\epsilon\mathsf V_\epsilon)=2/(1+\epsilon^2)\to2$. At the physical path $\eta=\epsilon^2z$, $\lambda=sg$, the baseline current response is bounded and equals $m_*=\eta/(1+\eta^2)$. Here $T=\beta=0$, and the exact positive correction is

$$
\boxed{
\Delta m=E_0=
\frac{\lambda^2}{\eta(1+\eta^2)(1+\eta^2+\lambda^2)}
\longrightarrow\frac{g^2}{z}>0.
}
\tag{16}
$$

Thus the failure is not merely a looseness of the proof: orthogonal atom directions do not, by themselves, guarantee stability of a selected bounded current response.

## Remaining condition

Complementary nonatomic singular directions can satisfy the sharper criterion, with their admissible rates and angles specified by (9), (12), and (13). Low-rank atoms require stronger information: contact annihilation for a source-only criterion, or additional current-specific suppression in the dressed Schur forms. A selected current may avoid a bad source direction even when (1) fails; the exact quantities $E_0,B_{\rm eff}$ continue to test that possibility.

For the Ising chain, no required matrix window bound, angular rate, atom exclusion, or uniform dressed current bound is established here. The result sharpens the sufficient condition while preserving the exact physical moving bath. It makes no baseline memory or diffusion claim.
