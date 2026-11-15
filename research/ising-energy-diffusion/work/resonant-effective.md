# Second-order resonant dynamics

Date: 2026-11-15. Status: explicit local effective Hamiltonian and exact obstruction to finite-local perturbative correctors. The model at the fixed transverse coupling $g=7/5$ is not replaced by the effective model. No convergence of the perturbation expansion, no infinite-temperature atom, and no diffusion result is asserted.

## Result

The resonant equation left by [the corrector ansatz](corrector-ansatz.md) has the concrete Hamiltonian form

$$
P_d\delta_XG_d\delta_XP_d=-i[H_2,\cdot],
\qquad
i[H_2,b]=\frac{U}{2h},
\quad U=C+W.
\tag{1}
$$

The second-order Hamiltonian describes a local diagonal shift and exchanges of adjacent opposite spins whose outer neighbors agree. Its one-down-spin sector carries a nonzero expectation of $U$ in momentum eigenstates. This excludes a finite-local exact solution $b$ of (1), at every support.

The same sector gives a stronger obstruction to the original perturbative construction: **no formal Laurent current corrector with a finite principal part and finite-local coefficients can solve the normalized-current equation around zero transverse field.** The proof needs only finitely many coefficient identities and does not assume convergence of the series.

This obstruction does not exclude approximate correctors at fixed $g$, or a solution in the closure of the effective commutator range in the susceptibility Hilbert norm. The sector used in the proof has exponentially small infinite-temperature weight.

An exact finite-norm inverse is not the target of the [critical variational criterion](corrector-variational.md). If $j=\delta a$ with $\|a\|<\infty$, its Abel response is at most $\eta\|a\|^2$ and tends to zero. A finite positive Abel limit instead requires a critical approximate-corrector family, with diverging primitive norm and vanishing residual at matched scales. The no-go result below therefore closes one exact perturbative ansatz; it is not evidence against infinite-temperature diffusion at $g=1.4$.

## Effective Hamiltonian

Keep the longitudinal field $h=1809/2000$ fixed, and write

$$
H(\lambda)=H_d+\lambda V,
\qquad
H_d=\sum_i(Z_iZ_{i+1}+hZ_i),
\qquad V=\sum_iX_i.
$$

The physical target is $\lambda=g=7/5$; $\lambda$ is used here only to organize a formal expansion. On a finite ring, let $P_E$ be the spectral projection of $H_d$. Its second-order degenerate perturbation Hamiltonian is

$$
H_2=\sum_E P_E V(E-H_d)^{-1}(1-P_E)VP_E.
\tag{2}
$$

There is no resonant single-spin flip at the specified $h$, so $P_EVP_E=0$. For a block-diagonal observable $b=P_db$, direct evaluation of the energy-block matrix elements gives

$$
P_d\delta_XG_d\delta_Xb=-i[H_2,b].
\tag{3}
$$

For example, if $b_E=P_EbP_E$, the off-diagonal block of $G_d\delta_Xb$ is

$$
(G_d\delta_Xb)_{EF}
=\frac{V_{EF}b_F-b_EV_{EF}}{E-F}.
$$

In the second commutator, the terms containing $b_F$ cancel. The remaining $E$ block is $-i[\sum_{F\ne E}V_{EF}V_{FE}/(E-F),b_E]$, proving the sign and factor in (3).

For the target field, (2) has the finite-range expression

$$
\boxed{
H_2=\sum_i\frac{Z_i}{2(h+Z_{i-1}+Z_{i+1})}
+\sum_{i,a=\pm1}\frac{P_{i-1}^aP_{i+2}^a}{h(h+2a)}
\frac{X_iX_{i+1}+Y_iY_{i+1}}2,
\quad P_i^a=\frac{1+aZ_i}{2}.
}
\tag{4}
$$

The diagonal term comes from flipping site $i$ twice: its energy denominator is $2Z_i(h+Z_{i-1}+Z_{i+1})$.

For an off-diagonal transition, two nonadjacent flips have additive energy changes. If their combined process is resonant, their two intermediate denominators are opposite and cancel. For adjacent opposite spins $(b,-b)$ with equal outer neighbors $a$, the two denominators instead give

$$
\frac1{2b(h+a)-2}+\frac1{-2b(h+a)-2}
=\frac1{h(h+2a)}.
$$

Adjacent same-sign flips are not resonant at the target $h$. The simple formula (4) should not be extended without modification to exceptional fields such as $h=\pm1$, where additional two-spin resonances can occur; the single-flip exceptional values $0,\pm2$ are excluded as well.

In anchored Pauli notation, (4) is equivalently

