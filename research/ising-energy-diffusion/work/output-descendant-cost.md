# Selected output-corrector descendant cost

Date: 2026-11-15. Scope: a new endpoint-only postprocess of the original four-column archive at $\epsilon=1/10$ from [the output atom calculation](output-atom-certificate.md). The original primal columns are used; the two-column atom refinement is not applied. No solve, commutator action, or previous certificate is rerun.

## Selected quantity

Let $V=(q_1,q_2)/\sqrt2$, where $q_1=XIY+YIX$ and $q_2=XZY+YZX$. Let $A=(a_1,a_2)$ be the saved raw-source primal columns and $\widehat A=A/\sqrt2$ their normalized map. Applying only the exact balanced endpoint operator $C=(T_L-T_R)/2$ gives

$$
H_C=\epsilon\widehat A^\dagger C^2\widehat A
=\frac\epsilon2(CA)^\dagger(CA).
$$

The exact rational matrix, displayed approximately, is

$$
H_C\simeq
\begin{pmatrix}
0.03182034509020204&-0.02664953440139246\\
-0.02664953440139246&0.04352072146220624
\end{pmatrix}.
$$

Its largest eigenvalue satisfies

$$
\boxed{0.06495463827568393
\le\|H_C\|\le0.06495463827568396.}
$$

The selected largest-cost source direction is approximately $-0.6267306244\,V_1+0.7792359876\,V_2$. This describes the saved trial, not the canonical corrector. Its small positive value at this one regularizer provides no evidence of an asymptotic decay rate.

## Canonical comparison from the saved gap

The canonical output corrector is

$$
a_\epsilon^V=-\delta_0(\epsilon^2-\delta_0^2)^{-1}V,
\qquad
\chi_V(\epsilon)=\epsilon\|Ca_\epsilon^V\|_{\rm op}^2.
$$

Here $\chi_V$ denotes a descendant cost, not the energy susceptibility. The quantity is relevant to the [one-sided selected stability condition](bounded-source-stability.md); the required limiting hypotheses are not supplied by this postprocess. Both the canonical map and the selected original columns have even $Y$ parity and even reflection, so $C_b$ annihilates them and $C_{\rm rem}a=Ca$ on these maps.

Let $\Delta=P-D$ be the exact normalized matrix gap already saved with the original primal–dual pair. Matrix square completion gives

$$
\epsilon(a_\epsilon^V-\widehat A)^\dagger(a_\epsilon^V-\widehat A)
\preceq\Delta.
$$

Since $\|C\|=2g$,

$$
\epsilon\|C(a_\epsilon^V-\widehat A)\|_{\rm op}^2
\le4g^2\|\Delta\|.
$$

Consequently

$$
\left(\sqrt{\|H_C\|}-2g\sqrt{\|\Delta\|}\right)_+^2
\le\chi_V(\epsilon)
\le\left(\sqrt{\|H_C\|}+2g\sqrt{\|\Delta\|}\right)^2.
$$

The retained gap has $\|\Delta\|\le0.11527475228093083$, giving descendant error squared at most $0.903754057882498$. The gap-based canonical interval is therefore

$$
0\le\chi_V(0.1)\le1.453282809870168.
$$

This is much wider than the selected trial's value. The archive additionally caps the upper endpoint by the universal inequality

$$
\chi_V(\epsilon)
\le4g^2\left\|V^\dagger\frac{\epsilon}{\epsilon^2+L_0^2}V\right\|
\le4g^2\lambda_{\max}(P),
$$

using the previously saved Abel upper matrix $P$. This gives the tighter final enclosure

$$
\boxed{0\le\chi_V(0.1)\le1.125393946336736.}
$$

Neither bound yields a positive canonical lower endpoint here. The exact rational values of both upper bounds and their minimum are retained in [the scalar archive](output-descendant-cost.json).

For any coefficient direction $c$, the same reasoning uses the scalar quadratic forms $c^\dagger H_Cc$ and $c^\dagger\Delta c$ in place of the two operator norms. For every $\theta>0$, it also gives the matrix bounds

$$
\frac{H_C}{1+\theta}-\frac{4g^2}{\theta}\Delta
\preceq\epsilon(a_\epsilon^V)^\dagger C^2a_\epsilon^V
\preceq(1+\theta)H_C+(1+\theta^{-1})4g^2\Delta.
$$

