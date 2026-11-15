# Optimized translation-charge family

Date: 2026-11-15. Status: exact finite-ring optimization and uniform exponential upper bounds on the resulting witnesses. This extends [the single-translation obstruction](translation-current-obstruction.md). It does not establish a nonzero thermodynamic invariant current weight.

## Result and normalization

On an $N$-site periodic ring, let $T$ translate site $x$ to $x+1$, let $\tau_N=2^{-N}\operatorname{Tr}$, and write

$$
j_N=\sum_x(Y_xZ_{x+1}-Z_xY_{x+1}),
\qquad \tau_N(j_N^2)=2N,
\qquad \chi=1+g^2+h^2.
$$

Optimize over the entire conserved family

$$
\mathcal W_{H,N}
=\{H_N f(T): f\text{ is real and odd on the momentum grid}\}.
$$

The susceptibility residual floor and normalized invariant fraction are, respectively,

$$
L_N=\frac1N\|\operatorname{Proj}_{\mathcal W_{H,N}}j_N\|_{\tau_N}^2,
\qquad w_{H,N}=\frac{L_N}{2}.
\tag{1}
$$

The factor of two matters: $L_N$ compares directly with $\|j-\delta a\|^2$, whereas $w_{H,N}$ is normalized by the current's squared norm two.

The exact optimization below gives

$$
\boxed{
L_N=\frac{16g^2}{\chi}\,S_N\,4^{-N}[1+o(1)],
\quad
S_N=\frac{N^2\varphi(N)}3+
\frac{2N}{3}\prod_{p\mid N}(1-p).
}
\tag{2}
$$

Thus all translation powers together improve a single sine witness only by a polynomial factor. The entire family remains exponentially weak. For prime $N$, there is an exact closed formula:

$$
\boxed{
L_N=
\frac{16g^2S_N4^{-N}}{\chi[1-N2^{1-N}]},
\qquad S_N=\frac{N(N-1)(N-2)}3.
}
\tag{3}
$$

The same qualitative conclusion holds after including every fixed degree of $H_N$, with arbitrary system-size-dependent coefficients. Unrestricted spectral functions of $H_N$ are not covered.

## Exact cycle trace

For any Pauli word $P$ and any $m$, contracting the trace along the cycles of $T^m$ gives

$$
|\tau_N(PT^m)|\le2^{\gcd(N,m)-N}.
\tag{4}
$$

Each cycle contributes the trace of its ordered Pauli product, which is either zero or twice a unit phase. This elementary identity determines both the current overlap and the Gram matrix.

Define $A_m=\tau_N(j_NH_NT^m)$. For $\gcd(N,m)=1$, let $r_m\in\{1,\ldots,N-1\}$ be the inverse of $m$ modulo $N$. Then

$$
\boxed{
A_m=
\begin{cases}
-igN(N-2r_m)2^{2-N},&\gcd(N,m)=1,\\
0,&\gcd(N,m)>1.
\end{cases}
}
\tag{5}
$$

In particular $A_0=0$. To prove (5), fix the current bond at sites $0,1$ and multiply its trace by $N$. Only the transverse $gX$ term can contribute. If the translation has multiple cycles, adjacent sites lie in different cycles, and one additional $X$ cannot make both cycle products scalar. For a single cycle, the $X$ terms at the two current endpoints cancel. Among the other sites, $r_m-1$ lie on one oriented arc between the endpoints and $N-r_m-1$ on the other. Their opposite Pauli phases give $N-2r_m$. The sign in (5) follows the stated translation convention.

There is also an exact Gram trace. Put $B_m=\tau_N(H_N^2T^m)$ and $c_m=\gcd(N,m)$, taking $c_0=N$. For $N\ge3$,

$$
\boxed{
B_m=N^2\,2^{c_m-N}
\left(\frac\chi{c_m}+\frac12\mathbf1_{\{c_m=2\}}\right).
}
\tag{6}
$$

Two onsite Pauli terms must lie in the same cycle; there are $N^2/c_m$ such ordered pairs for either $X$ or $Z$. Two Ising bonds have the same requirement unless $c_m=2$: in that case every bond meets both cycles, so all $N^2$ bond pairs contribute. Mixed term types have zero trace. This proves (6), including $B_0=N\chi$.

## Full family optimization

Let $k_\ell=2\pi\ell/N$, and let $\Pi_\ell$ project onto the eigenvalue $e^{ik_\ell}$ of $T$. Define

$$
a_\ell=\tau_N(j_NH_N\Pi_\ell)
=\frac1N\sum_m e^{-ik_\ell m}A_m,
\qquad
b_\ell=\tau_N(H_N^2\Pi_\ell)
=\frac1N\sum_m e^{-ik_\ell m}B_m.
\tag{7}
$$

The $a_\ell$ are real and odd under $\ell\mapsto-\ell$; the $b_\ell$ are real, nonnegative, and even. For $Q=H_Nf(T)$,

$$
\tau_N(j_NQ)=\sum_\ell a_\ell f(k_\ell),
\qquad
\tau_N(Q^2)=\sum_\ell b_\ell f(k_\ell)^2.
$$

