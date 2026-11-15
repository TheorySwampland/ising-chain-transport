# Literature route

Research date: 2026-11-15. This note records a focused methods search, not an exhaustive openness survey or an independent audit of the cited papers. The authoritative target remains [the supplied problem](../input/64-ising-energy-diffusion.md).

## Assessment

The sources inspected support ordinary energy diffusion for the specified couplings, but do not establish its Fourier scaling limit. The most useful additional connection is between low-frequency current response and the even/odd structure of the Lanczos coefficients. Leading operator growth and a finite list of exact moments leave this structure uncontrolled.

## Numerical baseline

The pinned [Žnidarič source](../input/arxiv-2505.15521v3/source/shadow-v5.tex), §III.4.2, studies precisely $J=1$, $h_x=1.4$, $h_z=0.9045$. Its three estimates are:

| Method | Reported estimate | Relevant limitation |
| --- | --- | --- |
| Truncated operator propagator | $D\approx1.447\pm0.005$ after support extrapolation; $D\approx1.454$ directly at $r=13$, $\tau=0.05$, $k=0.02$ | No uniform error bound for removing support and time-step cutoffs in the hydrodynamic limit |
| Boundary-driven NESS | $D\approx1.47$, with $L=100$ | Finite size, bath, bond-dimension, and boundary effects |
| Equilibrium current integral | $D\approx1.45\pm0.01$, with $L=33$ | Reliable thermodynamic-time window estimated to end near $t=25$; remaining tail estimated numerically |

These are numerical estimates, including their stated error bars. In particular, observed positivity of the finite-time current correlator and observed monotonicity with truncation are not established inequalities for the infinite-time exact chain.

The momentum-resolved Pauli basis at support cutoff $r$ has $N=3\,4^{r-1}$ elements. The paper reports about 30 GB and three days for its $r=13$ propagator calculation, about 1.7 hours at $r=10$, nineteen days for its NESS calculation, and six days for its $L=33$ current calculation. These are the author's implementation and hardware figures, not timing predictions for this machine. The largest reported calculation exceeds this task's 24 GiB memory budget. Repeating it would refine an already well-supported numerical value without resolving the missing limit theorem.

