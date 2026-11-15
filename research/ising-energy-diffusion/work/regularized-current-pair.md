# Optimized local primal and dual current bounds

Independent regularized primal and dual trials substantially tighten the finite-frequency symmetric-current certificate. At support ten the exact response obeys $F_J(0.3)\in[0.73039083,1.09866972]$ and $F_J(1)\in[0.55217461,0.55475388]$. The interval is still broad at $\eta=0.1$. These are infinite-volume bounds at positive frequency, not a zero-frequency extrapolation.

## Objective

Use $j=YZ-ZY$, the unchanged Hamiltonian generator $\delta=i[H,\cdot]$, and

$$
F_J(\eta)=\frac{g^2}{\chi}\operatorname{Re}\langle j,(\eta-\delta)^{-1}j\rangle.
$$

For independent local trials $a,b$, the [exact variational principle](corrector-variational.md) gives

$$
P_\eta(a)=\eta\|a\|^2+\eta^{-1}\|j-\delta a\|^2,
\quad
D_\eta(b)=2\operatorname{Re}\langle j,b\rangle-\eta\|b\|^2-\eta^{-1}\|\delta b\|^2,
$$

$$
\frac{g^2}{\chi}\max(0,D_\eta)\le F_J(\eta)\le\frac{g^2}{\chi}P_\eta,
$$

and

$$
P_\eta-D_\eta
=\eta^{-1}\|j-\delta a-\eta b\|^2
+\eta^{-1}\|\delta b+\eta a\|^2.
$$

The positive parameter is the Laplace frequency and the penalty in this variational objective. It does not introduce physical dissipation or alter the Hamiltonian.

## Local optimization

[regularized_current_pair.py](regularized_current_pair.py) uses reflection-odd trial words. The primal has even $Y$ parity and the dual has odd $Y$ parity, consistent with the commutator's parity change and the current source. These restrictions remove components that cannot improve either objective.

The primitive support cutoff is $r$, while the rectangular commutator includes every output word through support $r+1$. The primal solve minimizes $\|j-C_a a\|^2+\eta^2\|a\|^2$. The dual solves

$$
(C_b^\mathsf TC_b+\eta^2I)b=\eta j_b.
$$

The two domains have different parity, so their rectangular matrices differ. They represent the same full generator and the same physical current, not two different dynamics. At support ten, the primal domain has 195841 numerical symmetry coordinates and the dual has 196352, with 3145728 full output coordinates for each.

Both trial vectors are rounded independently to a $2^{-44}$ grid in the original Pauli coefficients, preserving reflection exactly. Integer commutator evaluation then supplies rational primal and dual values, both full residuals, and their exact squared norms. The code checks the gap identity as an equality of fractions at every retained parameter value. Solver stopping tolerances select trial vectors; they are not assumptions behind the enclosure.

## Result

Every displayed endpoint is rounded outward. Exact fractions, trial norms, individual defect norms, and solver information are retained in the [span-six](regularized-pair-span6.json), [span-eight](regularized-pair-span8.json), and [span-ten](regularized-pair-span10.json) data.

| $\eta$ | Span-six enclosure | Span-eight enclosure | Span-ten enclosure |
| --- | --- | --- | --- |
| $1$ | $[0.53775921,0.56920551]$ | $[0.54902577,0.55797871]$ | $[0.55217461,0.55475388]$ |
| $0.3$ | $[0.51514171,1.40151794]$ | $[0.64301531,1.21345378]$ | $[0.73039083,1.09866972]$ |
| $0.1$ | $[0.22127897,3.99564981]$ | $[0.31515777,3.30600550]$ | $[0.40665502,2.82478650]$ |

At $\eta=0.3$, merely reusing the old unregularized correctors and current-moment bounds gave $[0.46527432,1.13023558]$. Independent optimization primarily improves the lower endpoint. At $\eta=1$, the gap decreases from about $0.03145$ at span six to $0.002579$ at span ten. At $\eta=0.1$, the span-ten gap remains about $2.418$ and cannot identify a small-frequency trend or a diffusion coefficient.

The exact support-ten trials at $\eta=0.3$ have 391682 primal and 392704 dual Pauli terms. Both full defects reach support eleven. The retained [pair archive](abel-pair-span10-eta3_10.npz) stores integer labels, integer numerators, positive integer denominators, and the rational frequency. It was read back and reproduced the exact certificate without repeating the optimization.

## Verification

The [small-support check](check_regularized_current_pair.py) compares the numerical solution, after dyadic rounding, with the independent closed-form support-two problem. That problem has one primal direction $XZ-ZX$ and two dual directions $YZ-ZY$ and $XY-YX$. Its unnormalized optima are

$$
P_2^*(\eta)=\frac{2(\eta^2+4g^2)}{\eta[\eta^2+4(g^2+h^2)]},
$$

$$
D_2^*(\eta)=
\frac{2\eta(\eta^2+4g^2+8)}
{(\eta^2+4h^2)(\eta^2+4g^2+8)-16g^2h^2}.
$$

The rounded upper value is above the analytic primal optimum and the rounded lower value below the analytic dual optimum, with discrepancy below $10^{-20}$ at each tested frequency. This checks the generator signs, current normalization, and the exterior terms in the dual commutator. The exact full-space gap identity and stored-archive readback also passed.

Reproduce the largest run and its saved certificate with:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/regularized_current_pair.py --span 10 --save-eta 0.3 --output research/ising-energy-diffusion/work/regularized-pair-span10.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/regularized_current_pair.py --verify-pair research/ising-energy-diffusion/work/abel-pair-span10-eta3_10.npz
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/check_regularized_current_pair.py
```

## Remaining scale

For a zero-frequency scalar theorem, the two defect norms must be $o(\sqrt\eta)$ and the primal value must approach a common positive finite limit. The computed defects do not exhibit that control as frequency decreases at fixed support. A larger-support or tensor construction must be assessed by these exact defect norms, not by a central estimate alone.

The actual target additionally needs nonzero momentum. The [finite-momentum criterion](finite-momentum-certificate.md) and [joint-scale computation](joint-memory-certificate.md) address that separate requirement. Their current convention and positive-frequency values differ from $F_J$, even though their finite diffusive limits would agree after the exact gauge conversion.
