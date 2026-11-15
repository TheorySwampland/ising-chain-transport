# Growing energy degree in translation witnesses

Date: 2026-11-15. Status: quantitative theorem. The polynomial degree may grow proportionally to $\log N$ while the optimized conserved-current witness remains exponentially small. The proof uses explicit weighted cluster counts and normalized Hermite polynomials; it does not assume a central-limit theorem uniformly in degree.

## Result

Use the periodic Hamiltonian and normalized current from [the translation-family note](translation-charge-family.md), and put

$$
Y_N=\frac{H_N}{\sqrt{N\chi}},\qquad
S_m=\frac{T^m-T^{-m}}{2i},\qquad
\mathcal W_{D,N}=\operatorname{span}\{Y_N^rS_m:0\le r\le D,\ 1\le m<N/2\}.
$$

The optimized susceptibility witness is

$$
L_{D,N}=\frac1N\|\operatorname{Proj}_{\mathcal W_{D,N}}j_N\|_{\tau_N}^2.
$$

All coefficients in this space may depend arbitrarily on $N$. Define the fixed constants

$$
\begin{gathered}
\Lambda=1+|g|+|h|,\quad \Omega=3+2(|g|+|h|),\quad
a=\frac\Omega\Lambda,\quad
\beta=\frac{4\Lambda\Omega}{\chi},\\
\rho=\frac{\chi+2}{\chi},\qquad
\gamma=\frac{\Lambda^2}{\chi},\qquad
K=2e\beta\exp\!\left(\frac1{2\beta}\right).
\end{gathered}
\tag{1}
$$

For the target chain,

$$
a=\frac{15218}{6609},\quad
\beta=\frac{402303048}{15112481},\quad
\rho=\frac{23112481}{15112481},\quad
\gamma=\frac{43678881}{15112481},
$$

and $K\approx147.4684620353346$. The relevant logarithmic threshold is

$$
c_*:=\frac1{2\log K}\approx0.10012787659121915.
$$

For every fixed $c<c_*$, every integer sequence $1\le D(N)\le c\log N$ satisfies

$$
\boxed{
L_{D(N),N}
\le\exp\left[-\frac{4\log2}{3}N
+c(\log N)^2+O_c(\log N)\right]
\longrightarrow0.
}
\tag{2}
$$

The normalized invariant-current fraction is $L_{D,N}/2$. Thus this growing-degree family cannot provide a nonzero thermodynamic witness. The result is stronger than a fixed-degree statement, but it does not control unrestricted spectral functions of $H_N$.

## Explicit finite-size test

For integers $D\ge1$, define

$$
\begin{aligned}
\eta_{D,N}
&=\sqrt{\frac{2aD}{N}}
+\frac{2aD+\rho D(D-1)/2}{N},\\
\epsilon_{D,N}&=(D+1)\eta_{D,N}K^D,\\
P_{D,N}&=\frac{(\gamma N)^D}{D!}
\exp\!\left(\frac{D^2}{\gamma N}\right),\\
\Delta_{D,N}&=N(D+1)P_{D,N}2^{-N/2}.
\end{aligned}
\tag{3}
$$

Assume

$$
N\ge2aD,\qquad D\le\gamma N,\qquad
\epsilon_{D,N}\le\frac14,\qquad
\Delta_{D,N}\le\frac18.
\tag{4}
$$

These are explicit sufficient inequalities, with no unknown constants. Then

$$
\boxed{
L_{D,N}
\le16N(D+1)P_{D,N}
\left(2^{-4N/3}+\frac N2\,2^{-3N/2}\right)
\le48N(D+1)P_{D,N}2^{-4N/3}.
}
\tag{5}
$$

The asymptotic claim (2) follows from this finite-size test. The rest of the note proves each bound in (3)–(5).

## Quantitative moment comparison

Expand $H_N$ into its $3N$ local Pauli terms, indexed by a label $\alpha$, with absolute coefficient $w_\alpha$. Their total weight is $N\Lambda$. The sum of the weights of labels whose support overlaps a given label is at most $\Omega$: an Ising bond meets three bonds and two sites of each onsite field, giving $3+2(|g|+|h|)$.

Let $Z$ be a standard real Gaussian, and write

$$
e_k=\tau_N(Y_N^k)-\mathbb EZ^k.
$$

