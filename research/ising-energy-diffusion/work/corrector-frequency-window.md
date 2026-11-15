# Spectral localization of a selected corrector source

The first-corrector equation controls more than the norm of the primitive. Under its critical bound, the contribution of sufficiently high input frequencies to the weighted descendant response is negligible on the transfer curve. The output frequencies can also be restricted. This gives a source-specific double-window reduction; it does not assume a uniform operator bound for the whole remaining bath.

## Assumption and input estimate

Use $\delta=iL_0$ and the physical current $j=g(YZ-ZY)$. Suppose selected graph-domain vectors satisfy

$$
r_\eta=j-\delta a_\eta,
\qquad
\eta\|a_\eta\|^2+\eta^{-1}\|r_\eta\|^2\le C_J
\quad(0<\eta\le\eta_0).
\tag{1}
$$

This remains unproved for the actual chain. It implies $m_j(\nu)\le C_J$ for every $0<\nu\le\eta_0$ by the one-source variational principle. Let $P_\lambda=\mathbf1_{[-\lambda,\lambda]}(L_0)$, with $0<\lambda\le\eta_0$. On the complementary spectral subspace, the corrector equation gives

$$
(I-P_\lambda)a_\eta
=\delta^{-1}(I-P_\lambda)(j-r_\eta).
$$

For the current contribution,

$$
\|\delta^{-1}(I-P_\lambda)j\|^2
=\int_{|x|>\lambda}\frac{d\mu_j(x)}{x^2}
\le\frac2\lambda m_j(\lambda)
\le\frac{2C_J}{\lambda}.
$$

The residual contribution has norm at most $\sqrt{C_J\eta}/\lambda$. Thus

$$
\boxed{
\|(I-P_\lambda)a_\eta\|
\le\sqrt{C_J}\left(\sqrt{\frac2\lambda}
+\frac{\sqrt\eta}{\lambda}\right).}
\tag{2}
$$

The first term uses the actual current equation and its scalar response; it is stronger than using only $\|a_\eta\|\le\sqrt{C_J/\eta}$ when $\lambda\gg\eta$. No invariant component is discarded: it lies in $P_\lambda$.

## Double spectral window

Let $T$ be any fixed bounded source map, with $\|T\|\le\kappa$. It can be the physical vertex $C$, the combined remaining map, or its self-adjoint version $W$ from [the stress normal form](stress-channel-reduction.md). Define

$$
z_\eta=Ta_\eta,
\qquad z_\eta^{\lambda,\Lambda}
=P_\Lambda T P_\lambda a_\eta.
$$

The positive Abel norm, (2), and $m_f(\rho)\le\|f\|^2/\rho$ give the input-removal error. On the high-output window, the Abel kernel is at most $\rho/\Lambda^2$, so the output-removal error uses only (1). Together,

$$
\boxed{\begin{aligned}
\left|\sqrt{\eta m_{z_\eta}(\rho)}
-\sqrt{\eta m_{z_\eta^{\lambda,\Lambda}}(\rho)}\right|
\le\kappa\sqrt{C_J}\Bigg[
&\sqrt{\frac\eta\rho}
\left(\sqrt{\frac2\lambda}+\frac{\sqrt\eta}{\lambda}\right)
+\frac{\sqrt\rho}{\Lambda}\Bigg].
\end{aligned}}
\tag{3}
$$

Indeed the source difference is $T(I-P_\lambda)a_\eta+(I-P_\Lambda)TP_\lambda a_\eta$. The first term need not be Abel-orthogonal to the second, so their positive square-root norms are added. This estimate does not replace a dynamic cross term by Hilbert-space orthogonality.

On the [transfer curve](joint-transfer-curve.md), set $\rho=\eta^{2/3}$ and use the same cutoff on both sides. With $\varepsilon_\eta=\eta^{1/3}/\lambda$, (3) becomes

$$
\boxed{
\left|\sqrt{\eta m_{Ta_\eta}(\eta^{2/3})}
-\sqrt{\eta m_{P_\lambda TP_\lambda a_\eta}(\eta^{2/3})}\right|
\le\kappa\sqrt{C_J}
\left[\sqrt{2\varepsilon_\eta}
+(1+\eta^{1/3})\varepsilon_\eta\right].}
\tag{4}
$$

Consequently the error tends to zero for every shrinking window with

$$
\lambda\longrightarrow0,
\qquad \eta^{1/3}=o(\lambda).
\tag{5}
$$

For example $\lambda=\eta^\alpha$, $0<\alpha<1/3$, is allowed. At the threshold window $\lambda=K\eta^{1/3}$, the upper bound instead stays at most $\kappa\sqrt{C_J}[\sqrt{2/K}+(1+\eta^{1/3})/K]$. It is uniformly bounded for fixed $K$ and can be made small by taking $K$ large. No unproved interchange of these limits is required for the displayed inequalities.

## Interpretation

Under first criticality, the unknown descendant response can be localized to the action of $P_\lambda T P_\lambda$ on the **selected** low-frequency corrector. This is not an estimate of the norm of that compressed operator. A source-specific cancellation may be essential, and the earlier slow-sector constructions do not establish failure for this selected vector.

Pauli weight and Liouvillian frequency are different decompositions. The fact that the remaining map agrees with $C$ at high Pauli weight does not determine its action between these spectral windows. Conversely, a finite static weight fraction does not control the low-frequency part selected in (4). The boundary-forced high-weight equation in [the weight obstruction](remainder-weight-obstruction.md) and the frequency-window restriction here are compatible constraints on the same unresolved source family.

Neither (1) nor a uniform bound on the double-window response has been proved for this Ising chain. The reduction identifies where the first-corrector relation can be used; it does not prove the conditional $7/4$ estimate or the diffusion proposition.
