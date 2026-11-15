# Exact current moment and finite frequency bound

The fixed chain admits inexpensive exact current moments in the thermodynamic limit. The calculation below obtains 28 Lanczos coefficients and rigorous bounds at positive Laplace frequency. A finite prefix leaves the zero-frequency response undetermined. These results do not decide the diffusion proposition.

## Exact algebra

Write $\mathcal A O=i[H,O]$ and use the fluctuation inner product at momentum zero,

$$
\langle a,b\rangle_0=\sum_x\tau(a_x^\dagger b_0).
$$

Translation sums of distinct Pauli words, represented once with their leftmost nonidentity at site zero, are orthonormal in this inner product. All sums below denote these fluctuation vectors, rather than norm-convergent observables. The energy current and its derivative are

$$
J=g\sum_x(Y_xZ_{x+1}-Z_xY_{x+1}),\qquad
\mathcal A J=2gh\sum_x(X_xZ_{x+1}-Z_xX_{x+1}).
$$

Consequently

$$
C_J(0)=2g^2=\frac{98}{25},\qquad
\|\mathcal A J\|_0^2=8g^2h^2,
\qquad
\chi=\frac{15112481}{4000000}=3.77812025.
$$

Here $C_J(t)=\langle J,e^{t\mathcal A}J\rangle_0$ is real and even. Let $d\mu(\omega)$ be its even positive spectral measure, with total mass $\mu_0=2g^2$. For each $n$,

$$
\mu_{2n}=\int\omega^{2n}\,d\mu(\omega)=\|\mathcal A^nJ\|_0^2,
\qquad \mu_{2n+1}=0.
$$

The implementation applies $i[2000H,\cdot]$ to $J/g$ using integer coefficients and divides the squared norm by $2000^{2n}/g^2$. It neither chooses a finite chain nor truncates a generated Pauli word. A term cap only stops the calculation before proceeding to the next moment. Monic orthogonal polynomials then yield the rational numbers $\beta_n=b_n^2$ without floating-point cancellation.

## Calculation

The retained result contains moments through $\mu_{56}$ and coefficients through $b_{28}$. The final commutator has 857384 distinct translation classes and support at most 16; generation of the moments took about 14 seconds on the task machine. This is a sparse Krylov calculation, not enumeration of every operator with that support.

The first coefficients are

$$
b_1=2h=1.809,\quad b_2=2g=2.8,\quad
b_3=\sqrt8,\quad b_4=\sqrt{15.84},
$$

followed by $b_5\approx5.037587575$, $b_6\approx6.241848430$, and $b_{28}\approx17.815983565$. The complete rational moments and squared coefficients are in [current-moment.json](current-moment.json).

Reproduce the result with:

```sh
uv run research/ising-energy-diffusion/work/current_moment.py --order 28 --max-terms 1000000 --output research/ising-energy-diffusion/work/current-moment.json
uv run research/ising-energy-diffusion/work/check_current_moment.py
uv run research/ising-energy-diffusion/work/plot_current_bound.py
```

The algebra checks conservation of $H$, conservation of the total current at $h=0$, and the exact force at the fixed nonzero $h$. A separate direct $256\times256$ matrix calculation on an eight-site periodic chain agrees with the thermodynamic moments through order eight to relative tolerance $2\times10^{-13}$. This checks the implementation's phase, translation, and normalization conventions; it is not an independent proof audit of every high-order coefficient.

## Resolvent enclosure

For $z>0$, define

$$
F(z)=\frac1\chi\int_0^\infty e^{-zt}C_J(t)\,dt
=\frac1\chi\int\frac{z}{z^2+\omega^2}\,d\mu(\omega).
$$

Lanczos reduction gives a Jacobi matrix with zero diagonal and positive off-diagonal coefficients $b_n$. With the normalization $R_0(z)=\chi F(z)/\mu_0$, its continued fraction is