For $N\ge ak$, the following explicit estimate holds:

$$
\boxed{
|e_k|\le
\begin{cases}
(\beta k)^{k/2}\sqrt{ak/N},&k\text{ odd},\\[2mm]
(\beta k)^{k/2}ak/N
+(k-1)!!\binom{k/2}{2}\rho/N,&k\text{ even}.
\end{cases}}
\tag{6}
$$

Also $e_0=e_1=e_2=0$ exactly.

To prove (6), draw an overlap graph on the $k$ positions in an ordered product of local Pauli terms. The product trace factors over disjoint components, even if their factors are interleaved in the original ordering. A singleton component has zero trace. Products inside a component need not commute, but their trace magnitude is at most one.

A configuration with $q$ overlap components admits a rooted spanning forest. Choose its $q$ root positions and a parent position for every nonroot. The number of choices is at most $\binom{k}{q}k^{k-q}$; allowing choices that are not forests only enlarges this upper bound. For each actual forest, root labels have total weight $N\Lambda$ each, and a child label overlapping its parent has total weight at most $\Omega$. Thus the total weight of contributing configurations with $q$ components is bounded by

$$
\binom{k}{q}k^{k-q}(N\Lambda)^q\Omega^{k-q}.
$$

If $q\le q_*$ and $N\Lambda\ge k\Omega$, summing gives

$$
\sum_{q\le q_*}\binom{k}{q}(N\Lambda)^q(k\Omega)^{k-q}
\le2^k(N\Lambda)^{q_*}(k\Omega)^{k-q_*}.
\tag{7}
$$

For odd $k$, take $q_*=(k-1)/2$. Dividing (7) by $(N\chi)^{k/2}$ gives the first line of (6).

For even $k=2r$, a contribution with $r$ components consists of identical Pauli pairs on disjoint supports. These are precisely the Gaussian pairing contributions except for the prohibition on overlaps between different pairs. All remaining nonzero configurations have at most $r-1$ components; (7) gives the first term in the even bound.

The excluded pair placements are controlled without a degree-dependent hidden constant. Their squared-coefficient overlap sum is

$$
\sum_{\alpha\sim\beta}w_\alpha^2w_\beta^2
=N\chi(\chi+2).
\tag{8}
$$

Indeed bonds contribute $N[3+2(g^2+h^2)]$, and onsite labels contribute $N(g^2+h^2)[2+g^2+h^2]$. A union bound over the $\binom r2$ pairs of pair labels, followed by the $(2r-1)!!$ Wick pairings, gives the second term in (6). This completes the quantitative comparison, including noncommuting local factors.

## Hermite conditioning

Use the normalized probabilists' Hermite basis

$$
p_r(x)=\frac{\operatorname{He}_r(x)}{\sqrt{r!}},
\qquad \mathbb E[p_r(Z)p_s(Z)]=\delta_{rs}.
$$

This is only a change of basis in the degree-$D$ polynomial space. Set

$$
M_{rs}=\tau_N(p_r(Y_N)p_s(Y_N)),\qquad0\le r,s\le D.
$$

Under $N\ge2aD$, let $R_D=\sqrt{2\beta D}$. Since $\beta>1$ for the target parameters, (6) implies the simultaneous bound

$$
|e_k|\le\eta_{D,N}R_D^k\qquad(0\le k\le2D).
\tag{9}
$$

The absolute coefficient sum of $p_r$, evaluated at a positive argument $R$, obeys

$$
\begin{aligned}
A_r(R)
&=\sqrt{r!}\sum_{j=0}^{\lfloor r/2\rfloor}
\frac{R^{r-2j}}{2^j j!(r-2j)!}\\
&\le\frac{R^r}{\sqrt{r!}}
\exp\!\left(\frac{r^2}{2R^2}\right).
\end{aligned}
\tag{10}
$$

The inequality uses $r!/(r-2j)!\le r^{2j}$ and bounds the remaining truncated exponential series by the full one. Since $R_D^2\ge D$, the right side is increasing for $r\le D$. Applying (9) to the coefficient expansion of $p_rp_s$ therefore yields

$$
|M_{rs}-\delta_{rs}|
\le\eta_{D,N}\frac{R_D^{2D}}{D!}
\exp\!\left(\frac{D^2}{R_D^2}\right).
$$