[Yi-Thomas, Ware, Sau, and White, arXiv:2310.06886v2](https://arxiv.org/html/2310.06886v2), §§II–IV, uses the same couplings and the same symmetric energy density. DMT and operator-size truncation agree to $t=60$ and produce diffusion estimates agreeing within 1%; the supplied Žnidarič paper quotes their value near $1.445$. Conventional TEBD converges only over a shorter time window. Their universal-operator-growth recursion agrees only at short times and fails to converge as more exact coefficients are retained. They see no current long-time tail within their accessible window but explicitly leave later tails open. Thus the comparison is especially relevant to choosing an approximation: a leading-growth terminator is not supported merely because short-time moments agree.

## Conditional Lanczos approximation

[Pinna, Lunt, and von Keyserlingk, arXiv:2505.00089v1](https://arxiv.org/html/2505.00089v1), §III, Assumption 1, assumes interchange of the stitching and zero-frequency limits, with a finite nonzero boundary Green function already stipulated. Equations (23) and (38) then identify the zero-frequency response with the product

$$
\Pi_N=\frac{1}{b_N}\prod_{j=1}^{\lfloor N/2\rfloor}\frac{b_{2j}^2}{b_{2j-1}^2}.
$$

The current norm and energy susceptibility supply the prefactor when converting this normalized response to a Green–Kubo coefficient. Such an identification still does not establish the target heat-kernel limit.

Equations (26)–(33) give the conditional uniform error bound

$$
|G_N(-iy)-G(-iy)|\leq 2M\sum_{n>N}\frac{|b_{n,s}-b_n|}{b_n},\qquad y\geq0.
$$

The derivation of $M$ itself uses Assumption 1. Table 1 gives a sufficient summable error of order $(\log n)^{-2-\delta}$ when $b_n\sim\alpha n/\log n$. The paper does not provide an exactly soluble terminator with that one-dimensional growth. This is useful conditional approximation theory, not an independent certificate of finite positive diffusion.

## Product criterion

The following algebra is an elementary derivation for the computed sequence, separate from any assumption identifying its product with a physical response. For positive $b_n$, define

$$
P_m=\Pi_{2m},\qquad
\delta_m=\log b_{2m}+\log b_{2m+2}-2\log b_{2m+1}.
$$

Cancellation in the product gives exactly

$$
\frac{P_{m+1}}{P_m}=\frac{b_{2m}b_{2m+2}}{b_{2m+1}^2},
\qquad
\log\frac{P_M}{P_m}=\sum_{j=m}^{M-1}\delta_j.
$$

Consequently, a proved tail estimate

$$
\sum_{j=m}^{\infty}|\delta_j|\leq E_m<\infty
$$

would imply existence of a positive finite product limit and the enclosure

$$
e^{-E_m}P_m\leq P_\infty\leq e^{E_m}P_m.
$$

This suggests a directly computable diagnostic: retain $\delta_m$ alongside $b_n$ and the partial product. Fitting the leading slope alone discards the combination that determines convergence of the product.

For illustration, suppose $b_n=f(n)+(-1)^ns_n$, with $f(n)\sim\alpha n/\log n$. Assume the smooth part obeys $\sum_m|\log f(2m)+\log f(2m+2)-2\log f(2m+1)|<\infty$. A sufficient additional condition is $\sum_n |s_n|/f(n)<\infty$: for large $n$, $|s_n|/f(n)<1/2$, so $|\log(1+(-1)^ns_n/f(n))|\leq2|s_n|/f(n)$, which makes the perturbation of $\delta_m$ absolutely summable. For example, $|s_n|\leq C(\log n)^{-2-\eta}$ with $\eta>0$ suffices. The proof uses all sufficiently large indices; a finite fit cannot certify the hypothesis.

There are two separate missing steps: prove a tail estimate for this Hamiltonian, then justify that the resulting product is the exact Abel response. Even those steps would address zero-momentum current transport; the joint small-momentum and low-frequency behavior required by the proposition remains additional work.

## Operator-growth theorem

[Cao, arXiv:2012.06544v2](https://arxiv.org/html/2012.06544v2), §IV.1, Eqs. (24)–(26), proves moment-growth bounds for a local Pauli observable in the mixed-field Ising chain using positive-gauge Pauli paths. For $O=Z_1$, the bounds have order $(n/\log n)^{2n}e^{O(n)}$, with explicit frequency scales $\omega_{\min}=|h|/2$ and $\omega_{\max}=2\max(|J|,|g|,|h|)$. Here these scales are $0.45225$ and $2.8$.

These bounds do not supply a pointwise asymptotic expansion for the current Lanczos sequence. The current is an antisymmetric combination of translated $YZ$ and $ZY$ strings, so the simple positive-path lower-bound argument needs adaptation. Section IV.2 obtains the same high-frequency growth in a disordered regime associated with localization. High-frequency growth therefore does not distinguish the low-frequency transport behavior needed here.

## Transfer boundary

The supplied [Ampelogiannis–Doyon source](../input/arxiv-2501.07749v3/source/Draft2_JoSP.tex), §§1 and 5, explicitly distinguishes its Lindbladian spin-diffusion bound from Hamiltonian energy transport. Its fluctuation mechanism requires state-dependent ballistic flux. For a reflection-invariant Hamiltonian Gibbs state, the mean energy current vanishes, so that route supplies no positive lower bound here. This does not itself exclude a current Drude weight: identifying the full invariant subspace is another issue.

The supplied [Chalker–Hahn source](../input/arxiv-2510.02198v3/source/ArXivv3.tex), §III.1, derives its master equation in large local dimension and weak coupling, with $\lambda\gg N^{-1}$. The fixed spin-$1/2$ chain has neither limit. Its transition-rate description motivates a memory reduction but cannot be substituted for the exact generator.

## Next step

The highest-value continuation is to combine the exact finite-depth resolvent enclosure with analytic control of the omitted operator sector. The product curvature $\delta_m$ gives a concrete way to formulate a tail hypothesis and quantify what it would buy. Any assumption or fit used for that tail must stay separate from the rigorous finite-frequency enclosure. More numerical estimates of $D\approx1.45$ alone will not settle the target proposition.
