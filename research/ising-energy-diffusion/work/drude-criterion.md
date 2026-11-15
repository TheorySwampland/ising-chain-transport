# Current Drude criterion

Research date: 2026-11-15. The focused search below found no applicable theorem beyond finite-support charge exclusion. The useful replacement is a current-specific spectral criterion: bound the current's projection onto the full invariant subspace directly.

## Source scope

This was a bounded search for the exact mixed-field Ising model combined with quasilocal or pseudolocal charge exclusion, zero Drude weight, and quantitative mixing. It was not an exhaustive absence theorem.

| Primary source | Established scope | Missing step for this task |
| --- | --- | --- |
| [Chiba, arXiv:2307.16703v2](https://arxiv.org/html/2307.16703v2), main theorem and §V.1 | Exclusion of nontrivial conserved sums of bounded-support densities when all three couplings are nonzero | An infinite tail has no maximal support to which the finite-support proof applies; quasilocal exclusion is not established |
| [Hokkyo, arXiv:2501.18400v3](https://arxiv.org/html/2501.18400v3), §II and conclusion | Algorithmic finite-local conservation tests under bond-injectivity assumptions | The corrected v3 explicitly places Ising-type bonds outside this assumption and identifies extension to quasilocal quantities as further work |
| [Doyon, arXiv:1512.03713v3](https://arxiv.org/html/1512.03713v3), Definition 6.3 and Theorems 6.2, 6.6 | Conditional thermalization within the pseudolocal-state framework | Absence of additional conserved pseudolocal charges is an assumption; the dynamical result also assumes long-time susceptibility limits and uniform clustering |

No quantitative closed-chain current-mixing or cluster-scattering theorem applicable to the fixed target was located in this search. Results for engineered Lindbladian evolution or finite-size decoherence diagnostics do not supply that estimate.

The relevant classes must remain distinct:

* A finite-support charge density is a local operator whose translated sum is conserved. This is the class covered by the existing exclusion theorem.
* An exponentially quasilocal density has a convergent decomposition into increasing-support pieces with a specified exponential decay norm. Excluding all finite-support densities does not exclude this class.
* The susceptibility Hilbert space is the completion of local densities in the spatially summed covariance norm, modulo null vectors. Its invariant vectors need not admit an exponentially decaying density decomposition, or even a bounded quasilocal-operator representative.
* The current Drude contribution depends on the current's projection onto this last, full invariant subspace. Reflection makes its overlap with energy zero; it does not establish orthogonality to every other invariant vector.

## Spectral formulation

Use the susceptibility Hilbert space and its self-adjoint Liouvillian $L=[H,\cdot]$, so that time evolution is $e^{itL}$. Let $j$ denote the total-current density class and let $P_0$ be the spectral projection of $L$ at zero. The normalized current spectral measure is

$$
\mu_j(B)=\frac{\langle j,\mathbf1_B(L)j\rangle}{\|j\|^2},
\qquad \mu_j(\mathbb R)=1.
$$

The exact invariant fraction is

$$
w_0:=\mu_j(\{0\})=\frac{\|P_0j\|^2}{\|j\|^2}.
$$

By the mean ergodic theorem, this is also the long-time Cesàro average of the normalized current correlation. With the present current convention,

$$
\|j\|^2=2g^2=\frac{98}{25},\qquad
W_0:=\frac{\|P_0j\|^2}{\chi}=\frac{2g^2}{\chi}w_0.
$$

Here $W_0$ includes no conventional factor of $\pi$ or inverse temperature. It is the invariant-current norm divided by susceptibility, not the diffusion coefficient.

## Necessity for the target

The specified diffusion limit itself implies $P_0j=0$. The following argument uses temporal spectral positivity and the common momentum Hilbert space; it assumes neither a Green–Kubo identification nor an interchange of spatial moments and hydrodynamic limits.

Use the fixed asymmetric energy vector

$$
q=|ZZ\rangle+g|X\rangle+h|Z\rangle,\qquad \|q\|^2=\chi,
$$

and the common self-adjoint generators $L_k$. The uniform-in-time density-gauge bound in [memory-kernel.md](memory-kernel.md) transfers the target limit from the prescribed symmetric density to $q$. Therefore, taking $k\downarrow0$ and setting

$$
F_k(t)=\frac1\chi\langle q,e^{itL_k/k^2}q\rangle,
$$

the target gives $F_k(t)\to e^{-Dt}$ for every $t>0$. Each $F_k$ is a characteristic function of a probability measure by the spectral theorem, and $F_k(-t)=\overline{F_k(t)}$. Hence it converges for every real $t$ to $e^{-D|t|}$. Lévy's continuity theorem implies convergence uniformly on compact time intervals.

Consider the intermediate, ballistic time scale

$$
\psi_k(s)=e^{isL_k/k}q.
$$

Unitarity gives

$$
\|\psi_k(s)-q\|^2
=2\chi\bigl[1-\Re F_k(ks)\bigr].
$$

Compact-uniform convergence of $F_k$ and continuity of $e^{-D|t|}$ at zero imply $\psi_k(s)\to q$ strongly, uniformly for $s$ in every compact interval.

Write the bounded analytic perturbation as

$$
L_k=L_0+kV^{\rm full}_1+O(k^2),\qquad
V^{\rm full}_1=\left.\partial_k L_k\right|_{k=0}.
$$

The remainder is in operator norm, and the domains of $L_k$ and $L_0$ coincide. The superscript distinguishes the full derivative from its bath compression used elsewhere. For any $v\in\ker L_0$, the integrated weak evolution equation is

$$
\langle v,\psi_k(s)-q\rangle
=i\int_0^s\left\langle\frac{L_k}{k}v,\psi_k(u)\right\rangle\,du.
$$

Since $L_0v=0$, one has $(L_k/k)v\to V^{\rm full}_1v$. The strong uniform limit of $\psi_k$ now gives

$$
0=is\langle V^{\rm full}_1v,q\rangle
=is\langle v,V^{\rm full}_1q\rangle.
$$

This holds for all invariant $v$ and any fixed nonzero $s$, so $P_0V^{\rm full}_1q=0$.

For the actual chain, the exact identity

$$
L_kq=2ig(e^{-ik}-1)|ZY\rangle
$$

gives $V^{\rm full}_1q=2g|ZY\rangle=-j^{(q)}$. The two current gauges satisfy

$$
j^{(q)}-j=iL_0a,\qquad a=(gX+hZ)/2.
$$

Because $P_0L_0a=0$, their invariant projections coincide. We have proved the necessary condition

$$
\boxed{\text{specified diffusion limit}\quad\Longrightarrow\quad
P_0j=0\quad\Longrightarrow\quad w_0=W_0=0.}
$$

This necessity result does not make the converse valid. It does show that the certified upper bounds below address a genuine necessary condition of the exact target, without adding a Green–Kubo premise.

The subsequent [Euler-limit theorem](euler-limit.md) strengthens the interpretation: the Euler profile always exists and is the spectral measure of $P_0(\partial_kL_k)P_0$ in the energy vector. Its velocity variance is exactly $W_0$, and it is a point mass at zero precisely when $w_0=0$. That note also gives a finite-parameter memory inequality and a shorter variational proof of the necessity above. The effective invariant-space operator is not evaluated for the chain.

## Exact finite-prefix bound

For any polynomial $q$ satisfying $q(0)=1$,

$$
w_0\leq\int |q(\omega)|^2\,d\mu_j(\omega).
\tag{1}
$$

Let $p_0,\ldots,p_N$ be orthonormal polynomials for $\mu_j$, and set

$$
K_N(0,0)=\sum_{n=0}^N|p_n(0)|^2.
$$

Writing $q=\sum_{n=0}^N a_np_n$, the constraint becomes $\sum_n a_np_n(0)=1$. Cauchy–Schwarz therefore gives $\sum_n|a_n|^2\geq1/K_N(0,0)$, with equality for

$$
q_N(\omega)=\frac{\sum_{n=0}^N\overline{p_n(0)}p_n(\omega)}{K_N(0,0)}.
$$

Thus the best bound from polynomials of degree at most $N$ is

$$
w_0\leq\frac{1}{K_N(0,0)}.
\tag{2}
$$

This finite-degree inequality needs neither an assumed spectral density nor a tail completion of the Lanczos sequence.

For the even current spectral measure, the Lanczos recurrence has zero diagonal:

$$
\omega p_n(\omega)=b_{n+1}p_{n+1}(\omega)+b_np_{n-1}(\omega),
\qquad p_0=1.
$$

At zero frequency,

$$
p_{2m+1}(0)=0,\qquad
p_{2m}(0)^2=\prod_{r=1}^m\frac{b_{2r-1}^2}{b_{2r}^2}.
$$

Consequently,

$$
\boxed{
w_0\leq\left[1+\sum_{m=1}^{M}
\prod_{r=1}^{m}\frac{b_{2r-1}^2}{b_{2r}^2}\right]^{-1}.}
\tag{3}
$$

The numbers $b_n^2$ are the exact rational values in [current-moment.json](current-moment.json). No new moments are required to evaluate (3).

## Computation

[drude_criterion.py](drude_criterion.py) computes (3) with rational arithmetic and saves [drude-criterion.json](drude-criterion.json). The data includes the input SHA-256, all exact bounds, and the optimal residual polynomial. Decimal entries are display approximations to the rational bounds.

| Available Lanczos coefficient count | Upper bound on $w_0$ | Upper bound on $W_0$ |
| --- | --- | --- |
| 8 | 0.5336834628721486 | 0.5537248779889478 |
| 16 | 0.4523266465312720 | 0.4693128691186010 |
| 24 | 0.4103588826439261 | 0.4257690897911972 |
| 28 | 0.3946732408787138 | 0.4094944051197306 |

The script independently constructs the monic orthogonal polynomials using $P_{n+1}=\omega P_n-b_n^2P_{n-1}$, reconstructs $q_{28}$, and evaluates its squared norm against the saved moments through order 56. That norm agrees exactly with (3), $q_{28}(0)=1$, and all polynomial least-squares normal equations vanish exactly. These checks passed.

Reproduce with:

```sh
uv run research/ising-energy-diffusion/work/drude_criterion.py
```

The finite bound still permits a substantial zero-frequency atom. Its decrease with prefix length is guaranteed by the variational construction and is not evidence that the infinite limit is zero.

## Corrector route

For any $a\in D(L)$,

$$
P_0(j-La)=P_0j,
\qquad
\|P_0j\|^2\leq\|j-La\|^2.
\tag{4}
$$

The polynomial construction is a special case: write $q_N(\omega)=1-\omega a_N(\omega)$, so that $q_N(L)j=j-La_N(L)j$. Minimizing over all local correctors at a given support can improve on a Krylov-polynomial ansatz, provided the residual includes every term outside the trial support. With a Hermitian physical corrector $a_{\rm phys}=-i\,a_N(L)j$, the same residual is $j-i[H,a_{\rm phys}]$.

The companion [local-corrector note](local-current-corrector.md) and [larger-support data](local-current-corrector-large.json) implement this larger trial space. At support ten they certify $w_0\leq0.2655927718460583$ and $W_0\leq0.2755665772248907$ using the full support-eleven residual, improving the present 28-coefficient polynomial bound. These are bounds from different trial spaces; neither establishes convergence to zero. The [saved-primitive certificate](current-primitive-certificate.json) records the exact rational bound for the stored dyadic corrector.

Two sufficient routes to zero Drude contribution are therefore:

* Prove that the series in the denominator of (3) diverges.
* Construct any domain sequence $a_n$ for which $\|j-La_n\|\to0$.

Neither route requires classifying every conserved vector. The finite-prefix bound alone proves neither condition. In particular, excluding exponentially quasilocal conserved charges would not automatically settle invariants in the full susceptibility completion.

Finally, **zero spectral weight at zero frequency does not imply a finite positive diffusion coefficient or the heat-kernel scaling limit**. The continuous spectral measure can still have unsuitable behavior near zero, and the momentum-dependent bath perturbation remains an additional issue even after scalar current transport is controlled.
