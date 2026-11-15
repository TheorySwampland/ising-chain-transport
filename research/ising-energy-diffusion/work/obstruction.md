# Obstruction route

Status: no counterexample found. The elementary current-conservation mechanism is absent at the specified longitudinal field, and an existing theorem excludes every additional conserved density of strictly finite support. Neither result controls quasilocal conservation or long-time current decay. The diffusion proposition remains unresolved by this route.

## Current identity

Write $\mathcal L A=i[H,A]$, $g=7/5$, and $h=1809/2000$. For the specified symmetric bond energy, define

$$
j_x=i[e_{x-1},e_x]
=g\bigl(Y_xZ_{x+1}-Z_{x-1}Y_x\bigr).
$$

Only adjacent bond energies fail to commute, so

$$
\mathcal L e_x=j_x-j_{x+1}.
$$

The calculation uses $[X,Z]=-2iY$, $[Z,X]=2iY$, and cancellation of the commutator between the identical onsite fields shared by $e_{x-1}$ and $e_x$. Consequently the extensive current, interpreted on a periodic ring or as a formal translation sum, is

$$
J=\sum_xj_x
=g\sum_x\bigl(Y_xZ_{x+1}-Z_xY_{x+1}\bigr).
$$

Let $H_0=\sum_x(Z_xZ_{x+1}+gX_x)$. Direct Pauli algebra gives

$$
[H_0,J]=0,
\qquad
\left[\sum_xZ_x,\frac Jg\right]
=2i\sum_x\bigl(Z_xX_{x+1}-X_xZ_{x+1}\bigr).
$$

For the first equality, the two contributions from $\sum_xX_x$ cancel between the $YZ$ and $ZY$ strings. The commutator with $\sum_xZ_xZ_{x+1}$ leaves opposite onsite $X$ terms and opposite $ZXZ$ terms, each cancelling after translation summation. Thus

$$
\boxed{\mathcal L J
=2gh\sum_x\bigl(X_xZ_{x+1}-Z_xX_{x+1}\bigr).}
$$

Different anchored Pauli strings are orthogonal in the infinite-temperature trace per unit length. Therefore, with $K(t)=\lim_{N\to\infty}N^{-1}\tau_N(\alpha_t(J_N)J_N)$,

$$
K(0)=2g^2=3.92,
\qquad
K''(0)=-8g^2h^2=-12.82812552.
$$

The second identity also follows from the anti-self-adjointness of $\mathcal L$ in the tracial inner product: $\langle\mathcal L^2J,J\rangle=-\|\mathcal LJ\|^2$. In normalized form,

$$
\frac{K(t)}{K(0)}=1-2h^2t^2+O(t^4).
$$

At $h=0$, $J$ itself is conserved. At the target $h\ne0$, its nonzero force rules out this particular conserved-current mechanism. It does not establish decay of $K(t)$.

## Conserved-density theorem

Chiba's [primary paper, arXiv:2307.16703v3, §III, Eqs. (9)–(11)](https://arxiv.org/html/2307.16703v3#S3), published as [Phys. Rev. B 109, 035123 (2024)](https://doi.org/10.1103/PhysRevB.109.035123), proves that when the Ising coupling and both fields are nonzero, any conserved operator expanded in Pauli strings of support at most half the periodic chain length is a linear combination of the Hamiltonian and identity. The result includes every translation momentum sector. Its Hamiltonian has an overall minus sign, which does not change the commutant. The target couplings satisfy its assumptions.

In particular, an additional translation-invariant conserved density with fixed finite support on the infinite chain would give such a conserved operator on every sufficiently large periodic ring, contradicting this theorem. This inference concerns formal additive charges modulo lattice differences. It does not classify conserved operators whose densities have unbounded support, or estimate how approximately conserved operators approach conservation as their support grows. Those are precisely the possibilities relevant to long-time transport that remain open here.

The primary theorem was used at the level of its stated assumptions and conclusion; no independent proof audit was performed.

## Exact finite-range calculation

The independently constructed calculation [local_charge.py](obstruction/local_charge.py) specializes the conservation equation to the target rational couplings. Its persisted output is [local_charge_result.json](obstruction/local_charge_result.json). This is a reproducible algebraic check and a potential starting point for approximate-conservation searches; its finite-range scope is already covered by the cited theorem.

Use anchored Pauli words: remove all identity factors before the first and after the last nonidentity factor. A word represents the formal sum of all its translates. Distinct anchored words give independent translation-sum coordinates, equivalently independent coordinates on any sufficiently large periodic ring. The identity and densities whose translation sums telescope to zero have thus been removed from the basis.

Let $V_r$ be the space of these words with support span at most $r$. Its dimension is

$$
n_r=3+9\sum_{\ell=2}^r4^{\ell-2}=3\,4^{r-1}.
$$

After multiplying the Hamiltonian by $2000$, its integer coefficients are $2000$ on $ZZ$, $2800$ on $X$, and $1809$ on $Z$. The linear map

$$
A_r:V_r\longrightarrow V_{r+1},
\qquad
A_rQ=\frac{[2000H,Q]}{2i}
$$

therefore has integer entries in the anchored-word basis. The code constructs each column from every overlapping onsite or bond interaction. Commuting terms are zero; anticommuting Pauli products contribute exactly twice their signed product. Translation-equivalent outputs are combined before linear algebra.

Sparse Gaussian elimination is performed modulo the prime $p=1000003$. The completed run gives:

