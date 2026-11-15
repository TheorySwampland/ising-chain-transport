# Time scale controlled by a critical current corrector

A bounded zero-momentum current Abel response controls energy evolution beyond the Euler scale, but by itself yields freezing only up to times $o(|k|^{-3/2})$. This follows directly from approximate current inverses and the actual bounded momentum perturbation. A [bounded analytic comparison family](critical-transfer-counterexample.md) attains a nontrivial response at the $|k|^{-3/2}$ scale despite a Gaussian zero-momentum current correlation. The exponent therefore cannot be improved under these assumptions alone. The comparison is not an Ising counterexample.

## Exact finite-parameter estimate

Use the normalized fixed-density vector $p=q/\sqrt\chi$, source $u=|ZY\rangle$, full generator $L_k$, and $\delta_0=iL_0$. Put

$$
d=4\sin^2(k/2),\qquad c=\frac{4g^2}{\chi},\qquad
\Delta_k=\|L_k-L_0\|=2\sqrt d.
$$

The exact source relation gives $L_kp=\gamma_ku$ with $|\gamma_k|^2=cd$. For any $a\in D(L_0)\cap Q\mathcal H$, let $r=u-\delta_0a$. Integrating the full evolution $U_k(T)=e^{iTL_k}$ and replacing $\delta_0$ by $iL_k-i(L_k-L_0)$ gives

$$
\int_0^T U_k(s)u\,ds
=(U_k(T)-I)a
-i\int_0^T U_k(s)(L_k-L_0)a\,ds
+\int_0^T U_k(s)r\,ds.
\tag{1}
$$

Consequently,

$$
\boxed{
\|U_k(T)p-p\|
\le\sqrt{cd}\left[(2+\Delta_kT)\|a\|+T\|r\|\right].
}
\tag{2}
$$

No decay or commutation assumption on the perturbed bath enters this identity. In particular, the momentum insertion term $\Delta_kT\|a\|$ cannot be omitted.

At zero momentum the primal variational principle gives

$$
m_0(\eta):=M_q(0,\eta)/c
=\inf_a\left(\eta\|a\|^2+\eta^{-1}\|u-\delta_0a\|^2\right).
$$

Use its exact optimizer, or a graph-norm approximating sequence, in (2). Weighted Cauchy–Schwarz yields for every $\eta>0$

$$
\boxed{
\|U_k(T)p-p\|^2
\le d M_q(0,\eta)
\left[\frac{(2+\Delta_kT)^2}{\eta}+T^2\eta\right].
}
\tag{3}
$$

The formula does not require that $m_0$ have a limit. Taking

$$
\eta_*=(2+\Delta_kT)/T=2/T+2\sqrt d
$$

gives the explicit bound

$$
\boxed{
\|U_k(T)p-p\|^2
\le4M_q(0,\eta_*)
\left[dT+d^{3/2}T^2\right].
}
\tag{4}
$$

The energy correlation obeys $1-\operatorname{Re}S_q(k,T)/\chi=\|U_k(T)p-p\|^2/2$. The prescribed symmetric density differs by a uniform $O(d)$ term, so the same limiting freezing statements hold for it.

## Conditional scale

Suppose the actual zero-momentum response is bounded, $M_q(0,\eta)\le D_+$ for all sufficiently small $\eta>0$. This condition is not proved by the retained finite data. For every diverging time scale with

$$
T(k)=o(|k|^{-3/2}),
$$

one has $\eta_*\to0$, $dT\to0$, and $d^{3/2}T^2\to0$. Thus

$$
\boxed{
S(k,T(k))/\chi\longrightarrow1.
}
\tag{5}
$$

The assumption is weaker than absolute time integrability of the current correlation. By the [exact gauge comparison](pair-energy-bound.md), boundedness of this zero-momentum memory is equivalent to boundedness of the symmetric-current Abel response. By the [corrector criterion](corrector-variational.md), it is also equivalent to a critical global norm-residual rate $E(A)=O(A^{-1})$, after the fixed local current-gauge correction.

Equation (5) establishes no behavior at the diffusive time $T\asymp k^{-2}$. At that scale the second term in (4) is of order $k^{-1}$ even under the bounded-response assumption. The missing estimate concerns the action of the momentum perturbation on large current correctors, rather than their unperturbed residual alone.

## General approximation rate

The same calculation shows exactly how another norm-residual exponent would change this conclusion. Suppose for the source $u$ there are correctors of arbitrarily large norm budget $A$ with

$$
\|a\|\le A,\qquad \|u-\delta_0a\|\le C A^{-\gamma},
\qquad \gamma>0.
$$

Minimize $(2+\Delta_kT)A+CT A^{-\gamma}$ in (2). Whenever the minimizing budget is in the assumed large-$A$ range, the result is

$$
\|U_k(T)p-p\|
\le\sqrt{cd}\,(\gamma+1)\gamma^{-\gamma/(\gamma+1)}
(CT)^{1/(\gamma+1)}(2+\Delta_kT)^{\gamma/(\gamma+1)}.
\tag{6}
$$

For times longer than the Euler scale, its leading order is $|k|^{(2\gamma+1)/(\gamma+1)}T$. It therefore guarantees freezing for

$$
T=o\!\left(|k|^{-\alpha_\gamma}\right),
\qquad
\alpha_\gamma=\frac{2\gamma+1}{\gamma+1}
=2-\frac1{\gamma+1}.
\tag{7}
$$

The critical case $\gamma=1$ gives $\alpha_\gamma=3/2$. A finite positive zero-momentum Abel limit has precisely this optimal global corrector exponent, with a specified asymptotic coefficient; an observed finite-support fitting curve is not that global function. Improving the support representation alone does not remove the momentum-insertion term in (2).

## Relation to the Euler result

The [unconditional Euler theorem](euler-limit.md) identifies the energy velocity law and shows that its variance is the invariant-current weight divided by susceptibility. If the current atom is zero, $\eta M_q(0,\eta)\to0$. Taking $T=s/|k|$ in (4) then also gives Euler freezing directly, with a modulus expressed through the zero-momentum response. Boundedness of $M_q(0,\eta)$ strengthens that modulus enough to reach every exponent below $3/2$.

The sharp comparison family has zero atom, Gaussian current decay, and a bounded analytic momentum perturbation, yet develops a source-visible bath atom of weight $O(k)$ along a sequence. Its energy motion is nontrivial on the $k^{-3/2}$ scale. Thus these source-only assumptions cannot prove the Ising diffusion limit; actual control of the momentum-induced low-frequency sector remains necessary.

The [sharp Abel perturbation bound](abel-perturbation-bound.md) additionally proves conditional tightness at the borderline $|k|^{-3/2}$ time scale, with a finite second-moment bound for each limiting measure. A [second corrector theorem](vertex-corrector-transfer.md) reaches $o(|k|^{-7/4})$ if the fixed vertex descendants $Va_\eta$ satisfy a weighted critical source estimate. This is new dynamical input, not a consequence of the first-source bound used here; the Gaussian comparison family explicitly violates it.
