# Retuning the finite dual to weight five

Date: 2026-11-15. Status: one successful exact continuation of the weight-four dual, an explicit general compatibility criterion, and a limitation of a simple onsite-field dressing. No universal fixed-weight obstruction or convergence of a dual hierarchy is claimed.

## Result

The weight-four obstruction is not exceptional. At the specified $g=7/5$, $h=1809/2000$, there is a finite Hermitian vector $w^{(5)}$, odd in reflection and linear $Y$ parity, such that

$$
\boxed{
\langle j_0,w^{(5)}\rangle=2,
\qquad P_{\le5}\delta w^{(5)}=0,
\qquad j_0=YZ-ZY.}
\tag{1}
$$

It is obtained by **keeping every weight-at-most-three coefficient of the saved weight-four dual unchanged** and retuning only weights four, five, and six. Its span is six. Thus it repairs the known failure of simply appending a new top layer without changing the deeper low-weight part of the witness.

The selected exact solution has

$$
\|w^{(5)}\|^2\simeq94789.3970173<96000.
$$

Consequently every primitive of Pauli weight at most five, including arbitrary separation and infinite-support Hilbert vectors, obeys

$$
\boxed{
\|j_0-\delta a\|^2\ge\frac4{\|w^{(5)}\|^2}
\simeq4.21988125874\times10^{-5}
>\frac1{24000},
\qquad a=P_{\le5}a.}
\tag{2}
$$

For the physical current $j=gj_0$, multiply the bound by $g^2$. The exact selected floor is approximately $8.27096726712\times10^{-5}$, and the simpler rational lower bound is $49/600000$. A weight-at-most-five critical-corrector family is therefore impossible.

The norm is not optimized. Its large increase from the earlier witness is not a lower bound on the cost of every continuation, and it is not evidence for an all-$M$ growth law. The proof of (2) is the finite dual identity (1), not the conditioning or numerical behavior of the solve.

## The coupled weight equation

Write $P_m$ for exact Pauli weight, and decompose

$$
\delta=D+J-J^\dagger,
\qquad
D_m=P_m\delta P_m,
\qquad J_m=P_{m+1}\delta P_m.
$$

The diagonal block $D_m$ contains only the onsite field. A nonzero Ising-bond commutator changes weight by exactly one. Therefore a dual supported at weights at most $M+1$ satisfies $P_{\le M}\delta w=0$ exactly when

$$
\boxed{
D_mw_m+J_{m-1}w_{m-1}-J_m^\dagger w_{m+1}=0,
\qquad 1\le m\le M.}
\tag{3}
$$

Here missing endpoint terms are zero. These are bounded equations on each fixed-weight space, even when occupied-site separations are unbounded.

Suppose $w^{(M)}$ is already a dual, supported at weights at most $M+1$, and let

$$
f_{M+1}=P_{M+1}\delta w^{(M)}.
$$

Try a continuation that freezes every weight below $M$:

$$
w^{(M+1)}=w^{(M)}+z_M+z_{M+1}+z_{M+2},
\qquad z_m=P_mz_m.
$$

All required equations reduce to

$$
\boxed{
\begin{aligned}
J_{M-1}^\dagger z_M&=0,\\
D_Mz_M-J_M^\dagger z_{M+1}&=0,\\
f_{M+1}+J_Mz_M+D_{M+1}z_{M+1}
-J_{M+1}^\dagger z_{M+2}&=0.
\end{aligned}}
\tag{4}
$$

The first equation is a contraction constraint on the retuned layer. It is distinct from requiring that layer to lie in the birth-interface kernel. Simply appending $z_{M+2}$ sets the first two corrections to zero and loses the possible cancellation in the last line.

Let $\Pi_{M+1}$ be the projection onto $\ker J_{M+1}$ within weight $M+1$. The [general interface theorem](weight-interface-general.md) gives closed range and a positive singular gap for $J_{M+1}$. Hence the last equation in (4) is solvable precisely when

$$
\boxed{
\Pi_{M+1}\big(f_{M+1}+J_Mz_M+D_{M+1}z_{M+1}\big)=0.}
\tag{5}
$$

For finite local data the interface pseudoinverse stays in its finite Boolean block, so an admissible pair satisfying (5) has a finite local completion

$$
z_{M+2}=(J_{M+1}^\dagger)^+
\big(f_{M+1}+J_Mz_M+D_{M+1}z_{M+1}\big).
\tag{6}
$$

With $\Omega=\sqrt{g^2+h^2}$, $\|D_m\|=2m\Omega$, and the available interface bound implies

$$
\|z_{M+2}\|
\le\underline\kappa_{M+1}^{-1}
\left(\|f_{M+1}\|+\|J_M\|\|z_M\|
+2(M+1)\Omega\|z_{M+1}\|\right),
$$

$$
\underline\kappa_{M+1}
=2^{\,1-\lfloor(2M+1)/5\rfloor}.
\tag{7}
$$

The positive gap controls the completion once (5) has been solved. It does not establish that the allowed $z_M,z_{M+1}$ span the required component in $\ker J_{M+1}$, or give a norm bound for solving those coupled equations. Equations (4)–(5) isolate the remaining obstruction to an induction.

## One exact continuation

The [boundary-forcing note](weight-four-boundary-forcing.md) exhibits a nonzero component of $f_5$ in $\ker J_5$, so the old witness cannot be continued by changing weight six alone. The present probe instead solves (4) for $M=4$ with $z_4,z_5,z_6$ allowed, restricting only their span to at most six.