Weighted Cauchy–Schwarz is attained by $f(k_\ell)=a_\ell/b_\ell$, which has the required oddness. Terms with $b_\ell=0$ contribute zero and may be omitted. Hence the entire family, not merely a selected set of translation powers, is exhausted by

$$
\boxed{L_N=\frac1N\sum_\ell\frac{a_\ell^2}{b_\ell}.}
\tag{8}
$$

Equivalently, use the real sine basis $S_m=(T^m-T^{-m})/(2i)$ for $1\le m<N/2$. Its rational Gram matrix and source vector are

$$
\Gamma_{mn}=\frac12(B_{m-n}-B_{m+n}),
\qquad v_m=\operatorname{Im}A_m,
\qquad L_N=\frac1N v^{\mathsf T}\Gamma^{+}v.
\tag{9}
$$

Here $\Gamma^+$ is the Moore–Penrose inverse, equal to the ordinary inverse when the Gram matrix is nonsingular. This is convenient for exact finite computations.

## Uniform asymptotic and prime formula

All $B_m$ in (6) are nonnegative. Consequently

$$
|b_\ell-\chi|\le\varepsilon_N,
\quad
\varepsilon_N=\frac1N\sum_{m=1}^{N-1}B_m
=N\sum_{c\mid N,\,c<N}\varphi(N/c)2^{c-N}
\left(\frac\chi c+\frac12\mathbf1_{\{c=2\}}\right).
\tag{10}
$$

Every proper divisor is at most $N/2$, so $\varepsilon_N=O(N^2 2^{-N/2})\to0$. This establishes uniform conditioning of the momentum-sector denominators; it prevents an exponentially small Gram direction from defeating the source estimate.

The inverse map permutes the reduced residue classes, and Parseval applied to (5) gives

$$
\sum_\ell a_\ell^2
=\frac1N\sum_m|A_m|^2
=16g^2N4^{-N}
\sum_{\substack{1\le r<N\\(r,N)=1}}(N-2r)^2.
$$

The final sum is $S_N$ in (2). Its formula follows by Möbius inclusion-exclusion applied to $\sum_{r=1}^{N-1}(N-2r)^2=N(N-1)(N-2)/3$. Thus, whenever $\varepsilon_N<\chi$,

$$
\boxed{
\frac{16g^2S_N4^{-N}}{\chi+\varepsilon_N}
\le L_N\le
\frac{16g^2S_N4^{-N}}{\chi-\varepsilon_N}.
}
\tag{11}
$$

This proves (2), with a concrete finite-$N$ error bound. In particular $S_N=N^2\varphi(N)[1+O(1/N)]/3$, so the arithmetic factor changes only the polynomial prefactor.

For prime $N$, every nonzero translation is a single cycle, and (6) gives $B_m=N^2\chi2^{1-N}$ for all $m\ne0$. Therefore

$$
b_\ell=\chi(1-N2^{1-N})\qquad(\ell\ne0).
$$

The zero-momentum source $a_0$ vanishes, proving (3). On prime rings, the gain over the single $H\sin P$ witness is exactly

$$
\frac{L_N}{L_N^{\rm single}}
=\frac{S_N}{2(N-2)^2}
=\frac{N(N-1)}{6(N-2)}\sim\frac N6.
\tag{12}
$$

The single-witness susceptibility floor itself is asymptotic to $32g^2(N-2)^2 4^{-N}/\chi$; its normalized invariant fraction is half this value.

## Consequence for finite support

Every member of the family is conserved. Thus any periodized residual satisfies

$$
\frac1N\tau_N((j_N-\delta a_N)^\dagger(j_N-\delta a_N))\ge L_N.
$$

For a primitive of support at most $R$, use $N=2R+1$ and the periodization isometry proved in [the basic obstruction](translation-current-obstruction.md). The resulting infinite-chain bound is

$$
\|j-\delta a\|^2\ge L_{2R+1}
\sim\frac{4g^2}{\chi}S_{2R+1}16^{-R}.
\tag{13}
$$

It improves the polynomial factor in the basic floor while leaving exponential decay in support. It neither gives a nonzero limiting residual nor determines the global primitive-norm/residual tradeoff. In particular it is compatible with the critical approximate-corrector families needed for a finite positive Abel response.

## Every fixed energy degree remains weak

The exponential weakness is not restricted to one power of $H$. Fix a degree $D$, independent of $N$, set $X_N=H_N/\sqrt N$, and consider the larger conserved space

$$
\mathcal W_{D,N}
=\operatorname{span}\{X_N^rS_m:0\le r\le D,\ 1\le m<N/2\}.
$$

Its coefficients may depend on $N$ without restriction. For all sufficiently large $N$,

$$
\boxed{
\frac1N\|\operatorname{Proj}_{\mathcal W_{D,N}}j_N\|_{\tau_N}^2
\le C_D N^{D+1}2^{-4N/3}.
}
\tag{14}
$$

Here is an explicit derivation, including the moment conditioning needed to justify optimization over arbitrary coefficients.

