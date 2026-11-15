# Fixed-coupling obstruction to a local current inverse

At every fixed transverse field $g\ne0$, including the requested $g=7/5$, the current $j=YZ-ZY$ is not the commutator of any finite-support density in the zero-momentum susceptibility space. A conserved finite-ring translation observable proves this without a small-$g$ expansion. It also gives a positive residual floor at every fixed support. The floor decays exponentially with support, so it does not exclude the approximate correctors required by diffusion.

## Statement

Use $\delta=i[H,\cdot]$, $\chi=1+g^2+h^2$, and the anchored Pauli-word norm of the [corrector variational principle](corrector-variational.md). If $a$ has span at most $R\ge1$, then

$$
\boxed{
\|j-\delta a\|^2
\ge \frac{4g^2}{\chi}(2R-1)^2\,16^{-R}>0.
}
\tag{1}
$$

The inequality holds for arbitrary complex coefficients, arbitrary primitive norm, and every real $h$. In particular, no exact finite-local inverse exists at the fixed physical coupling. This strengthens the scope of the earlier [formal Laurent obstruction](resonant-effective.md), which concerned local coefficients in an expansion around $g=0$.

## Conserved translation witness

On a periodic ring of $N\ge3$ sites, let

$$
H_N=\sum_{x\bmod N}(Z_xZ_{x+1}+gX_x+hZ_x),
\qquad
j_N=\sum_{x\bmod N}(Y_xZ_{x+1}-Z_xY_{x+1}).
$$

Let $T_N$ translate each spin from site $x$ to $x+1$, and write $\tau_N=2^{-N}\operatorname{Tr}$. Since $T_N$ commutes with $H_N$, the Hermitian observable

$$
Q_N=H_N\frac{T_N-T_N^\dagger}{2i}
\tag{2}
$$

is conserved. Its overlap with the current is exactly

$$
\tau_N(j_NH_NT_N)
=-igN(N-2)2^{2-N},
\qquad
\tau_N(j_NQ_N)=-gN(N-2)2^{2-N}.
\tag{3}
$$

To prove the first identity, use the single-cycle trace formula

$$
\operatorname{Tr}\!\left[(P_0\otimes\cdots\otimes P_{N-1})T_N\right]
=\operatorname{tr}(P_{N-1}\cdots P_0).
\tag{4}
$$

Here $\operatorname{tr}$ is the two-dimensional trace, and onsite products are taken in their original operator order before applying (4). In the product of one current bond with $H_N$, every longitudinal-field or Ising-bond term leaves a traceless one-site Pauli product in (4). The two transverse-field terms on the current bond contribute opposite scalars and cancel. Each transverse-field term outside that bond contributes $-4ig$ after summing the two orientations of $j$. There are $N(N-2)$ such bond-site pairs. Division by $2^N$ proves (3). The second identity follows because $H_N$ commutes with $T_N$ and cyclicity gives

$$
\tau_N(j_NH_NT_N^\dagger)
=\overline{\tau_N(j_NH_NT_N)}.
$$

The spectral bound $0\le[(T_N-T_N^\dagger)/(2i)]^2\le I$, together with commutation with $H_N$, yields

$$
0<\tau_N(Q_N^2)\le\tau_N(H_N^2)=N\chi.
\tag{5}
$$

Strict positivity follows already from the nonzero overlap in (3).

## Periodization and residual floor

For a traceless local density $v$ whose anchored span is at most $s$, let $v_N$ be its translation sum on the ring. When $N>2(s-1)$, periodization is an exact susceptibility isometry:

$$
\frac1N\tau_N(v_N^\dagger v_N)=\|v\|^2.
\tag{6}
$$

For completeness, an anchored Pauli word has nonidentity endpoints. On the ring its exterior identity gap has length at least $N-s>s-2$, whereas every interior gap has length at most $s-2$. This uniquely identifies the cut recovering the anchored word. Its $N$ translates are distinct, and different anchored words cannot share a cyclic orbit. Pauli orthogonality now proves (6) for arbitrary finite linear combinations. This argument also identifies the zero-norm translation-difference quotient correctly.

Set $r=j-\delta a$. A nearest-neighbor commutator increases anchored span by at most one, so $r$ has span at most $R+1$. Choose $N=2R+1$. Periodization commutes with the generator, giving