$$
R_0(z)=\cfrac1{z+\cfrac{b_1^2}{z+\cfrac{b_2^2}{z+\cdots}}}.
$$

Every stripped tail resolvent is positive at $z>0$: the stripped Jacobi operator also has an even positive spectral measure. At a fixed depth, replacing the unknown nonnegative tail by zero and infinity brackets the true answer, and each map $r\mapsto1/(z+b_n^2r)$ reverses the ordering. Hence if $F_N$ is the fraction using $b_1,\ldots,b_N$ and final denominator $z$,

$$
F_{2m-1}(z)\leq F(z)\leq F_{2m}(z).
$$

This finite-depth statement uses the exact generator's spectral measure and a finite number of Schur complements; it does not presume a transport limit or an infinite continued-fraction closure. The local finite-range dynamics has the standard selfadjoint fluctuation generator; finite removal of Jacobi edges is a bounded perturbation, so the stripped operators and their spectral measures are well defined.

The exact rational bounds computed from the 28 coefficients are shown below with outward-rounded decimal endpoints.

| $z$ | Lower bound on $F(z)$ | Upper bound on $F(z)$ |
| --- | --- | --- |
| $0.01$ | $0.01941678$ | $40.95184140$ |
| $0.03$ | $0.05811904$ | $13.65701320$ |
| $0.1$ | $0.18889094$ | $4.11883128$ |
| $0.3$ | $0.46527431$ | $1.43383358$ |
| $1$ | $0.53451770$ | $0.56980081$ |
| $3$ | $0.28138761$ | $0.28139793$ |
| $10$ | $0.1006852085628401$ | $0.1006852085628418$ |

The full rational endpoints in the data file are authoritative. At any fixed finite depth, the lower bound tends to zero and the upper bound diverges as $z\downarrow0$. The narrow enclosure at large $z$ therefore cannot be extrapolated into a finite positive bound on $F(0^+)$.

## Finite prefix ambiguity

This failure is intrinsic to finite moment data. Fix arbitrary positive $b_1,\ldots,b_N$ and complete the Jacobi matrix by setting every later coefficient equal to a constant $c>0$. The resulting bounded selfadjoint operator has the same moments through order $2N$ as the given prefix. Its normalized tail resolvent at level $N$ is exactly

$$
r_c(z)=\frac{2}{z+\sqrt{z^2+4c^2}},\qquad r_c(0^+)=\frac1c.
$$

For $N=2m$, backwards substitution gives

$$
F^{(c)}(0^+)=\frac{\mu_0}{\chi c}
\prod_{j=1}^{m}\frac{b_{2j}^2}{b_{2j-1}^2}.
$$

For odd $N$, the result is instead proportional to $c$, again with a strictly positive fixed prefactor. Varying $c$ produces every strictly positive finite zero-frequency response while retaining the entire measured prefix. Terminating the Jacobi chain after a suitable even or odd number of edges additionally produces either a zero-frequency atom and divergent response, or a spectral gap at zero and vanishing response, without changing the fixed prefix.

These completions are examples of spectral measures consistent with the finite data. They are not alternative realizations of the prescribed Ising Hamiltonian and are not counterexamples to its diffusion conjecture. They prove that an argument using only the finite moments and spectral positivity cannot determine its diffusion coefficient or establish its positivity and finiteness.

![Positive-frequency current bounds and synthetic continuations with distinct zero-frequency limits](../output/current-bound.png)

The figure uses the same 28-coefficient prefix for all three colored curves. The value $1.447$ is chosen merely to illustrate compatibility with the numerical estimate quoted in the [literature note](literature.md); all three continuations are synthetic.

## Implication for the target

Even proving a finite positive $F(0^+)$ would leave the joint small-momentum and low-frequency limit in the [memory-kernel reduction](memory-kernel.md) to establish. The most useful next input would be a uniform tail estimate or a limiting-absorption estimate on the omitted operator sector, with hypotheses derived from this Hamiltonian. More exact moments alone cannot supply that estimate.
