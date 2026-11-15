# Ising energy diffusion exploration

Date: 2026-11-15. The specified diffusion proposition remains unresolved: this exploration has produced neither a proof nor a counterexample. Numerical evidence supports a diffusion coefficient near $1.45$, but the required simultaneous long-time and long-distance limit is not established. The strongest new result in this batch is an exact reduction to a joint projected-current resolvent limit, together with exact finite-frequency bounds and an explicit demonstration of what finite current moments cannot determine.

## Target

The authoritative [problem](../input/64-ising-energy-diffusion.md) fixes the infinite-temperature, infinite-volume tilted-field Ising chain with $g=7/5$ and $h=1809/2000$. It asks for a single $D\in(0,\infty)$ such that

$$
\frac{S(\varepsilon\kappa,t/\varepsilon^2)}{\chi}
\longrightarrow e^{-D\kappa^2t}
$$

for every real $\kappa$ and every $t>0$. Here $\chi=3.77812025$. The thermodynamic limit is built into the dynamics and precedes the scaling limit.

## Analytic reduction

For the prescribed symmetric energy density, direct Pauli algebra gives

$$
\dot e_x=j_x-j_{x+1},\qquad
j_x=g(Y_xZ_{x+1}-Z_{x-1}Y_x),\qquad
\sum_x\tau(j_xj_0)=2g^2=3.92.
$$

In the momentum fluctuation Hilbert space, project away the energy vector and let $K_k$ be the compressed selfadjoint commutator generator. Set

$$
s(k)=1+(g^2+h^2)\cos^2(k/2),\qquad
M(k,z)=s(k)^{-1}\langle j,(z-iK_k)^{-1}j\rangle_k.
$$

The exact Schur-complement identity is

$$
\int_0^\infty e^{-zt}\frac{S(k,t)}{s(k)}\,dt
=\frac1{z+4\sin^2(k/2)M(k,z)}.
$$

The target is therefore equivalent to

$$
\lim_{k\to0}M(k,k^2z)=D\in(0,\infty)
\quad\text{for every }z>0.
$$

The sufficiency argument uses positivity of the temporal spectral measure, tightness, and convergence to a Cauchy frequency distribution. It yields the full time-dependent exponential, without an additional assumption permitting pointwise inverse Laplace transformation. This is a reduction of the target, not a proof that its condition holds.

The [complete derivation](../work/memory-kernel.md) also constructs a common anchored-Pauli-word Hilbert space in which

$$
L_k=L_0+(e^{-ik}-1)B+(e^{ik}-1)B^\dagger,
\qquad \|L_k-L_0\|=4|\sin(k/2)|.
$$

Thus momentum is a bounded perturbation coupling the conserved energy vector to other operators. The conjectured diffusive decay corresponds to a resonance width of order $k^2$. An ordinary norm-resolvent estimate is too weak at frequency $z\sim k^2$; a limiting-absorption or decay estimate in the orthogonal sector is still needed.

Changing to the onsite-assigned energy density changes $S(k,t)$ by at most $2\sqrt{\chi(g^2+h^2)}|\sin(k/2)|$, uniformly at all times. The density convention consequently introduces no loophole in the target limit.

## Exact computation

The [moment calculation](../work/current-moment.md) computes 29 even current moments, through order 56, and 28 squared Lanczos coefficients as exact rational numbers. No finite-volume or operator-support truncation is used for those moments. The final commutator has 857384 translation classes of Pauli words and support at most 16. Low-order moments agree with an independent eight-site matrix calculation through order eight.

For the Abel current integral

$$
F(z)=\frac1\chi\int_0^\infty e^{-zt}C_J(t)\,dt,
$$

continued-fraction alternants give exact upper and lower bounds at each positive $z$. For example,

$$
0.53451770<F(1)<0.56980081,
\qquad
0.01941678<F(0.01)<40.95184140.
$$

The widening near zero is essential. A constant Jacobi tail can be attached to the same finite coefficient prefix to produce any prescribed positive finite $F(0^+)$. Suitable finite terminations produce zero or divergent response. These are synthetic spectral completions, not realizations of the fixed Hamiltonian. They prove that finite moments plus spectral positivity cannot certify diffusion.

![Exact finite-frequency enclosure and synthetic spectral completions](current-bound.png)

The exact [data](../work/current-moment.json), source code, reproduction commands, and the finite-prefix ambiguity proof are retained in the moment note. The plotted curves are illustrations of missing spectral information and should not be read as competing physical predictions.

## Obstruction and literature

Chiba's [conserved-charge theorem](https://arxiv.org/html/2307.16703v3#S3) applies because both fields and the Ising coupling are nonzero. It excludes additional conserved densities of every fixed finite support, beyond the Hamiltonian and identity. A separate exact modular calculation in this batch obtained the expected rank $3071/3072$ through support six. The theorem already covers every larger fixed support, so extending the rank calculation would add little toward diffusion.

The current is not conserved:

$$
\dot J=2gh\sum_x(X_xZ_{x+1}-Z_xX_{x+1}),
\qquad C_J''(0)=-8g^2h^2.
$$

Neither this identity nor the conserved-charge theorem excludes quasilocal conserved quantities, increasingly slow operators, a later anomalous regime, or a singular low-frequency spectral measure. Details and the exact rank argument are in the [obstruction note](../work/obstruction.md).

The [literature note](../work/literature.md) records the same-parameter numerical estimates, the failed transfer from dissipative and random large-dimension models, and conditional results for current Lanczos tails. In particular, leading operator-growth estimates do not control the odd/even coefficient structure that affects zero-frequency response. The largest cited truncated-propagator calculation used about 30 GB, beyond the stated 24 GiB machine memory; reproducing its numerical value is not the most informative next step.

## Remaining step

A sufficient route is to prove an integrable bound on the projected current correlation uniform for small $k$, together with a strictly positive integral at $k=0$. Another is to prove a finite positive projected-current spectral density near zero, uniformly as $k\to0$. Neither condition is currently established for this Hamiltonian in the work or the inspected sources.

The most useful continuation is to exploit the explicit bounded momentum perturbation and seek a weighted resolvent or limiting-absorption estimate for the projected operator sector. A useful estimate must remain valid when frequency is of order $k^2$ and must control the omitted arbitrarily large operators. A scalar Green–Kubo estimate at $k=0$, a finite moment list, and absence of finite-support charges each fall short of that requirement.

The partial derivations are recorded with their arguments and computational checks; the target proposition is not being claimed solved. No independent full proof review has been performed.