The bound $D!\ge(D/e)^D$ turns the last factor into $K^D$. Finally, the operator norm of a $(D+1)$-dimensional matrix is at most $(D+1)$ times its largest entry magnitude. Hence

$$
\boxed{\|M-I\|\le\epsilon_{D,N}.}
\tag{11}
$$

Unlike a monomial-moment argument with an unspecified smallest Gaussian eigenvalue, (11) retains explicit control as the degree grows.

## Twisted Gram and source

The absolute coefficient sum of $Y_N$ in the Pauli basis is at most $\sqrt{\gamma N}$. Equation (10), now with $R=\sqrt{\gamma N}$, shows that for every $r\le D$,

$$
\|p_r(Y_N)\|_{\text{Pauli coefficient }\ell^1}
\le\sqrt{P_{D,N}},
\tag{12}
$$

provided $D\le\gamma N$. Combining this with the cycle-trace bound from the preceding note gives

$$
|\tau_N(p_r(Y_N)p_s(Y_N)T^\ell)|
\le P_{D,N}2^{\gcd(N,\ell)-N}.
\tag{13}
$$

In the basis $p_r(Y_N)S_m$, the full witness Gram matrix is

$$
\Gamma=\frac12M\otimes I+E.
$$

The sine-product identity shows that every entry of $E$ involves a nonzero translation. There are at most $N(D+1)/2$ basis elements, and every proper translation has at most $N/2$ cycles. Thus

$$
\|E\|\le\Delta_{D,N}.
\tag{14}
$$

Under (4), equations (11) and (14) give

$$
\Gamma\ge\left[\frac{1-\epsilon_{D,N}}2-\Delta_{D,N}\right]I
\ge\frac14I.
\tag{15}
$$

The Gram matrix is therefore uniformly invertible, regardless of the coefficient choices in an optimized witness.

For the source vector $v_{rm}=\tau_N(j_Np_r(Y_N)S_m)$, the current has Pauli coefficient absolute sum $2N$, so

$$
|v_{rm}|\le2N\sqrt{P_{D,N}}\,2^{\gcd(N,m)-N}.
$$

Canonical sine labels have translation order at least three. At most one has order three, and all the others have order at least four. Consequently

$$
\|v\|^2
\le4N^2(D+1)P_{D,N}
\left(2^{-4N/3}+\frac N2\,2^{-3N/2}\right).
$$

Using $L_{D,N}=N^{-1}v^\dagger\Gamma^{-1}v$ and (15) proves the first inequality in (5). For the second, $(N/2)2^{-N/6}<2$, as follows by maximizing the corresponding real-variable function.

## Degree scale and limitation

For $D\le c\log N$, the energy Gram error has the explicit asymptotic rate

$$
\epsilon_{D,N}
=O_c\!\left((\log N)^{3/2}
N^{-1/2+c\log K}
+(\log N)^3N^{-1+c\log K}\right).
\tag{16}
$$

It tends to zero for $c<c_*$. Meanwhile

$$
\log P_{D,N}
=D\log(\gamma N)-\log D!+\frac{D^2}{\gamma N}
\le c(\log N)^2+O_c(\log N),
$$

so $\Delta_{D,N}$ tends to zero exponentially. Conditions (4) therefore hold eventually, and (5) proves (2).

The sufficient test also reaches the edge of the displayed logarithmic rate with a logarithmic correction: for any fixed $\zeta>0$,

$$
D(N)\le
\frac{\log N-(3+\zeta)\log\log N}{2\log K}
\tag{17}
$$

gives $\epsilon_{D,N}=O((\log N)^{-\zeta/2})$ and the same exponential witness suppression. Equation (17) describes what the present quantitative estimate certifies, not an optimal boundary for the true problem.

This proof establishes logarithmic degree growth, exceeding the initially targeted $\log N/\log\log N$ scale. It does not establish a power-law growing degree, and it does not justify extrapolation to arbitrary spectral filters. Beyond the conditioning range in (16)–(17), the present estimates cease to control optimized combinations; that is a limitation of the proof, not evidence that a nonvanishing witness appears. The unresolved thermodynamic current projection and the diffusion limit remain separate questions.

No parameter sweep or new finite-size transport calculation is used. All constants and finite-$N$ conditions are displayed above, and the proof preserves the distinction between a small source overlap and the conditioning needed to optimize an entire witness family.