$$
r_N=j_N-i[H_N,a_N].
$$

Conservation of $Q_N$ makes the commutator term orthogonal to it. Therefore Cauchy–Schwarz, (3), (5), and (6) imply

$$
\begin{aligned}
\|r\|^2
&=\frac1N\tau_N(r_N^\dagger r_N)\\
&\ge\frac{|\tau_N(j_NQ_N)|^2}{N\tau_N(Q_N^2)}\\
&\ge\frac{g^2(N-2)^2\,2^{4-2N}}{\chi}
=\frac{4g^2}{\chi}(2R-1)^2\,16^{-R}.
\end{aligned}
\tag{7}
$$

No assumption about the primitive's reflection sector, number of Pauli terms, or coefficient size enters.

## Consequence for a regularized corrector

For the zero-momentum primal objective

$$
\mathcal P_\eta(a)=\eta\|a\|^2+\eta^{-1}\|j-\delta a\|^2,
$$

(1) gives

$$
\mathcal P_\eta(a)\ge
\frac{4g^2}{\chi\eta}(2R-1)^2\,16^{-R}.
\tag{8}
$$

Thus any family with bounded primal cost as $\eta\downarrow0$ must have diverging support. More quantitatively, it must obey

$$
R(\eta)\ge
\frac{\log(1/\eta)+2\log\log(1/\eta)}{\log16}+O(1).
\tag{9}
$$

Indeed, $\mathcal P_\eta\le B$ implies $R\log16\ge\log(1/\eta)+2\log(2R-1)+\log(4g^2/(\chi B))$. First dropping the nonnegative logarithm bounds $R$ below by a positive multiple of $\log(1/\eta)$; substituting that lower bound back proves (9).

This is only a weak necessary support scale. It supplies neither a construction at that scale nor the norm-residual asymptotic $AE(A)\to c/2$. It concerns the zero-momentum symmetric-current corrector, not directly the finite-momentum source used by the tensor certificates.

## Thermodynamic limitation

The witness is nonlocal and its current weight vanishes. In fact,

$$
\tau_N(Q_N^2)
=\frac12\left(N\chi-\operatorname{Re}\tau_N(H_N^2T_N^2)\right)
=\frac{N\chi}{2}+O(N^2 2^{-N}).
\tag{10}
$$

To obtain the error bound without a spectral assumption, apply the permutation-cycle trace identity to each Pauli term in $H_N^2$. The permutation $T_N^2$ has at most two cycles, so the normalized trace of any such term has modulus at most $2^{2-N}$. The sum of absolute coefficients in $H_N^2$ is at most $N^2(1+|g|+|h|)^2$.

Consequently the normalized current projection detected by this single charge satisfies

$$
\frac{|\tau_N(j_NQ_N)|^2}{N\tau_N(Q_N^2)}
\sim\frac{2g^2}{\chi}(N-2)^2\,2^{4-2N}
\longrightarrow0.
\tag{11}
$$

It proves no positive infinite-volume Drude weight. An exponentially vanishing support floor is compatible with dense commutator range, with an inverse belonging only to a Hilbert-space completion, and with the critical approximate correctors required for a finite positive Abel response. The fixed diffusion proposition remains unresolved.

The [complete translation-family optimization](translation-charge-family.md) strengthens the finite-support floor by using every $H_N\sin(mP)$ witness. Its thermodynamic current weight still vanishes exponentially. The same note proves exponential weakness for every fixed-degree polynomial in $H_N$ multiplied by arbitrary translation sines, uniformly over system-size-dependent linear combinations. Unrestricted energy spectral functions remain outside that conclusion.

## Reproduction

[translation_current_obstruction.py](translation_current_obstruction.py) evaluates $\operatorname{Tr}(j_NH_NT_N)$ and $\operatorname{Tr}(H_N^2T_N^2)$ directly in the computational basis, using integer Pauli phases. It checks (3) and (5) for $N=3,\ldots,10$, and cyclic-orbit orthogonality for every anchored word through span five. The exact fractions are saved in [translation-current-obstruction.json](translation-current-obstruction.json).

```sh
uv run research/ising-energy-diffusion/work/translation_current_obstruction.py
```

These finite checks substantiate the conventions; the all-$R$ conclusion follows from the algebraic proof above.