$$
\begin{aligned}
4h(h^2-4)H_2={}&2(h^2-2)Z-4hZZ+4ZZZ\\
&+h(XX+YY+ZXXZ+ZYYZ)\\
&-2(XXZ+YYZ+ZXX+ZYY).
\end{aligned}
\tag{5}
$$

It separately conserves $\sum Z_i$ and $\sum Z_iZ_{i+1}$. The hopping amplitudes in the two equal-neighbor backgrounds are different:

$$
t_+=\frac1{h(h+2)}=\frac{4000000}{10508481},
\qquad
t_-=\frac1{h(h-2)}=-\frac{4000000}{3963519}.
$$

The full effective source $U$ is not conserved by $H_2$. Its exact local commutator has 26 Pauli terms, with squared fluctuation norm

$$
\|i[H_2,U]\|^2
=\frac{2676316352000000000000}{530108346002510860641}>0.
$$

The obstruction below therefore uses a specific invariant sector, rather than incorrectly treating $U$ itself as an effective conserved charge.

## Isolated one-down sector

Consider a periodic ring of $N\ge4$ sites and the all-plus state $\Omega_N$. A configuration with $m$ down spins and $k$ domain walls has diagonal-energy deficit

$$
E(\Omega_N)-E=2hm+2k.
$$

A one-down configuration has $m=1$, $k=2$, and energy

$$
E_1=N(1+h)-4-2h.
$$

Every nonuniform configuration with $m\ge2$ has deficit at least $4h+4>2h+4$. The all-down state has deficit $2hN>2h+4$ for the target $h$ and $N\ge4$. Thus the eigenspace at $E_1$ consists exactly of the $N$ one-down-spin states. It is isolated from the rest of the diagonal spectrum.

Let $|x\rangle$ denote the state with the down spin at site $x$, and let $T|x\rangle=|x+1\rangle$. From (4),

$$
H_2\big|_1=\epsilon_N I+t_+(T+T^\dagger),
\qquad
\epsilon_N=\frac{N}{2(h+2)}+\frac{2-h}{h(h+2)}.
\tag{6}
$$

The resonant source is

$$
U=\sum_i(1+Z_{i-1}Z_{i+2})
(X_iY_{i+1}-Y_iX_{i+1}).
$$

On the one-down sector the outer-neighbor factor equals two on every allowed hop, and hence

$$
\boxed{U\big|_1=4i(T-T^\dagger).}
\tag{7}
$$

For $q\in2\pi\mathbb Z/N$, define

$$
|q\rangle=N^{-1/2}\sum_xe^{iqx}|x\rangle.
$$

It is an exact eigenstate of $H_2$, with

$$
\langle q|U|q\rangle=8\sin q.
\tag{8}
$$

Every commutator $i[H_2,b]$ has zero expectation in this eigenstate. Choosing a sufficiently large ring divisible by four and $q=\pi/2$ contradicts equation (1). A finite-local formal translation-sum identity periodizes exactly on sufficiently large rings. Therefore

$$
\boxed{\text{The second-order resonant equation has no finite-local exact solution }b.}
\tag{9}
$$

There is no support cutoff in this conclusion.

## Every finite-pole local Laurent ansatz fails

The obstruction can be strengthened without solving any higher-order effective Hamiltonian. Suppose, formally,

$$
a(\lambda)=\sum_{n=-m}^\infty\lambda^n a_n,
\qquad
(\delta_d+\lambda\delta_X)a(\lambda)=j,
\tag{10}
$$

with finite $m$ and every $a_n$ a finite-local density class. Choose a ring divisible by four large enough to periodize the coefficient equations through order $\lambda^1$. Only $a_{-m},\ldots,a_1$ are needed. These finitely many equations imply the exact finite-ring identity

$$
\delta_N(\lambda)\left(\sum_{n=-m}^1\lambda^n(a_n)_N\right)
=j_N+\lambda^2(\delta_Xa_1)_N.
\tag{11}
$$

Within momentum sector $q=\pi/2$, the one-down eigenstate of $H_d$ is simple and isolated. Since $H_N(\lambda)$ is a finite-dimensional analytic matrix family preserving momentum, it has an analytic eigenbranch $\psi_q(\lambda)$ issuing from that state. Taking its expectation in (11), for every sufficiently small nonzero $\lambda$, gives

$$
\langle j_N\rangle_{\psi_q(\lambda)}
=-\lambda^2\langle(\delta_Xa_1)_N\rangle_{\psi_q(\lambda)}
=O(\lambda^2).
\tag{12}
$$

Negative powers in the truncated primitive cause no difficulty: for each nonzero $\lambda$, its commutator expectation is exactly zero.

On the other hand, the exact short identity from the preceding note gives