There are 680 reflection-odd, odd-$Y$ coordinates of weights four through six in that span: 200 at weight four, 298 at weight five, and 182 at weight six. The source term is the derivative of the 20 fixed coefficients at weights two and three. Retaining every output row of weight at most five, including exterior span-seven rows, gives 1386 equations. Exact rational reduction gives coefficient and augmented rank 593, so this affine system is consistent. Free variables were set to zero; no norm optimization was performed.

The resulting vector and its complete derivative have the following structure:

| Weight | Terms in $w^{(5)}$ | Terms in $\delta w^{(5)}$ |
| ---: | ---: | ---: |
| Two | 6 | 0 |
| Three | 14 | 0 |
| Four | 166 | 0 |
| Five | 530 | 0 |
| Six | 214 | 866 |
| Seven | 0 | 274 |

The witness has 930 anchored terms and span six. Its derivative has 1140 terms and span seven. Every coefficient is rational. [weight-five-retuning.json](weight-five-retuning.json) retains the full witness, full derivative, frozen low coefficients, exact norm and exact residual floors. It also records the rational inequality $\|w^{(5)}\|^2<96000$ used in the simple bound (2).

The all-separation proof is unchanged in principle from the weight-four theorem: for any $a=P_{\le5}a$,

$$
\langle w^{(5)},j_0-\delta a\rangle
=2+\langle\delta w^{(5)},a\rangle=2.
$$

Cauchy–Schwarz proves (2). The fixed-weight generator bound extends this pairing from finite words to every vector in $P_{\le5}\mathcal H$. Thus the finite span of the *dual* does not impose a span cutoff on the *primitives* being excluded.

This construction is a single test of the retuning mechanism (4). No weight-six or increasing-span probe was performed, and it is not extrapolated to every fixed weight.

## Why a simple onsite-field dressing does not suffice

The nearest-neighbor seed suggested by the weight-four certificate is

$$
w_{m seed}=j_0+\frac hg(XY-YX).
$$

It lies in the onsite-field kernel. The actual saved weight-two component additionally contains a nonzero separated pair $YIZ-ZIY$, so the complete low layer should not be identified with this seed alone; the earlier note's label has been corrected.

There is a precise first obstruction to an analytic dressing organized solely by increasing weight. Introduce a parameter $t$ multiplying the Ising bond and write $\delta(t)=D+tV$. If

$$
w(t)=w_{m seed}+t w_3+t^2w_4+\cdots,
\qquad P_mw_m=w_m,
$$

were to cancel all weights through at least three, its weight-three equation at order $t$ would require

$$
D_3w_3+J_2w_{m seed}=0.
\tag{8}
$$

The projection of the second term onto $\ker D_3$ is nonzero. To see this explicitly, rotate the onsite axes to

$$
X'=\frac{hX-gZ}{\Omega},\qquad Y'=Y,
\qquad Z'=\frac{gX+hZ}{\Omega}.
$$

Then $w_{m seed}=(\Omega/g)(X'Y'-Y'X')$. Averaging the bond over the onsite motion gives

$$
\overline{ZZ}
=\frac{h^2}{\Omega^2}Z'Z'
+\frac{g^2}{2\Omega^2}(X'X'+Y'Y').
$$

The $X'X'+Y'Y'$ part commutes with the translation-summed two-site spin current by direct Pauli cancellation. Therefore, if $\mathcal P_D$ is onsite-frequency-zero projection,

$$
\boxed{
\mathcal P_DJ_2w_{m seed}
=\frac{2h^2}{g\Omega}
\big[X'X'Z'+Y'Y'Z'-Z'X'X'-Z'Y'Y'\big],}
$$

$$
\boxed{\|\mathcal P_DJ_2w_{m seed}\|^2
=\frac{16h^4}{g^2\Omega^2}>0.}
\tag{9}
$$

Thus (8) has no solution. This excludes that particular perturbative weight grading, not finite duals at the actual bond strength. Allowing higher-weight components already at order zero, singular coefficients, or coupled retuning of existing layers can evade it. The successful construction above is nonperturbative in this sense and is not inferred from a strong-field series.

## Structural endpoint

The [ordered-product functional](ordered-product-functional.md) gives a related exact finite auxiliary quotient: multiplying a Pauli word's letters from right to left turns the full chain derivation into the onsite commutator. Its stationary functionals reproduce the chirality seed. Their coefficients do not decay with empty-site separation, however, and they are unbounded already on the weight-two Hilbert space. The same note identifies an uncancelled weight-three seam when a finite-ring conserved translation witness is unfolded directly into an interval. A formal stationary functional therefore does not supply the normalizable finite dual required here.

There are now two actual finite duals, at weights four and five, and an exact criterion for one type of further retuning. A proof for every fixed $M$ would still have to solve the kernel condition (5) repeatedly and control the resulting norms or demonstrate another finite construction. Neither the general interface gap, the ordered-product quotient, nor the present single continuation proves that statement. The large norm of the selected $M=5$ vector is only a property of this unoptimized choice.

## Reproduction

[weight_five_retuning.py](weight_five_retuning.py) performs the one affine rational solve using FLINT, then recomputes the complete Pauli derivative and checks all low-weight rows, current overlap, both symmetries, and exact preservation of weights at most three. All five checks pass. The final certificate consists of the rational vector and full derivative, rather than a numerical rank decision.

```sh
uv run --no-project --with python-flint python -B research/ising-energy-diffusion/work/weight_five_retuning.py --output research/ising-energy-diffusion/work/weight-five-retuning.json
```

The residual floor excludes a bounded-weight-five approximation class at every separation. It is not a lower bound on the unrestricted current atom or a counterexample to diffusion.