| Maximum support $r$ | Domain dimension $n_r$ | Codomain dimension | Rank modulo $p$ | Nullity modulo $p$ |
| --- | ---: | ---: | ---: | ---: |
| 1 | 3 | 12 | 3 | 0 |
| 2 | 12 | 48 | 11 | 1 |
| 3 | 48 | 192 | 47 | 1 |
| 4 | 192 | 768 | 191 | 1 |
| 5 | 768 | 3072 | 767 | 1 |
| 6 | 3072 | 12288 | 3071 | 1 |

The mathematical inference from these ranks is exact. A rank-$s$ minor nonzero modulo $p$ is a nonzero integer minor, so $\operatorname{rank}_{\mathbb Q}A_r\ge\operatorname{rank}_{\mathbb F_p}A_r$. For $r\ge2$, the nonzero Hamiltonian vector is known to lie in the kernel, so the rational rank is at most $n_r-1$. Equality follows for every tested range. The rank over $\mathbb R$ or $\mathbb C$ equals the rational rank, so arbitrary real or complex coefficients do not enlarge the kernel. Thus, conditional only on faithful construction and execution of the displayed exact algorithm, the calculation excludes all additional translation-invariant additive conserved densities of support at most six.

The script directly checks the known Hamiltonian kernel and produces the displayed current force. A separate execution also confirmed that this current force vanishes when the longitudinal coefficient is set to zero. No floating-point rank threshold or small-singular-value inference enters the result. Pauli phases are represented by the exactly representable values $\pm1,\pm i$; elimination uses integer modular arithmetic. The support-six step took about 133 seconds on the available machine.

Run from the repository root:

```sh
uv run --no-project research/ising-energy-diffusion/work/obstruction/local_charge.py --max-range 6 --output research/ising-energy-diffusion/work/obstruction/local_charge_result.json
```

## Density convention

Changing from the symmetric density to the onsite-assigned density cannot change the requested scaling limit. Define

$$
q_x=Z_xZ_{x+1}+gX_x+hZ_x,
\qquad f_x=gX_x+hZ_x.
$$

Then $e_x=q_x+(f_{x+1}-f_x)/2$. In a momentum susceptibility Hilbert space, or first on a periodic ring with volume-normalized Hilbert–Schmidt norm, this gives

$$
\delta_k=e_k-q_k=\frac{e^{ik}-1}{2}f_k,
\qquad
\|\delta_k\|^2=(g^2+h^2)\sin^2(k/2).
$$

Pauli orthogonality also gives

$$
\|q_k\|^2=\chi,
\qquad
\|e_k\|^2=1+(g^2+h^2)\cos^2(k/2)\le\chi.
$$

Unitary evolution and Cauchy–Schwarz now imply, for every time $T$,

$$
\begin{aligned}
|S_e(k,T)-S_q(k,T)|
&\le (\|e_k\|+\|q_k\|)\|\delta_k\|\\
&\le2\sqrt{\chi(g^2+h^2)}\,|\sin(k/2)|.
\end{aligned}
$$

One obtains the first line by writing the difference of autocorrelations as $\langle\alpha_T(\delta_k),e_k\rangle+\langle\alpha_T(q_k),\delta_k\rangle$, with an equivalent ordering if the inner product is taken linear in its other slot. The bound passes to the thermodynamic limit at every fixed $k,T$ and is uniform in $T$. Substituting $k=\varepsilon\kappa$ and $T=t/\varepsilon^2$ proves that the two density conventions have the same hydrodynamic limit whenever either one has a limit. No assumption of diffusion or temporal decay was used.

## Symmetry and spectral limitation

Spatial reflection fixes $H$ and reverses $J$. Consequently the tracial overlap of $J$ with any reflection-even conserved operator vanishes. In particular $\tau_N(J_NF(H_N))=0$ for every function $F$ of the finite-ring Hamiltonian. The energy charge therefore supplies no nonzero Mazur bound for this current. This is a vanishing lower bound, not an upper bound on ballistic transport. Unknown reflection-odd quasilocal charges remain outside this argument.

Complex conjugation fixes $H$ and reverses $J$, because each current string contains one $Y$. The current autocorrelation has a nonnegative, symmetric temporal spectral measure; it is real and even in time. Temporal positive definiteness does not imply $K(t)\ge0$ at each time.

For example, the normalized functions

$$
\cos(2ht),\qquad
e^{-2h^2t^2},\qquad
p+(1-p)\cos\!\left(\frac{2ht}{\sqrt{1-p}}\right),\quad 0<p<1,
$$

are all positive definite, have value one at the origin, and have second derivative $-4h^2$ there. Their Abel-regularized time integrals tend respectively to zero, a finite positive number, and infinity. These are examples of spectral possibilities consistent with the two displayed current sum rules; they are not realizations of the target spin chain. They show exactly why those sum rules cannot determine the diffusion coefficient.

A numerically positive current correlation on a finite interval does not establish its sign on the remaining half-line. Likewise, monotone apparent convergence of a support-truncated transport estimate is not an order theorem comparing it with the untruncated Hamiltonian. Consequently neither observation alone provides a rigorous upper or lower bound on the desired $D$.

The route leaves the main dynamical obstruction intact: finite-range nonintegrability gives no quantitative estimate on the low-frequency current spectral weight, on slow operators of increasing support, or on the simultaneous small-momentum and long-time limit in the problem.