No eigenvaluewise clipping of these matrices is used.

## Exact endpoint spectrum

On words of span at least two, write $S_L,S_R$ for the two commuting endpoint flips that exchange $Y,Z$ and annihilate $X$. Their spectra are $\{0,\pm1\}$, and

$$
C=-gS_L+gS_R.
$$

On one-site words the two contributions cancel, so $C=0$. The endpoint choices realize all differences of these eigenvalues, hence the full bounded operator has exactly

$$
\operatorname{spec}(C)=\{0,\pm g,\pm2g\}.
$$

With $X=C^2/g^2$, the exact spectral projectors are

$$
\Pi_{|C|=g}=\frac{4X-X^2}{3},\qquad
\Pi_{|C|=2g}=\frac{X^2-X}{12},\qquad
\boxed{\Pi_{(\ker C)^\perp}=\frac{5X-X^2}{4}.}
$$

In particular,

$$
C^2=g^2\Pi_{|C|=g}+4g^2\Pi_{|C|=2g},
$$

so for any two-column corrector map $a$,

$$
g^2\epsilon\|\Pi_{(\ker C)^\perp}a\|_{\mathrm{op}}^2
\le\epsilon\|Ca\|_{\mathrm{op}}^2
\le4g^2\epsilon\|\Pi_{(\ker C)^\perp}a\|_{\mathrm{op}}^2.
$$

Thus the proposed little-$o$ descendant condition is equivalent to vanishing regularized corrector mass outside $\ker C$. This kernel is unrelated to the Hamiltonian invariant projector $P_0$ used in the output-atom bound.

The selected original columns give

$$
\epsilon\widehat A^\dagger\Pi_{(\ker C)^\perp}\widehat A
\simeq\begin{pmatrix}
0.007376361428833&-0.006942279617377\\
-0.006942279617377&0.012810668718907
\end{pmatrix},
$$

whose norm is at most $0.0175485918820985$. The complementary selected mass in $\ker C$ has norm at most $0.0164261347222041$. These are **scaled** masses including $\epsilon$; the two operator norms are not added as though they came from a common maximizing direction. The archive retains both matrices and the separate $|C|=g,2g$ contributions. They were obtained from $CA$ and $C^2A$ only and satisfy the spectral-mass identities exactly.

## Why the asymptotic condition remains open

For a fixed coefficient direction $c$, put $\mu_c(\epsilon)=\langle Vc,\epsilon(\epsilon^2+L_0^2)^{-1}Vc\rangle$. Spectral calculus gives

$$
\epsilon\|a_\epsilon^Vc\|^2
=\frac{\mu_c(\epsilon)+\epsilon\mu_c'(\epsilon)}2.
$$

If $\mu_c(\epsilon)\to\mu_*>0$ and $\epsilon\mu_c'(\epsilon)\to0$, the total regularized corrector mass tends to $\mu_*/2$, rather than zero. The desired descendant condition would then require this mass to concentrate in $\ker C$. Moving to longer support alone does not express that requirement, because the endpoint spectrum and its kernel occur at every support.

No such concentration, bounded response family, or vanishing $\chi_V$ is established by the selected value at $\epsilon=0.1$. The gap-based canonical comparison is explicitly too loose to identify the canonical value closely even at this point.

Subsequent [endpoint observability](endpoint-kernel-low-frequency.md) proves that a positive finite Abel limit already implies the derivative limit used above, and excludes the proposed concentration in $\ker C$ for the actual couplings. Its ordinary-norm little-$o$ condition is equivalent to vanishing punctured Abel response. The [second-corrector criterion](output-return-stability.md) instead tests low-frequency return. A later [selected adjoint certificate](output-descendant-selected.md) also gives a positive canonical lower bound at this same finite regularizer after a Cayley-center refinement; it leaves the upper bound here and the asymptotic question unchanged.

## Artifact and reproduction

The small [postprocess script](output_descendant_cost.py) reads the original [exact output archive](output-atom-span-ten.trial.json.gz), uses its saved gap and primitive Gram, and writes [output-descendant-cost.json](output-descendant-cost.json). The source archive is fingerprinted. The endpoint calculation took $1.317$ seconds, with zero commutator evaluations, zero numerical solves, and no old certificate rerun. The Abel cap is scalar matrix arithmetic on the same saved certificate.

```sh
uv run research/ising-energy-diffusion/work/output_descendant_cost.py
```