First expand a fixed moment of $H_N$ into local Pauli terms. Draw an overlap graph on their supports. The product trace factors over disjoint support components, and a singleton component has zero trace. A term with $k$ factors therefore has at most $\lfloor k/2\rfloor$ contributing spatial components. Each fixed connected component has only $O_k(1)$ relative placements once one anchor is chosen, so configurations with $q$ components number $O_k(N^q)$.

For $k=2r$, the leading configurations have $r$ components, each containing two identical Pauli terms. Their anchors are mutually separated, so their factors commute and each pair contributes the variance $\chi$. There are $(2r-1)!!$ pairings. Overlapping pair components or larger connected components lose at least one power of $N$. Consequently

$$
\tau_N(X_N^{2r})=(2r-1)!!\chi^r+O_r(N^{-1}),
\qquad
\tau_N(X_N^{2r+1})=O_r(N^{-1/2}).
\tag{15}
$$

Thus the fixed $(D+1)\times(D+1)$ moment matrix $M_N(r,s)=\tau_N(X_N^{r+s})$ converges to the moment Gram matrix of a centered Gaussian of variance $\chi$. This limiting matrix is strictly positive: a nonzero polynomial of degree at most $D$ has positive squared Gaussian integral. Hence its smallest eigenvalue has a positive lower bound depending only on $D$.

Next, the sine-product identity gives the witness Gram matrix

$$
G_N=\frac12M_N\otimes I+E_N.
$$

Every entry of $E_N$ contains a nontrivial translation $T^{m-n}$ or $T^{m+n}$. With $\Lambda=1+|g|+|h|$, the coefficient absolute sum in $X_N^k$ is at most $\Lambda^kN^{k/2}$. Equation (4) therefore bounds each such entry by $C_DN^D2^{-N/2}$. There are $O_D(N)$ rows, so

$$
\|E_N\|\le C_DN^{D+1}2^{-N/2}\to0,
\qquad \|G_N^{-1}\|=O_D(1).
\tag{16}
$$

Finally, the source overlaps obey

$$
|\tau_N(j_NX_N^rS_m)|
\le2\Lambda^rN^{1+r/2}2^{\gcd(N,m)-N}.
\tag{17}
$$

Canonical sine labels exclude translation order two. At most one such label has order three; all others have order at least four. Therefore

$$
\sum_{1\le m<N/2}2^{2\gcd(N,m)-2N}
\le2^{-4N/3}+N2^{-3N/2}
\le C2^{-4N/3}.
$$

Summing the squares of (17), using (16), and dividing the projection norm by $N$ proves (14). The Gram argument is essential: small overlaps alone would not have excluded a badly conditioned linear combination. No such loophole remains at fixed degree.

## Unrestricted spectral functions

A subsequent [quantitative Hermite estimate](growing-energy-degree.md) extends the exclusion to $D(N)\le c\log N$ for every $c<0.1001278766$, with explicit finite-size conditions and uniform exponential suppression of the optimized witness. The following limitation still applies to arbitrary spectral resolution.

The preceding proof is not uniform in $D$. Growing polynomial degree or arbitrary spectral resolution can evade both the finite-moment conditioning and the fixed-degree coefficient estimates. For illustration, suppose every energy at momentum $q\ne0,\pi$ has only its reflection pair $\pm q$, and the energy eigenstates at the reflection-invariant momenta are nondegenerate. Assigning

$$
f_N(E)=\frac{\langle E,q|j_N|E,q\rangle}{\sin q}
$$

makes $f_N(H_N)\sin P$ reproduce the reflection-odd energy-diagonal current. Polynomial interpolation realizes these assignments on a finite spectrum, potentially at exponentially large degree. The stated nondegeneracy pattern is only an illustrative additional assumption, not a fact proved for this chain. With more degeneracies, the full joint algebra of $H_N$ and $T$ gives the corresponding conditional conserved projection.

Accordingly, unrestricted $f(H_N)\sin P$ can encode the unresolved finite-ring current-diagonal problem. Neither (2) nor (14) bounds that unrestricted family. Even its finite-volume conserved projection would require separate control of the volume/long-time interchange and near-zero spectral accumulation before determining the infinite-chain invariant weight.

## Retained calculation

[translation_charge_family.py](translation_charge_family.py) evaluates cycle traces with rational Pauli phases, checks (5) and (6) for every translation power at $N=5,8,11,16$, and solves the complete sine-family Gram problem exactly. It also checks the prime closed formula and the enclosures (11) whenever their denominator condition holds. The [retained exact data](translation-charge-family-check.json) give:

| $N$ | Optimized susceptibility floor $L_N$ | Gain over one sine |
| ---: | ---: | ---: |
| 5 | $0.2358075000$ | $1.111111$ |
| 8 | $0.01135967718$ | $1.147236$ |
| 11 | $0.0006601533387$ | $2.037037$ |
| 16 | $0.000001304604868$ | $1.721013$ |

These finite examples check the exact formulas; the asymptotic and fixed-degree conclusions are the uniform arguments above.

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/translation_charge_family.py --output research/ising-energy-diffusion/work/translation-charge-family-check.json
```
