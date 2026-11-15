# Transport criterion from resonance theory

Research date: 2026-11-15. The entry was reread in full for this batch. This note examines a narrower issue than [the first literature note](literature.md): how to control the momentum-dependent bath generator after a scalar current response at zero momentum has been established. No diffusion theorem for the target chain is claimed.

## Finding

Three distinctions matter.

* Abstract weak-coupling and resonance theorems do allow a perturbation acting inside the continuous spectrum. Their hypotheses control that action; boundedness of the perturbation alone is insufficient.
* A bound on scalar multitime amplitudes with repeated bath-perturbation insertions can suffice without a uniform operator-norm bound on the entire bath resolvent. A precise criterion and proof appear below.
* Ordinary finite-range Lindblad noise cannot preserve both the exact energy of this chain and its tracial state unless every local jump is trivial. A direct proof appears below.

## Resonance theorem

[Cattaneo, Graf, and Hunziker, *A general resonance theory based on Mourre's inequality*](https://arxiv.org/abs/math-ph/0507063), Condition 1.1 and Theorem 1.2, treats $H_k=H_0+kV$ near a simple embedded eigenvalue. Its hypotheses include a Mourre estimate with compact remainder, a conjugate operator preserving the Hamiltonian domain, sufficiently many relatively bounded commutators with both $H_0$ and $V$, and a positive Fermi-golden-rule width. The result is a spectrally localized survival amplitude with resonance energy

$$
\lambda_k=\lambda_0+k\langle\phi,V\phi\rangle+k^2F(\lambda_0+i0,0)+o(k^2)
$$

and controlled quasi-exponential decay. Theorem 1.5 supplies perturbation-stable weighted boundary resolvents. These are stronger hypotheses than a finite scalar current response; no suitable conjugate operator has been constructed for this chain.

The prospective application is to the energy vector at momentum zero, with momentum playing the role of coupling. If the first-order drift and real second-order shift vanish by the relevant symmetries, the decay width gives a diffusion rate on times $t/k^2$. This is a proposed application, not a verified invocation: simplicity of the full invariant space, the Mourre estimate, commutator regularity, and adaptation from linear to analytic momentum dependence all remain to be established.

The separated-energy-product Weyl sequence discussed in the memory route rules out the proposed full-bath resolvent bound when its weight must factorize the momentum perturbation. It does **not** by itself refute the Mourre hypotheses. Ordinary absolutely continuous spectra also admit Weyl sequences, and the resonance theorem controls the perturbation through commutators rather than the excluded factorization. A claim that every resonance approach fails would therefore exceed the evidence.

[Soffer and Weinstein, *Time Dependent Resonance Theory*](https://arxiv.org/abs/chao-dyn/9804033), §2, permits certain threshold cases, but still assumes weighted continuum local decay, with exponent $r>2$ in its stated estimate, and weighted localization bounds for the perturbation. It does not convert arbitrary bounded perturbations into stable resonances. Whether an appropriate current-accessible decay estimate survives the energy-product continuum here is unresolved.

## Weak-coupling mechanism

[Davies, *Markovian master equations. III*](https://www.numdam.org/item/AIHPB_1975__11_3_265_0/), Theorems 2.1–2.2 and Eqs. (2.23)–(2.27), bounds projected multitime products with arbitrarily many perturbation insertions by products of an integrable function of time gaps. The resulting Dyson terms sum geometrically, and the reduced Volterra evolution approaches an exponential. This supplies a useful template for the missing estimate rather than a ready-made theorem for the chain.

The following criterion is a direct adaptation at the scalar-resolvent level, with its own complete argument. It keeps the bath perturbation and permits analytic momentum dependence beyond a linear term.

### Hypothesis

Let $A_0$ be self-adjoint on a Hilbert space $\mathcal H_b$, and let

$$
A_k=A_0+kV_k,\qquad |k|<k_0,
$$

where $V_k$ is bounded and self-adjoint, with $\sup_{|k|<k_0}\|V_k\|<\infty$. The operators $A_k$ then have the common domain $D(A_0)$. Set $U(t)=e^{itA_0}$.

Choose finitely many vectors $u_1,\ldots,u_d$ and write

$$
j_k=\sum_{a=1}^d c_a(k)u_a,
$$

where each coefficient is continuous at zero. Suppose $\chi_k>0$ is also continuous at zero. The finite-span hypothesis controls changes of the current endpoint; norm convergence of $j_k$ alone would be inadequate near a singular resolvent.

Assume constants $C<\infty$ and $R<\infty$ exist such that for every $n\geq0$, every $a,b$, and every $|k|<k_0$,

$$
\int_{[0,\infty)^{n+1}}
\left|
\left\langle u_a,
U(t_0)V_kU(t_1)\cdots V_kU(t_n)u_b
\right\rangle
\right|\,dt_0\cdots dt_n
\leq C R^n.
\tag{MT}
$$

There are $n$ insertions of $V_k$ in this expression. For $n=0$ it means absolute integrability of every endpoint correlation. The estimate must hold uniformly for the actual family $V_k$; proving it only for $V_0$ does not address terms such as $kV_1$ inside $V_k$.

### Conclusion

For $\Re z>0$, define

$$
M_k(z)=\frac{1}{\chi_k}
\langle j_k,(z-iA_k)^{-1}j_k\rangle.
$$

Then (MT) implies the joint limit

$$
\lim_{\substack{k\to0,\ z\to0\\\Re z>0}}M_k(z)
=\frac{1}{\chi_0}\int_0^\infty
\langle j_0,U(t)j_0\rangle\,dt=:D_*.
\tag{1}
$$

The limit is finite. The additional assertion $D_*\in(0,\infty)$ must be proved separately; absolute integrability alone does not exclude $D_*=0$. When this is the projected memory response of the exact chain, the established memory-kernel reduction can then supply the requested scaling limit.

### Proof

The bounded-perturbation Dyson series for $e^{itA_k}$ converges for each finite $t$. Taking its endpoint matrix element and Laplace transform, and changing from ordered insertion times to the nonnegative time gaps, gives the $n$th coefficient

$$
I_{ab,n}(z,k)=
\int_{[0,\infty)^{n+1}}e^{-z(t_0+\cdots+t_n)}
\langle u_a,U(t_0)V_kU(t_1)\cdots V_kU(t_n)u_b\rangle\,d\mathbf t.
$$

For every $\Re z\geq0$, assumption (MT) gives $|I_{ab,n}(z,k)|\leq CR^n$. Hence, for $|k|R<1$, the integrated absolute values of the Dyson series are summable. Fubini's theorem justifies the Laplace transform term by term and yields

$$
\langle u_a,(z-iA_k)^{-1}u_b\rangle
=\sum_{n=0}^{\infty}(ik)^n I_{ab,n}(z,k),\qquad \Re z>0.
$$

The zeroth term is independent of $k$. Consequently,

$$
\left|
\langle u_a,(z-iA_k)^{-1}u_b\rangle
-\langle u_a,(z-iA_0)^{-1}u_b\rangle
\right|
\leq C\frac{|k|R}{1-|k|R},
\tag{2}
$$

uniformly in the whole right half-plane. Expanding both current endpoints gives the same bound multiplied by $\|c(k)\|_1^2$. Their zeroth-order coefficient change is bounded by

$$
C\|c(k)-c(0)\|_1\bigl(\|c(k)\|_1+\|c(0)\|_1\bigr).
$$

This tends to zero. Finally, the $n=0$ part of (MT) and dominated convergence show that $I_{ab,0}(z)\to I_{ab,0}(0)$ as $z\to0$ from the right half-plane. Continuity and positivity of $\chi_k$ finish the proof of (1).

### Application boundary

The criterion only controls vectors reachable from the current endpoints through the perturbation. It does not require an operator-norm limiting absorption principle on the entire bath, so the full-bath factorization obstruction does not logically rule it out.

It is nevertheless a strong unproved hypothesis. In the reflection-symmetric model, a single odd momentum-derivative insertion may vanish by parity. Two insertions can reach the even energy-product sector. Slow propagation in that intermediate sector may destroy the absolute integrability in (MT), even when the final scalar response has a limit after cancellations or resummation. Testing the first nonvanishing insertion is therefore more informative than assuming all of (MT) from the two-point current correlator.

The [Gaussian-current counterexample](gaussian-current-counterexample.md) makes this distinction explicit. With $A_0=x\sigma_z$, $V=\sigma_x$, Gaussian spectral density, and current in the first component, the two-insertion amplitude is

$$
\langle j,U(t_0)V U(t_1)V U(t_2)j\rangle
=\exp[-(t_0-t_1+t_2)^2/4].
$$

Its integral over the positive orthant diverges along the ridge $t_1=t_0+t_2$, even though the unperturbed current correlation is Gaussian. Thus (MT) excludes a concrete failure mechanism that scalar current decay misses.

Before applying the criterion, the momentum-dependent energy projection must be put into a fixed Hilbert space and a fixed bath projection. The resulting $V_k$ and current endpoints must satisfy the stated hypotheses. Finite-dimensional rotations of the local energy vector are a natural way to do this, but none of these bookkeeping steps substitutes for the all-orders estimate (MT).

## Conserving-noise obstruction

Here is a direct argument for the target Hamiltonian. It is independent of the literature search and uses a finite-volume formulation to avoid treating the formal infinite Hamiltonian as a bounded observable.

Consider a sufficiently large periodic chain, with Hamiltonian $H_N$, normalized trace $\tau_N$, and Heisenberg Lindblad generator

$$
\mathcal G_N(A)=i[K_N,A]+
\sum_a\left(L_a^\dagger A L_a
-\frac12\{L_a^\dagger L_a,A\}\right).
$$

Assume exact energy conservation $\mathcal G_N(H_N)=0$ and stationarity of the tracial state, $\tau_N(\mathcal G_N(A))=0$ for all $A$. Each jump is assumed supported on a proper interval with at least two exterior sites. A translation-invariant finite-range noise with a local energy continuity equation has such a periodic formulation for all sufficiently large $N$.

### Fixed-point identity

For self-adjoint $H_N$, direct expansion gives

$$
\mathcal G_N(H_N^2)-\mathcal G_N(H_N)H_N-H_N\mathcal G_N(H_N)
=\sum_a[L_a,H_N]^\dagger[L_a,H_N].
$$

The Hamiltonian part cancels by the Leibniz rule. Taking $\tau_N$, energy conservation and stationarity make the left-hand side zero. Every term on the right is nonnegative, and the trace is faithful. Therefore

$$
[L_a,H_N]=0\quad\text{for every jump }a.
\tag{3}
$$

This conclusion concerns conservation of the operator $H_N$, not merely conservation of its expectation in one chosen state.

### Boundary argument

Let an operator $A$ be supported on sites $1,\ldots,r$, and suppose $[H_N,A]=0$, where $g\ne0$. The only term in this commutator containing $Z_0$ is

$$
Z_0[Z_1,A].
$$

Taking the coefficient of $Z_0$ in the exterior Pauli expansion gives $[Z_1,A]=0$. Hence

$$
A=I_1\otimes A_0+Z_1\otimes A_z.
$$

All Hamiltonian commutators except that with $gX_1$ have only $I_1$ or $Z_1$ at the first site. The $Y_1$ coefficient is therefore exactly $-2igA_z$, so $A_z=0$. The operator acts trivially on site 1. Repeating the same argument at the next site shows that $A$ is scalar.

Combining this with (3), every local jump is scalar and its dissipator vanishes. Thus **there is no nontrivial finite-range local-jump Lindblad regularization that exactly conserves this Hamiltonian and preserves the infinite-temperature trace under the stated periodic assumptions**. The argument only needs $g\ne0$ and the nonzero $ZZ$ bond; it does not need a conjecture about nonintegrability or quasilocal conserved charges.

### Scope

Nonlocal jumps, noise that changes the target energy, and noise without a stationary tracial state are outside this conclusion. A global jump proportional to $H_N$, for example, conserves energy and generates stochastic time changes, but it is not a sum of independent finite-range jumps and provides no generic coercivity at zero Liouvillian frequency. Approximate conservation is another possible regularization, with an additional error problem.

Even setting the local-jump obstruction aside, a fixed-noise diffusion theorem plus $D_\nu\to D$ does not exchange the zero-noise and hydrodynamic limits. In the favorable bounded-generator setting, Duhamel gives the comparison scale

$$
\|e^{(iA-\nu B)T}-e^{iAT}\|\leq\nu T\|B\|
$$

when $B\geq0$ is bounded. At $T=t/\varepsilon^2$, this only tends to zero if $\nu/\varepsilon^2\to0$. A noisy mixing estimate may require the opposite regime $\nu T\gg1$. Uniform estimates bridging those regimes would be the substantive new input; an iterated-limit argument alone supplies none.

## Hydrodynamic projection boundary

[Ampelogiannis and Doyon, *Long-time dynamics in quantum spin lattices*](https://arxiv.org/abs/2112.12747), establishes hydrodynamic projection at the Euler scale, including oscillatory extensions. This does not provide the diffusive rate or the multitime estimates above. An Euler-scale projection can remain true while the next scale is diffusive, superdiffusive, or slower.

[De Roeck and Kupiainen, *Diffusion for a quantum particle coupled to phonons in $d\geq3$*](https://arxiv.org/abs/1107.4832), is a genuinely Hamiltonian diffusion theorem, with randomness entering through the initial thermal boson state. Its weak coupling, explicitly controlled reservoir correlations, and recollision analysis illustrate what supplies the multitime information in a successful model. None of those controls has been established for the internal bath of the fixed one-dimensional spin chain.

## Continuation

The most concrete remaining test is the first nonzero multitime amplitude with momentum-derivative insertions. Determine whether it is integrable, has a cancellation, or requires a larger slow subspace. If absolute bounds fail, a refined theorem would have to retain or resum the energy-product continuum instead of declaring it a uniformly mixing bath. The resonance route remains conditional and distinct from the factorization route already excluded.