$$
j_N=\delta_N(\lambda)\left(-\frac{A_N}{2h}\right)
+\frac\lambda hC_N,
\qquad A=XZ-ZX,\quad C=XY-YX.
$$

On the one-down sector, $C=2i(T-T^\dagger)$, so analytic continuity of the eigenbranch yields

$$
\langle j_N\rangle_{\psi_q(\lambda)}
=\frac\lambda h\langle C_N\rangle_{\psi_q(\lambda)}
=\frac{4\lambda}{h}\sin q+O(\lambda^2).
\tag{13}
$$

At $q=\pi/2$, this contradicts (12). Thus (10) is impossible for every finite pole order $m$. No convergence assumption, no estimates on higher coefficients, and no uniform-in-volume perturbation radius enter the argument: the ring is fixed after the finite set of coefficient identities is selected.

This theorem concerns an exact formal perturbative primitive. It does not exclude approximate fixed-$g$ correctors, fluctuation-Hilbert coefficients that have no finite-local representative, an infinite negative-power tail, or a construction not organized around $\lambda=0$. The physical current is $J(\lambda)=\lambda j$; its expectation on this dilute eigenbranch begins at order $\lambda^2$. These finite-volume excited-state currents are compatible with an infinite-temperature diffusion prediction.

## Why this is not a Hilbert-range obstruction

The finite-ring operator $Q_N=\Pi_1U_N\Pi_1$, where $\Pi_1$ projects onto the one-down sector, is conserved by $H_2$. But

$$
\frac{2^{-N}}N\operatorname{Tr}(Q_N^2)=32\,2^{-N}\longrightarrow0.
\tag{14}
$$

It supplies no positive thermodynamic susceptibility weight. The argument cannot exclude $U$ from the closure of the effective commutator range in the fluctuation Hilbert norm.

The topology distinction is explicit. For a translation sum $O$ with a density $o$ supported on $R$ sites, define the one-down functional

$$
\mathcal F_q(O)=\lim_{N\to\infty}
\left(\langle q_N|O_N|q_N\rangle-
\langle\Omega_N|O_N|\Omega_N\rangle\right),
\qquad q_N\to q.
$$

The reduced one-down state on this interval gives

$$
\mathcal F_q(O)
=\langle\psi_R(q)|o|\psi_R(q)\rangle
-R\langle\Omega_R|o|\Omega_R\rangle,
\quad
\psi_R(q)=\sum_{x\in R}e^{iqx}|x\rangle,
$$

and hence $|\mathcal F_q(O)|\le2R\|o\|_\infty$. It annihilates every local effective commutator, while $\mathcal F_q(U)=8\sin q$.

This functional is unbounded even on the reflection-odd fluctuation space. For $R\ge0$, take the density

$$
B_R=\left(\prod_{i=1}^R\frac{1+Z_i}{2}\right)
(X_0Y_{R+1}-Y_0X_{R+1}).
$$

Its Pauli expansion has $2^{R+1}$ distinct anchored words, each with coefficient magnitude $2^{-R}$, so

$$
\|B_R\|_0^2=2^{1-R},
\qquad
\mathcal F_q(B_R)=4\sin((R+1)q).
\tag{15}
$$

For $q=\pi/2$ and even $R$, the functional remains of magnitude four while the fluctuation norm tends to zero. Therefore the finite-local obstruction is not continuous in the norm used by the current-corrector residual certificates.

There is an extension in a stronger, explicitly specified topology. If a primitive has a local decomposition $b=\sum_Rb_R$ with $\sum_RR^2\|b_R\|_\infty<\infty$, and its commutator identity is asserted in the corresponding weighted local-charge completion, $\mathcal F_q$ may be applied term by term and again rules out (1). The factor $R^2$ controls the support growth and the $O(R)$ number of local Hamiltonian terms in a commutator. This extension must not be silently applied to an identity asserted only in the susceptibility Hilbert completion.

## Exact calculation

[resonant_effective.py](resonant_effective.py) retains the local Hamiltonian and exact translated-Pauli commutator routine. On an eight-site ring it compares three independent representations: the complete two-flip virtual-path sum, the constrained local formula (4), and the Pauli density (5). It also checks the minus sign in (3) on a nonzero diagonal reflection-odd observable, both effective conservation laws, the isolated one-down sector, its hopping matrix, and the two current matrices. Every check passed with rational arithmetic; [the exact output](resonant-effective-check.json) is retained.

Run from the repository root:

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/resonant_effective.py --output research/ising-energy-diffusion/work/resonant-effective-check.json
```

The finite calculation checks conventions and the local expression. The all-support exclusion of finite-local resonant solutions and finite-pole Laurent series is proved above, rather than inferred from the eight-site example.
