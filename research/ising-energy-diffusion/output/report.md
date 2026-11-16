# Ising energy diffusion exploration

Updated 2026-11-15. The specified diffusion proposition remains unresolved: this exploration has produced neither a proof nor a counterexample. Numerical evidence supports a diffusion coefficient near $1.45$, but the required simultaneous long-time and long-distance limit is not established. The latest actual-chain endpoint estimate shows that an ordinary descendant-norm condition is too strong to cover a positive source Abel limit. A second-corrector formulation instead targets low-frequency return. A strengthened comparison shows why removing every extra invariant still does not supply that propagation estimate. The output atom remains bounded but not excluded, and a new finite-point calculation certifies positive canonical descendant cost without determining its asymptotic behavior. The baseline joint memory limit remains unproved.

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

The [full gauge identity](../work/pair-energy-bound.md) now sharpens the convention control to

$$
S_q(k,t)-S_e(k,t)=\sin^2(k/2)C_F(k,t),\qquad F_x=gX_x+hZ_x.
$$

Its absolute value is at most $(g^2+h^2)\sin^2(k/2)$, uniformly at every time. At zero momentum the two Abel current responses differ by a nonnegative quantity bounded by $\eta(g^2+h^2)/(4\chi^2)$. Thus a finite limiting Abel response is the same in both current gauges, with an explicit error. This does not replace the joint momentum estimate.

## Euler limit

The [Euler theorem](../work/euler-limit.md) uses the bounded expansion $L_k=L_0+kV+O(k^2)$ in the common fluctuation Hilbert space. If $P_0$ is the full invariant projection, then for every $p\in P_0\mathcal H$,

$$
e^{isL_k/k}p\longrightarrow e^{isA}p,
\qquad A=P_0VP_0|_{P_0\mathcal H},
$$

strongly and uniformly on compact $s$ intervals. The proof uses strong convergence of the free resolvent to $P_0/z$, a bounded Neumann expansion, and tightness of the energy spectral measures. It needs no gap at zero.

For the normalized energy vector $p=q/\sqrt\chi$, this gives an unconditional velocity law $\nu$ supported on $[-2,2]$:

$$
\frac{S(\varepsilon\kappa,t/\varepsilon)}\chi
\longrightarrow\int e^{i\kappa tv}\,d\nu(v),
\qquad
\int v^2d\nu(v)=\frac{2g^2}{\chi}w_0.
$$

Thus the Euler profile is trivial exactly when the current atom vanishes. The formula identifies what must be determined; it does not compute $P_0$ or $\nu$ for this chain. Any nonzero velocity mass escapes the narrower diffusive spectral window. In particular, a nonzero atom forces at least $g^2w_0/(2\chi)$ of that mass to escape. The note also proves a finite-parameter inequality converting a memory upper bound into an atom upper bound; the currently retained finite-momentum intervals do not improve the direct current bound.

## Joint-scale certificate

The [finite-momentum theorem](../work/finite-momentum-certificate.md) gives a necessary-and-sufficient local-trial formulation of the target. In the fixed-density projected bath, the primal value must approach one common $D>0$, while both first-order defects are $o(|k|)$ at $\eta=4\sin^2(k/2)z$, uniformly for $z$ in every positive compact interval. The theorem includes exact projection contacts, exterior support, and interpolation over scaled frequency. Existence of local approximants at each fixed parameter does not provide the required uniform rate.

The [implemented joint certificate](../work/joint-memory-certificate.md) uses rational $t=\tan(k/2)$ and $\eta=4t^2/(1+t^2)$ at $z=1$. Complex trials are rounded and projected exactly; every momentum phase and residual norm is rational. At support eight, with outward-rounded endpoints,

| $t$ | Certified interval for $M_q(k,\eta)$ |
| --- | --- |
| $1/2$ | $[0.591792906357,0.623626936587]$ |
| $1/4$ | $[0.534018339467,1.382288782892]$ |
| $1/10$ | $[0.128966436532,8.012702633800]$ |

All endpoints improve over support six, but the smallest-momentum width remains about $7.88$. Exact trial archives passed readback, gap-identity, and nonzero-momentum commutator checks. These are bounds on the actual memory function; the finite samples do not establish a limit or a diffusion coefficient. At positive frequency this $M_q$ is distinct from the symmetric-current $F_J$ quoted elsewhere.

## Support cost

The [support-resolvent estimate](../work/support-resolvent-bound.md) proves that the Ising generator's coupling from exact Pauli span $R$ to $R+1$ has norm $\beta=2\sqrt2$, independent of momentum and the onsite fields. Grouping the energy projection into the initial span-two block preserves this bound. Weighted finite-section resolvents then provide explicit local primal-dual trials whose full gap satisfies

$$
\Gamma_{k,\eta}\le\frac{4\beta^2}{\eta^3}
\exp\left[-2\operatorname{arsinh}\left(\frac\eta{4\beta}\right)(R-2)\right].
$$

Their interior defects vanish, and the full gap consists exactly of the retained span-$R+1$ boundary terms. Choosing one support $R=O(k^{-2}\log(1/|k|))$ uniformly for scaled frequency $z$ in a compact positive interval makes both defects $o(|k|)$. This supplies an explicit version of one requirement in the joint variational theorem. The remaining requirement is the common finite positive primal limit: the general estimate still allows values of order $1/\eta$. The corresponding finite-section matrix has exponentially many Pauli coordinates, and no efficient bond bound follows.

A [solvable half-line example](../work/support-cost-example.md) shows why locality alone cannot give a much smaller universal support cost. Its nearest-neighbor generator has a positive Abel limit and can be embedded in an abstract diffusive density family. Yet its *optimal full-residual* local endpoints tend to $\beta^{-1}\coth(s/2)$ and $\beta^{-1}\tanh(s/2)$ when $\eta R/\beta\to s>0$. Their gap stays $2/(\beta\sinh s)$, so tight local certificates require $\eta R\to\infty$; polynomial accuracy costs order $\eta^{-1}\log(1/\eta)$. This is an obstruction to a universal inference, not a support or rank lower bound for the Ising chain.

## Tensor evaluation

The [tensor commutator](../work/tensor-operator.md) implements the complete anchored-word generator with a rank-four local MPO, exact canonical boundary shifts, rational momentum phases, and the fixed energy projection. The [tensor certificate](../work/tensor-certificate.md) evaluates both primal-dual defects through Gaussian-integer contractions. No tensor truncation or Pauli-coefficient enumeration enters the certificate path.

The action agrees with the previous sparse implementation on small complex inputs, including both exterior boundaries and negative momentum. An unoptimized support-64, bond-two trial pair was certified with its full support-65 output in about 1.26 seconds; its exact archive passed readback. This is a representation and arithmetic benchmark, not a transport estimate. Costs are polynomial in support at fixed bond and summand count, while integer precision and bond growth remain material limitations.

The [physical optimizer](../work/tensor-optimizer.md) minimizes independent primal and dual objectives through complex automatic differentiation. Its six first trial pairs have saved cores, histories, exact dyadic certificates, and successful archive readbacks. At $t=1/2,z=1$, support six and bond eight give $M_q\in[0.53413878,0.68193435]$. Increasing support from six to twelve at bond four changes the interval only slightly, whereas increasing bond rank gives a much larger improvement. At $t=1/4$, the bond-four interval remains $[0.24604555,2.16151011]$. None of these selected pairs beats the complete support-six result. The nonconvex optimizer supplies no certificate of the best possible fixed-rank objective.

A focused bond-sixteen continuation improves the support-eight interval to $[0.57741133,0.63796901]$ and the support-ten interval to $[0.57863412,0.63672522]$. The added support reduces the width by about 4%; restricting the same final cores back to support eight loses most of this gain. This is a genuine but modest support effect in the selected trials. The complete sparse support-eight enclosure remains tighter than both. All eight physical tensor pairs have exact archives.

The numerical objective agrees with the full sparse operator, and the selected floating objectives agree with independent exact dyadic contractions to within $3.91\times10^{-11}$. Changing core precision from 24 to 32 bits in the support-six, bond-four case changes the tested endpoints by less than $1.5\times10^{-10}$. Arithmetic precision therefore does not explain the large widths in these trials. The unresolved computational issue is approximation quality and conditioning as support, rank, and inverse frequency grow.

The subsequent [corewise optimizer](../work/tensor-core-optimizer.md) removes tensor-gauge conditioning and solves each single-core quadratic accurately. Four selected pairs have exact certificates and successful archive readbacks. Their interval widths improve by only $0.011\%$–$2.526\%$; the largest refined case, support eight and bond sixteen, gives $[0.57821905,0.63724680]$. Both the previous support-ten tensor interval and the complete support-eight sparse interval remain tighter. Small local solve residuals therefore do not close the observed gaps. Coupled-core geometry, slow alternating convergence, and insufficient rank remain distinct possibilities; no fixed-rank global optimum is certified.

A [final-pair diagnostic](../work/tensor-core-final-diagnostic.json) explicitly accounts for the projected core metric $G=I-ff^\dagger/\chi$. Its smallest nontrivial eigenvalues are about $5.6\times10^{-4}$, and the final gradients are larger than the immediate post-update residuals. The bound $g^\dagger G^+g/(4\eta)$, evaluated numerically, limits the improvement from one core in each trial to about $1.57\%$ of the current interval width. This is a local diagnostic, not an exact certificate of the optimization error or a bound on successive coupled updates.

The [two-core update](../work/tensor-two-core-optimizer.md) tests that remaining distinction. From the identical support-eight, bond-sixteen seed, a cap-sixteen update barely changes the interval, whereas allowing cap 32 narrows it by 37.07%. Extending the selected cap-32 pair to support ten then yields the new strongest retained bound at $t=1/2,z=1$:

$$
\boxed{M_q(k,\eta)\in[0.595084337909,\ 0.620222588966].}
$$

Both endpoints improve over the complete support-eight reference. The width is 21.03% smaller than the certified best possible support-eight width under these primal-dual formulas, so improved optimization within the old support cannot account for the gain. The selected pair stores 81,584 real/imaginary core integers, while retaining the complete support-eleven exterior residual through tensor contractions. At $t=1/4$, the support-eight cap-32 pair gives $[0.51115562,1.42811887]$, still broader than the complete same-support result. All four new exact archives passed readback. Truncation is accepted against the full objective, and incomplete CG proposals are not treated as physical evidence or as fixed-rank optima.

The subsequent [smaller-momentum continuation](../work/tensor-support-continuation.md) extends that $t=1/4,z=1$ pair to support ten and then twelve, retaining raw bond 32. Its exact enclosure is

$$
M_q(k,4/17)\in[0.549601030769,\ 1.344798595369].
$$

Its width is 6.26% below the complete support-eight minimum and 2.08% below the selected support-ten width. Both new archives passed exact readback. Many block solves reached their iteration caps, so the smaller second gain is not a proof of physical saturation or a rank limit. The remaining width, about $0.7952$, still gives no small-momentum limiting value.

A controlled [graph-metric repair](../work/tensor-metric-truncation.md) now isolates one loss in these updates. At a central two-core block, ordinary coefficient SVD worsens both trial costs after an accurately solved merged proposal. Alternating factor solves in the actual residual objective reduce graph loss by about 27%, even while increasing coefficient error, and make both proposals useful. One subsequent repaired sweep at unchanged support twelve and raw bond 32 gives

$$
\boxed{M_q(k,4/17)\in[0.554846175406,\ 1.335276866024].}
$$

This interval is 1.86% narrower than the preceding same-support pair. Both the central probe and final sweep were rounded, exactly certified with full support-thirteen residuals, and read back from their archives. Twenty fixed-density tensor memory pairs are now retained. The controlled comparison identifies a truncation-metric loss; the sweep does not certify a fixed-rank optimum, and several of its local solves still reached iteration caps.

An independent [adaptive sparse search](../work/adaptive-current-pair.md) adds directions from the full normal residual. Its largest run reaches span fourteen using 102209 primal and 102336 dual coordinates and certifies $F_J(0.1)\in[0.39511522920170,2.868906722256]$. This is slightly wider than the previous complete span-ten interval, despite the larger maximum span. The spaces are not nested. The retained experiment therefore does not improve the best physical bound and does not establish convergence of the selection rule.

## Finite-support optimization

The [exact normal-residual calculation](../work/tensor-rank-bound.md) now separates finite-support cost from linear-solver error. At support eight and $t=1/2,z=1$, the minimum physical primal-dual width is certified in $[0.03183403022900430,0.03183403022900463]$. At $t=1/4$, it lies in $[0.8482704434244622,0.8482704434244747]$. These are minima over the entire projected trial space, retaining exterior residuals. The broad smaller-momentum interval therefore survives exact coefficient optimization at that support. The selected cap-32 quarter-momentum pair could improve its width by at most about $7.5\%$ without increasing support.

An independent exact Schmidt-tail certificate gives a positive additional rank penalty. It accounts for the energy projection, which can raise the raw train's Schmidt rank by one at the central cut. At $t=1/2$, raw bond caps sixteen and 32 force widths at least $0.03296796$ and $0.03204559$, respectively. These lower bounds use rational normal residuals and dyadic SVD factors whose reconstruction and orthogonality errors are contracted exactly. They remain below the selected fixed-rank widths, so they do not establish a global tensor optimum or identify the remaining difference as solver error. They also do not bound the physical scalar response by themselves or imply an all-scale rank law.

## Slow composite sector

Removing the conserved energy vector does not leave a gapped bath. In the anchored Pauli-word Hilbert space, define $q_x=Z_xZ_{x+1}+gX_x+hZ_x$ and

$$
v_f=\chi^{-1}\sum_{r\ge4}f_rq_0q_r.
$$

Exact continuity and Pauli orthogonality imply

$$
\|v_f\|^2=\|f\|_2^2,\qquad
\|K_0v_f\|^2=\frac{8g^2}{\chi}\|\Delta f\|_2^2,
\qquad
\|V_1v_f\|^2=\frac{4g^2}{\chi}\|f\|_2^2,
$$

where $V_1$ is the first momentum derivative of the compressed generator. Broad normalized coefficient packets give arbitrarily slow vectors while the perturbation acts on them with nonvanishing norm.

This yields a specific impossibility result: if bounded operators factor the full momentum derivative as $V_1=G^\dagger JG$, then the norm of $G(\eta-iK_0)^{-1}G^\dagger$ must diverge at least as $c/\eta$. Thus a proof based on that bounded factorization and a uniform zero-frequency sandwiched-resolvent bound cannot work. This closes the particular full-operator weighted Neumann-series route; it does not exclude every Mourre or resonance argument. The [complete criterion and obstruction](../work/resonance-criterion.md) include an exact rational Pauli check.

Products of three separated energies yield a stronger [symmetry-sector construction](../work/slow-sector.md): normalized reflection-odd vectors with support of order $L$ satisfy $\|K_0v_L\|=O(L^{-1})$. Zero therefore lies in the essential spectrum even in the reflection sector containing the current. A uniform support-weighted resolvent bound with weight $(1+\text{span})^{-s}$ requires $s\ge1/2$. Neither this necessary condition nor membership in the same symmetry sector determines the scalar current response: all fixed current moments are eventually orthogonal to these escaping packets.

## Composite coupling

The [multipacket coupling calculation](../work/multipacket-coupling.md) resolves a static contact vertex. Every fixed Krylov order of the symmetric total current against three symmetrized energy modes at total momentum zero has the exact factor

$$
\sigma_1-\sigma_2=8i\prod_{a=1}^3\sin(p_a/2),\qquad
\sigma_1=\sum_ae^{-ip_a},\quad\sigma_2=\sum_ae^{ip_a}.
$$

The first derivative of the current has a nonzero coefficient:

$$
F_1=-g^2h^2(\sigma_1-\sigma_2)
\left[\frac{\sigma_1\sigma_2}{2}+2(\sigma_1+\sigma_2)+\frac{17}{6}\right].
$$

Thus a current-generated contact observable couples to this sector, but the vertex vanishes cubically at small momenta. The exact Laurent polynomial and all 24 coefficients were checked and retained. This does not establish a decay exponent or uniform control after summing all Krylov orders. The onsite-current gauge used for curvature also has a derivative term that must be retained.

At the operator level, the separated-pair subspace has an exact self-energy with a discrete gradient on both sides. Its two gradient symbols are $e^{-i(k+p)}-1$ and $e^{ip}-1$. This explains why differentiating in total momentum can act strongly on slow pair states while the original conservation vertex still vanishes at zero total and relative momentum. The intervening current-energy resolvent remains uncontrolled, so the identity is not a closed pair diffusion equation.

## Propagation control

The [odd-source bound](../work/pair-source-control.md) goes beyond static Krylov identities: a normalized smooth pair packet of separation scale $L$ overlaps the full evolved symmetric current by only $O(L^{-1})$, uniformly for all times. It follows from an exact reflection-gradient identity. The physical center-motion vertex, however, changes the current source to reflection even; that source is not covered by the suppression. This identifies the remaining part of the curvature problem more narrowly.

The [even-source decomposition](../work/even-pair-source.md) now separates that source into a current-energy sum, a time derivative, and a relative gradient. The latter two have explicit resolvent bounds. The remaining response is $\mathcal C^\dagger(\eta-iK_0)^{-1}j$, where $\mathcal C$ embeds the sum of the two separated current-energy orientations. An exact commutator calculation finds nonzero overlap with the actual current orbit at order fourteen, ruling out an identically zero-source shortcut. A related thermal current insertion is also nonzero. The transformed second vertex and its local contact correction are retained; these nonzero couplings do not by themselves prove a low-frequency singularity.

The [pair energy inequality](../work/pair-energy-bound.md) gives a uniform gradient-resolvent bound in the complementary bath's own dissipation metric. Locality supplies only a coercivity lower bound of order $\eta$, which leaves an ordinary bound of order $1/\eta$. A passive model with the same gradient structure saturates this order, so positivity alone cannot improve it. Actual time-derivative sources, including the current-gauge difference, enjoy a stronger $O(\eta)$ pair-mediated correction.

The [contact calculation](../work/thermal-contact-control.md) now shows that the finite-rank second-vertex contact cannot supply a leading $1/\eta$ curvature pole once the necessary zero-current-atom condition holds; bounded Abel response is not required. The bulk current-energy channel remains. A [thermal-insertion obstruction](../work/thermal-insertion-obstruction.md) explains why a scalar temperature derivative cannot control its separation-space norm: the insertion is unbounded even in every fixed Liouvillian graph norm on the actual channel. Detailed balance constrains only a frequency-odd derivative that drops out of the even Abel kernel.

The [cluster-propagation comparison](../work/cluster-propagation.md) controls independent, symmetrized packet propagation with error of the form

$$
\operatorname{poly}(L)e^{-cL}+2e^{-c\eta L/v}
$$

for the normalized Laplace response. This controls separations $L\gg1/\eta$, whereas the needed packet scale is $L\asymp1/\sqrt\eta$. It proves neither failure nor success of factorization on that latter scale; the collision interval remains uncontrolled. Independent packet propagation therefore cannot be inserted as a consequence of locality alone.

## Curvature cancellation

The [current Ward identity](../work/curvature-ward.md) rewrites the combined quadratic coefficient exactly as

$$
\mathcal C_2(\eta)=\frac{M_0(\eta)^2}{\eta}
-\frac{\widehat J_2(\eta)}{2\chi},\qquad
J_2(t)=\sum_xx^2\tau\bigl(\alpha_t(j_x^{(q)})j_0^{(q)}\bigr),
$$

where $j_x^{(q)}=-2gZ_{x-1}Y_x$ is the onsite-density current. The first term removes propagation through the conserved energy mode. The same identity follows from the fourth spatial moment and includes an exact cancellation of the explicit lattice correction.

If $M_0(\eta)\to D$, making this quadratic correction negligible on the diffusive path requires the particular cancellation $\eta\widehat J_2(\eta)/(2\chi)\to D^2$. This controls only the quadratic term; a uniform remainder estimate or resummation is still necessary. The Ward note states both a sufficient fourth-derivative remainder bound and an exact even-resolvent resummation. Neither has yet been established at low frequency.

The [curvature certificate](../work/curvature-certificate.md) supplies exact rational residual enclosures from finite trial vectors. The full commutator, including every output beyond the trial support, is retained in those residuals. At support eight, with 49152 trial basis vectors,

$$
\mathcal C_2(3)\in[0.00065257106653,\ 0.00097892390497],
$$

while the trial insertion terms are approximately $-0.018024960456$ and $+0.018840707942$. Thus the small positive combined result at this frequency is certified. At $\eta=1$, the interval remains $[-2.46645655908,2.37654798084]$ despite apparently stable central values. The computation does not certify a low-frequency trend.

The residual enclosure uses a stationary quadratic functional and three trial solves; all residual evaluation and endpoint arithmetic are rational after dyadic rounding. A direct nonzero-momentum matrix check confirms the insertion formula's sine/cosine signs. The analytic high-frequency check is $\mathcal C_2(\eta)=c^2/\eta^3+O(\eta^{-5})$, $c=4g^2/\chi$; dropping the cosine term would give the wrong leading sign.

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

## Persistent current

The [Drude criterion](../work/drude-criterion.md) proves directly that the requested diffusion limit requires zero invariant current projection. Temporal spectral convergence makes the energy vector freeze on the shorter time scale $s/k$; testing its weak evolution against every invariant vector then forces that vector to be orthogonal to the current. This argument does not assume a Green–Kubo formula or spatial-moment convergence.

Writing $j=YZ-ZY$, any local primitive $a$ gives the exact bound

$$
w_0:=\frac{\|P_{\ker L_0}j\|^2}{2}
\le\frac12\|j-i[H,a]\|^2.
$$

The [local-corrector calculation](../work/local-current-corrector.md) retains an explicit support-ten dyadic primitive and its full support-eleven residual, certifying

$$
w_0<0.2655927718460583.
$$

This improves the $0.3946732408787138$ bound obtained from the 28 exact Lanczos coefficients. The primitive is saved and its exact residual was reproduced from the stored artifact. The bound still permits a nonzero atom; neither its decrease with support nor exclusion of finite-support charges proves $w_0=0$. Even a zero-atom theorem would leave finite positive diffusivity and the full joint limit unresolved.

A separate [current-source tensor search](../work/tensor-current-atom.md) uses $j=YZ-ZY$ directly at $k=0$, with a small numerical regularizer and the exact residual bound $w_0\le\|j-\delta a\|^2/2$. Its raw-bond-64 support-ten and support-twelve primitives certify $0.280047802499$ and $0.268457312164$. The continuation improves its tensor seed by 4.14% but does not beat the retained complete-space bound above. Both exact archives passed readback, with all exterior terms retained. These atom certificates use a different source and normalization from the fixed-$q$ memory intervals.

The subsequent [symmetry projection](../work/tensor-current-atom-symmetry.md) does improve that bound. Exact contractions on output spans nine, ten, and eleven certify removable reflection-even derivative norm squared of at least $0.006156087492$. Subtracting this lower bound from the verified full derivative norm, then rescaling the projected primitive, gives

$$
\boxed{w_0\le0.265367016383,\qquad \|a\|^2\le1.30800805958.}
$$

Both the residual bound and the norm upper bound improve over the previous complete support-ten primitive. The certificate does not assume the full floating projection gain: it uses only the three exactly contracted orthogonal sectors, whose archive readback passed. The explicit projected recipe has at most 26 lazy tensor terms of per-term bond at most 64; it is not a single bond-64 train. This remains a finite upper bound well above zero.

The same exact scalar data permit a separate frequency-specific rescaling, giving $F_J(1/10)\le2.8205810656989447$ without another tensor contraction. Together with the retained dual bound, the strongest displayed interval there becomes $[0.40665502,2.82058107]$. This remains a broad positive-frequency enclosure, not a zero-frequency limit.

The same correctors bound finite frequency windows. An all-scale construction with primitive norm $O(\eta^{-1/2})$ and residual $O(\eta^{1/2})$ would give a uniform Abel-response upper bound. Such a construction has not been obtained from the finite data.

The [quantitative charge-tail argument](../work/quasilocal-charge-tail.md) extends exact local-charge elimination to a specified infinite-support class. In the reflection-odd sector, it proves coefficient coercivity with $K_R=O(512^R[(R+2)!]^6)$. For a conserved vector $v$, the exact shell coupling then bounds any fixed coefficient by $\sqrt2K_R(\|E_Rv\|^2+\|E_{R+1}v\|^2)^{1/2}$. Gaussian support tails, or bounds $CA^R/(R!)^{6+\zeta}$, force every coefficient to vanish. The proof retains and cancels the arbitrary lower-shell coefficients before estimating residuals; it does not assume a uniform singular gap. Ordinary exponential tails are outside the conclusion. Applying it to $v=P_0j$ would prove zero current atom only if the required rapid tail estimate were established, which it has not been.

The [sharp variational principle](../work/corrector-variational.md) strengthens this into matching primal and dual formulas. For the unnormalized current response $f=(\chi/g^2)F_J$,

$$
f(\eta)=\inf_a\left[\eta\|a\|^2+\eta^{-1}\|j-\delta a\|^2\right].
$$

If $E(A)$ is the globally optimal residual among primitives of norm at most $A$, then

$$
f(\eta)\to c\in(0,\infty)
\quad\Longleftrightarrow\quad A E(A)\to c/2.
$$

The exact primal-dual gap is a sum of two defect norms. This provides a precise constructive target, but the saved support-limited samples are only upper bounds on $E(A)$, not its graph. [Independent regularized optimization](../work/regularized-current-pair.md) gives $F_J(0.3)\in[0.73039083,1.09866972]$ and $F_J(1)\in[0.55217461,0.55475388]$ at support ten. Both full defects and the saved trial pair were checked exactly. At $\eta=0.1$, the later projected-current recipe improves the upper endpoint as recorded above, but the interval still does not identify the zero-frequency response.

The [ansatz analysis](../work/corrector-ansatz.md) closes two simple constructions: arbitrary two-spin primitives at any separation cannot improve beyond the exact residual fraction $g^2/(g^2+h^2)$, and inverse expansion around the diagonal Hamiltonian encounters an exact resonant component at its first correction. The projected inverse is also unbounded with support. The [finite tensor diagnostic](../work/corrector-structure.md) shows moderate compressibility of the saved multi-spin primitive: rank 128 before symmetry projection nearly retains its certificate, while small ranks lose much of it. This motivates a regularized tensor variational search, not a claim of a fixed-bond or all-support construction.

The [resonant effective analysis](../work/resonant-effective.md) makes the second-order diagonal-reference dynamics explicit as constrained adjacent-spin exchange with diagonal shifts. Its isolated one-particle sector obstructs the proposed local exact inverse; the obstruction extends to finite-pole local Laurent constructions around zero transverse field. That sector's tracial weight vanishes exponentially with chain length. The result therefore closes an exact formal ansatz, not the approximate susceptibility-Hilbert construction or the fixed-coupling diffusion proposition.

## Fixed-coupling inverse obstruction

The [translation witness](../work/translation-current-obstruction.md) gives a separate theorem at every fixed $g\ne0$. On a periodic ring, $Q_N=H_N(T_N-T_N^\dagger)/(2i)$ is conserved and has the exact current overlap $\tau_N(j_NQ_N)=-gN(N-2)2^{2-N}$. Periodizing an arbitrary span-$R$ primitive onto $N=2R+1$ sites preserves its full residual norm and gives

$$
\boxed{\|j-\delta a\|^2\ge\frac{4g^2}{\chi}(2R-1)^2\,16^{-R}>0.}
$$

Thus no finite-support current inverse exists at the specified coupling, irrespective of coefficient size or reflection sector. A family with bounded zero-momentum primal objective must have support at least $[\log(1/\eta)+2\log\log(1/\eta)]/\log16+O(1)$. The derivation is algebraic; direct integer computational-basis checks establish its sign and normalization through ten-site rings.

The normalized current projection detected by $Q_N$ is only $O(N^2 4^{-N})$. This finite-volume witness does not yield a positive infinite-volume current atom, and its residual floor tends to zero with support. It is compatible with the critical approximate correctors needed for a finite positive Abel response.

The [complete translation-family calculation](../work/translation-charge-family.md) optimizes every conserved $H_Nf(T_N)$ with odd momentum dependence. Its exact susceptibility floor has asymptotic size $16g^2S_N4^{-N}/\chi$, with $S_N\sim N^2\varphi(N)/3$. Thus optimizing all translation powers improves a polynomial prefactor and preserves exponential decay. More generally, for every fixed energy degree $d$, the optimized current projection onto all $(H_N/\sqrt N)^r\sin(mP)$, $0\le r\le d$, is at most $C_dN^{d+1}2^{-4N/3}$. The proof combines permutation-cycle traces with a uniformly conditioned finite Gaussian moment Gram matrix; coefficients may vary arbitrarily with system size. This excludes these entire witness families from detecting nonvanishing thermodynamic current weight. Arbitrary energy spectral resolution, which can encode finite-ring current diagonals, is not controlled.

The [growing-degree theorem](../work/growing-energy-degree.md) makes that conditioning quantitative through weighted overlap-forest counts and normalized Hermite polynomials. For every $c<0.1001278766$, it allows degree $d(N)\le c\log N$ while bounding the optimized witness by $\exp[-(4\log2/3)N+c(\log N)^2+O_c(\log N)]$. Explicit finite-size conditions accompany the asymptotic statement. This is a sufficient controlled degree range, not an optimal threshold or a conclusion about arbitrary spectral filters.

## Transfer limitation

The [critical-corrector transfer estimate](../work/critical-corrector-transfer.md) makes the source-only limitation quantitative. With $d=4\sin^2(k/2)$ and $\eta_*=2/T+2\sqrt d$, it proves

$$
\|e^{iTL_k}p-p\|^2
\le4M_q(0,\eta_*)[dT+d^{3/2}T^2].
$$

If the zero-momentum response were uniformly bounded near zero, energy would therefore remain frozen for $T=o(|k|^{-3/2})$. That boundedness is not proved here. A general corrector residual rate $E(A)=O(A^{-\gamma})$ gives the corresponding exponent $2-1/(\gamma+1)$; the finite positive Abel-response class has the critical exponent $\gamma=1$.

The [sharp comparison family](../work/critical-transfer-counterexample.md) has Gaussian zero-momentum source correlation, zero source atom, and a bounded analytic perturbation, yet develops a normalized cosine limit at the $|k|^{-3/2}$ scale along a sequence. A source-visible bath band of weight $O(k)$ becomes exactly resonant; the remaining inverse-square spectral integral is only $O(k^{-1})$, allowing an explicit proof that the two resulting energy modes carry asymptotically all the weight. Even-momentum and periodic nilpotent variants retain the obstruction. These are abstract families, not Ising generators. They show that the critical source approximation by itself cannot reach the required diffusive time scale.

The [sharp Abel perturbation estimate](../work/abel-perturbation-bound.md) describes that loss directly. If $m_0(\rho)\le C$ for every $\rho>0$, then $|\langle u,v\rangle|^2\le2C\|v\|\|K_0v\|$. Consequently every selfadjoint perturbation of norm at most $\Delta$ satisfies

$$
m_k(\eta)\le C\left[\sqrt{1+(\Delta/\eta)^2}+\Delta/\eta\right],
\qquad
\|\mathbf1_{[-r,r]}(K_k)u\|^2\le2C(r+\Delta).
$$

The Abel constant is attained by a two-level example. For the actual chain, $\Delta\le2s$, $s=\sqrt d$. Under the unproved global bound $M_q(0,\rho)\le D_+$, the normalized energy measures rescaled by $s^{3/2}$ are asymptotically tight, and every limiting probability measure has second moment at most $4D_+$. This describes the borderline scale without identifying its profile. The allowed $O(|k|)$ source resonance weight remains too large to control the diffusive frequency window.

A [second source corrector](../work/vertex-corrector-transfer.md) specifies additional information sufficient to go further. Suppose selected first correctors satisfy $\eta\|a_\eta\|^2+\eta^{-1}\|u-iL_0a_\eta\|^2\le C_1$. For the fixed derivative $V=\partial_kL_k|_0$, impose the source-family estimate

$$
\eta\left\langle Va_\eta,\frac{\rho}{\rho^2+L_0^2}Va_\eta\right\rangle\le C_2
$$

uniformly for small $\eta,\rho$. Equivalently up to constants, the descendant spectral mass obeys $\eta\|\mathbf1_{[-r,r]}(L_0)Va_\eta\|^2\le Cr$. Two exact integrated identities then give uniform energy freezing for $T=o(|k|^{-7/4})$. The analytic difference between the full momentum vertex and $\operatorname{sgn}(k)V$ contributes a smaller explicit remainder. Canonical first correctors remove the known energy component by parity; other invariant components must remain in the condition. The Gaussian dyadic example has descendant cost of order $\eta^{-2}$ at $\rho=\eta$, violating the required $O(\eta^{-1})$ bound even though its initial source is regular. Thus the new hypothesis isolates a real obstruction. It is unproved for the Ising chain and would still stop short of diffusion.

The actual Ising vertex admits a further [bounded gauge reduction](../work/boundary-descendant.md). Let $\Gamma$ select anchored words beginning with $X$ or $Y$. Then

$$
e^{-ik\Gamma}L_ke^{ik\Gamma}
=L_0+\sin k\,\mathsf T+(\cos k-1)\mathsf F,
\qquad \mathsf T|Yw\rangle=-2g|Zw\rangle,
\quad\mathsf T|Zw\rangle=-2g|Yw\rangle,
\quad\mathsf T|Xw\rangle=0.
$$

Both rotated vertices preserve support. The energy vector changes by $O(k)$, uniformly harmless for every time scale, while its first source becomes $v=YZ+hY=-u-\delta_0X/2$. Choosing $a'_\eta=-a_\eta-X/2$ gives residual $-r_\eta$ and exactly $\mathsf Ta'_\eta=-\mathsf Ta_\eta$. Thus the sufficient dynamical estimate can be narrowed to $\eta m_{\mathsf Ta_\eta}(\rho)\le C$ only on $\eta^2\le\rho$. The transfer proof uses parameters in that wedge and retains the cosine vertex. A full-axis estimate would impose additional invariant orthogonality that is unnecessary for this conclusion. An alternative original-gauge family also removes the even-reflection current component by a bounded local primitive. These are exact simplifications of the missing estimate; none supplies its low-frequency bound.

The subsequent [balanced reduction](../work/balanced-descendant.md) identifies and removes a further unnecessary component. Write $\mathsf T_\pm=(\mathsf T_L\pm\mathsf T_R)/2$ and $D=(N+\Gamma_L+\Gamma_R-3)/2$, where $N$ is word span. Then $\mathsf T_+=-[D,\delta_0]$. For the canonical physical-current corrector, an exact positive Ward identity gives

$$
m_{\mathsf T_+a_\eta}(\eta)
\ge\frac{\eta^2\langle R_\eta j,D R_\eta j\rangle^2}{m_j(\eta)}.
$$

If the initial current response stays positive, the earlier full first-letter condition would force the normalized resolvent's mean span to be only $O(\eta^{-1/2})$. This growth law is not proved or needed. Exponential span estimates justify the unbounded-operator identity at every fixed frequency; they do not provide a uniform bound.

An exact unitary instead leaves only $C=\mathsf T_-$ as the first vertex:

$$
\widehat L_k=L_0+2\sin(k/2)C
+(\cos(k/2)-1)\mathsf F_\Sigma,
\qquad
E_k=ZZ+\cos(k/2)(gX+hZ),
\qquad
\widehat L_kE_k=-2\sin(k/2)j.
$$

Here $\mathsf F_\Sigma$ includes the correction for coincident endpoints on one-site words. The correlation is exactly $S(k,t)=\langle E_k,e^{it\widehat L_k}E_k\rangle$, so neither the moving density nor its susceptibility is approximated. A critical first family for the fixed physical current $j=g(YZ-ZY)$ now needs only $\eta m_{Ca_\eta}(\rho)\le C_-$ on $\eta^2\le\rho$. This still implies only conditional freezing below $|k|^{-7/4}$. The remaining descendant is reflection even and odd in $Y$, orthogonal to the initial current cyclic space and completed thermal sum. Its separated current-energy difference has an exact relative-continuity identity, but the needed separation-tail estimate is unknown.

Discrete symmetries do not by themselves supply the missing bound. The [new slow-vector construction](../work/odd-current-slow-sector.md) combines finite opposite-frequency packets with a conserved energy marker and smooth, well-separated gap windows. It produces normalized odd-$Y$, reflection-even vectors $v_n$ with $\|L_0v_n\|\to0$ and $\|Cv_n\|^2\ge g^2(1+h^2)/\chi$. Thus, on the even-$Y$, reflection-odd input sector $P$ of a first current corrector,

$$
\left\|PC\frac{\rho}{\rho^2+L_0^2}CP\right\|
\ge\frac{g^2(1+h^2)}{\chi\rho}.
$$

The packet normalization and all six anchor-shift errors are controlled exactly. No spectral density or diffusion assumption is used. This excludes uniform balanced-channel control even in the correct symmetry sector, but leaves the selected first-corrector equation untested.

Nor can that channel be removed by selecting every primitive in its kernel. The [local vertex witness](../work/vertex-kernel-obstruction.md) gives $\delta_0j=2hC(XY+YX)$, hence $Ca=0$ implies $\langle j,\delta_0a\rangle=0$ and $\|j-\delta_0a\|^2\ge2g^2$ at every support. A family with vanishing current residual must instead have $\liminf\|Ca\|\ge g^2/(\sqrt2h)$. The exact rational contraction retains the full local commutator. This positive norm does not imply large low-frequency mass.

For construction, a [coupled certificate](../work/descendant-certificate.md) optimizes

$$
J_\lambda(a,b)=\eta\|a\|^2+\eta^{-1}\|j-\delta_0a\|^2
+\lambda\eta\left[\rho\|b\|^2+\rho^{-1}\|Ca-\delta_0b\|^2\right].
$$

It has a matching dual and an exact gap of four first-order defect squares, retaining every exterior commutator term. Pointwise transfer permits selecting both trials anew at each parameter pair, so this approach avoids approximating a prescribed canonical first corrector. A separate three-pair stationary certificate handles that canonical question and removes linear first-corrector error. Retained small-frequency current enclosures have overly broad conservative error budgets for the latter method near $\rho=\eta^2$, so the subsequent implementation uses the flexible joint problem. A uniform bound on selected $J_\lambda$ remains an unproved source-specific target.

The [single-curve estimate](../work/joint-transfer-curve.md) removes another unnecessary uniformity requirement. With $s=2|\sin(k/2)|$, it suffices to bound

$$
K(s)=\inf_{a,b}J_1(a,b)\big|_{\eta=s^{3/2},\ \rho=s}.
$$

This one bound also supplies initial current criticality. The exact displacement estimate is

$$
\sup_{|t|\le T}\|(e^{it\widehat L_k}-I)E_k\|^2
\le K(s)\left[s^{1/2}(2+gs^2T)^2
+s^{3/2}(2+4gsT)^2+2s^{7/2}T^2\right].
$$

Hence bounded $K(s)$ would give freezing for $T=o(s^{-7/4})$, with no bound required elsewhere in the two-frequency wedge. It remains weaker than diffusion. A [positive Schur formula](../work/joint-source-schur.md) identifies the exact adjustment of the canonical first vector. Using the local identity $\delta j=2hC(XY+YX)$, uniform joint cost becomes an $O(\eta)$ stability condition for one fixed local-source matrix element under a positive penalty. Its scalar coefficient tends to zero, but its resolvent is singular; ordinary perturbation norms do not prove that stability.

The [complete sparse implementation](../work/joint-descendant.md) now certifies this joint minimum with independently selected primal and dual trials. At support eight, with outward-rounded endpoints,

| $(\eta,\rho)$ | Certified joint minimum $\mathcal J_1$ |
| --- | --- |
| $(1,1)$ | $[2.158360420985,2.188178777958]$ |
| $(8/27,4/9)$ | $[2.551900156215,4.712320362025]$ |

The second point lies exactly on $\rho=\eta^{2/3}$. A support-six unit-point reference is also retained. Every case saves and exactly reloads all four joint trials and the two sequential comparison trials, with full exterior residuals. These quantities are joint variational costs, not memory values or diffusion coefficients. Joint selection modestly improves all three same-support sequential pairs. At the unit point it also certifiably reduces the response of the selected descendant source, rather than merely its numerical upper bound. Comparison with the existing current certificate proves an unrestricted extra joint cost in $[0.062433581775,0.101996691864]$. The Schur secant inequality then gives a separate canonical descendant enclosure $H_{\rm can}(1,1)\in[0.062433581775,0.901650756076]$, without another source solve. At the smaller point, the support-eight upper cost splits into $4.63933494648$ from the initial corrector and $0.07298541554$ from its weighted descendant; its broad enclosure does not demonstrate descendant divergence.

The [complete support-ten continuation](../work/joint-support-continuation.md) improves the same curve-point enclosure to

$$
\boxed{J_{\min}(8/27,4/9,1)\in
[2.908768494619667,\ 4.296103884324224].}
$$

Both endpoints improve, reducing the width by 35.78%. The selected primal now contributes $4.20249671247$ from the initial pair and $0.09360717185$ from the weighted descendant. The coupled first-equation defects account for 99.29% of the gap reduction and 95.95% of its remaining width; this block includes the coupling $Cy$ and is not an ordinary current-only certificate. One exact deletion of only newly added span-nine/ten coefficients of weight at least five raises the selected primal cost by $1.09438$, with all other coefficients fixed. It establishes their usefulness in this pair, not a lower bound after reoptimization. The four rational trials passed archive readback with exterior span eleven; the run took 101 seconds and 2.60 GB. Since $a$ and $Ca$ changed, the earlier span-eight fixed-source remainder intervals below do not apply to this new source.

There is now a positive analytic result for part of that descendant sector. For $r\ge4$, let $P_r=e_0e_r$ and $\mathcal D_r=j_0e_r-e_0j_{r+1}$. Their exact continuity difference is $\delta_0P_r=\mathcal D_r-\mathcal D_{r-1}$. The [relative-current theorem](../work/relative-current-bound.md) proves

$$
\boxed{\sup_{\rho>0}m_{\mathcal D_r}(\rho)\le2g\chi^{3/2}.}
$$

Exact static Gram bounds control the two packet maps by $\chi$ and $2g\sqrt\chi$. Applying a discrete trace inequality to $\langle\mathcal D_{r+n},w\rangle$ yields the homogeneous source inequality needed for the displayed Abel bound. Each fixed $\mathcal D_r$ therefore has zero invariant weight, linearly bounded low-frequency spectral mass, and integrated norm squared at most $10g\chi^{3/2}T$. A triangular sum of the local $P_r$ gives explicit critical correctors with support of order $1/\rho$. No transport or mixing assumption enters these results.

The same bound controls packets by $2g\chi^{3/2}\|f\|_1^2$, and a zero-sum packet is an exact time derivative with Abel cost at most $\rho\chi^2\|F\|_2^2$, where $F$ is its discrete primitive. The new local inverse described below improves the forced bounded $XY+YX$ component's weighted cost to $O(\eta^{5/3})$ on the single curve. Uniform estimates for the larger descendant remain missing.

The [contact completion](../work/relative-current-contact.md) substantially strengthens the fixed-source conclusion. Define centered Jordan products $P_r=\{e_0,e_r\}/2$ at overlapping separations and use the same Hermitian convention for $\mathcal D_r$. Then $\mathcal D_{-1}=-\mathcal D_0$ closes the relative continuity equation at its finite boundary, giving

$$
\boxed{\mathcal D_r=\delta_0B_r,
\qquad B_r=\frac12P_0+\sum_{m=1}^rP_m,
\qquad r\ge0.}
$$

Every fixed source therefore has $m_{\mathcal D_r}(\rho)\le\rho\|B_r\|^2$, spectral mass at most $\epsilon^2\|B_r\|^2$ in $[-\epsilon,\epsilon]$, and integrated-evolution norm at most $2\|B_r\|$ at every time. Its primitive norm squared grows at most linearly with separation. The earlier constant $2g\chi^{3/2}$ remains useful because it is uniform in separation; the earlier spatially extended corrector was not optimal for fixed $r$. Eleven exact contact checks support the explicit formulas, while translation and the Leibniz identity prove them at every separation.

A [Dirichlet Green comparison](../work/relative-current-green.md) preserves cancellations across a general coefficient packet. On the half-line indexed by $r-4$, let $\Delta_D$ be the discrete Dirichlet Laplacian, $A^2=4g^2\chi$, and $B^2=\|B_4\|^2+\chi^2$. Then

$$
m_{\mathcal D f}(\rho)
\le\left\langle f,
\left(\frac\rho{A^2}I+\frac{\Delta_D}{\rho B^2}\right)^{-1}f
\right\rangle.
$$

The contact supplies the boundary value needed for this positive-form bound. Square-summable cumulative coefficients have an exact quasilocal primitive and cost at most $\rho B^2\|F\|_2^2$, without a zero-sum restriction. The massive Green kernel also handles coefficients outside that class. This coefficient-space estimate is not a uniform bound on the entire balanced source sector.

The [actual endpoint reduction](../work/stress-channel-reduction.md) uses $\delta a=j-r$ to identify what remains within the channel:

$$
\Pi_{\mathcal D}Ca
=\mathcal D G^{-1}\mathcal H^\dagger a
+\delta\mathcal A a+\mathcal E r.
$$

Here $G=\mathcal D^\dagger\mathcal D$ and the stress packet $\mathcal H$, primitive map $\mathcal A$, and residual map $\mathcal E$ are explicit and bounded. The half-line Gram commutator produces a rank-one boundary term; its local contact primitive is retained. Under a first critical bound, the derivative and residual terms change the weighted Abel square root by only $O(\eta^{1/3})+O(\eta^{2/3})$ on the transfer curve. Adding the four contact directions also gives a bounded primitive map. The exact local inverse below removes the forced vector without a fixed-source error, yielding a bounded self-adjoint map $W$ with $C=W+\delta Q-Q^\dagger\delta$ and $Q^\dagger j=0$. Thus $Ca=Wa+\delta Qa+Q^\dagger r$, with an $O(\eta^{1/3})$ weighted square-root error. The remaining response is unknown; its stress and complement parts need not be bounded separately if their dynamic cross term is retained.

The [saved-source decomposition](../work/relative-current-projection.md) now evaluates both the separated and contact-completed orthogonal projections for all six selected first correctors. It uses the exact quadratic-field half-line inverse, including its alternating geometric tail, and a rank-four contact Schur complement. The separated channel captures only 0.67–5.84 parts per million of the selected squared norms; completion raises that to about 8.1–9.7%. The forced $XY+YX$ component accounts for about 44–49% at unit parameters and 29–30% at the curve point. After removing both pieces, roughly 42–47% and 60–61%, respectively, remain. Primitive bounds control the projected sources, but combining all pieces by valid Abel triangle inequalities does not improve the existing direct descendant certificates. These are static finite-trial diagnostics, not evidence that a particular component dominates the limiting response.

The local question left by that decomposition is now resolved by an [explicit inverse](../work/local-source-inverse.md). For $v=XY+YX$,

$$
\boxed{\delta a_v=v,\qquad
a_v=\frac{Z}{3g^2}+\frac{XZ+ZX}{6g}+\frac{YY}{3h}
+\frac{2g^2+h^2-2}{6g^2h}ZZ-\frac{ZXZ}{3gh}.}
$$

The known relation between $v$ and $ZYZ$ then gives an exact span-three primitive for the latter as well. Their primitive norm squares are about $0.328636011070$ and $0.213094998422$. Both sources have zero invariant weight, Abel response $O(\rho)$, and bounded integrated evolution. The identities hold algebraically for nonzero $g,h$; five rational checks retain every exterior term, and a six-word elimination proves that span two cannot suffice. Together with the elementary inverses of $Y$ and $YZ+ZY$, this gives a bounded right inverse on a four-dimensional local block. Its projected descendant cost is $O(\rho)$ under the first critical norm bound, even when the contact coefficients grow.

The [three-$Y$ extension](../work/yyy-source-inverse.md) adds an exact primitive of minimal span four. Put $c=g^2+h^2-1$, $d=g^2+2h^2-2$, and

$$
A=ZXXZ-gYXY+h(XXZ+ZXX)+2h(YYZ+ZYY)+2hZZZ.
$$

Then

$$
\boxed{a_{YYY}=\frac{A-c(YY+ZZ)+h^2XX+4gh\,a_z+2hd\,a_v}{10gh},
\qquad \delta a_{YYY}=YYY.}
$$

Its squared norm is about $0.125961075274$. The formula holds for every nonzero $g,h$; an exterior-row argument proves that no span-three primitive suffices. It also resolves the actual local vertex image $C(YYZ-ZYY)=2g(YYY-ZYZ)$. The five-dimensional block $\mathcal F_5=\operatorname{span}\{Y,YZ+ZY,v,ZYZ,YYY\}$ has a right inverse $R_5$ with $\|R_5\|^2\le0.694700609843$. Thus, if $\eta\|a_\eta\|^2\le C_1$,

$$
\eta m_{P_{\mathcal F_5}Ca_\eta}(\rho)
\le4g^2C_1\|R_5\|^2\rho.
$$

This entire finite block can be removed by a bounded finite-rank derivative correction. The statement does not control arbitrary low-weight words with large separation.

The [complete short-source classification](../work/local-source-range.md) identifies the exact finite-local inverse range inside the thirteen-dimensional odd-$Y$, reflection-even source space through span three. It has dimension ten. The missing coordinate directions are $XIY+YIX$, $XYX$, and $XZY+YZX$; an energy-orthogonal right inverse on the image has squared norm below $1.327610522718$. The all-finite-span statement has a separate analytic bridge: the published top-row elimination, with its reflection-even palindrome closure, uses only output spans $L+1,L,L-1$. These rows vanish for this inhomogeneous source when $L\ge5$, forcing every possible finite primitive to have span at most four. The complete rational matrix retains all exterior rows through span five and then gives the stated range. This is not inferred merely from absence of finite conserved charges.

In particular $C(XIZ-ZIX)=g(XIY+YIX)$ and $C(XZZ-ZZX)=g(XZY+YZX)$ reach two excluded directions, while $XYX$ is orthogonal to the vertex range. No larger finite local primitive removes those two accessible sources; a quasilocal inverse or a direct spectral estimate remains possible. The ten-dimensional controlled block is an analytic extension, and the response archives below still use their original five-source projection. Its joint projection with the relative-current channel must also account for the dependency $D_0\in\mathcal F_{10}$.

The [opposite-sector classification](../work/adjoint-short-source-range.md) tests a different way to remove those sources: bounding their coefficients directly from the first equation. Put $p_1=XIZ-ZIX$, $p_2=XZZ-ZZX$, $\ell=XYY-YYX$, and $r=j-\delta a$. No nonzero combination of $p_1,p_2$ has a finite-local primitive either. The complete short adjoint derivative range has dimension four, and it implies

$$
P^{\rm span}_{\le3}a
=a_*+\alpha p_1+\beta(\ell+p_2)+e,
\qquad \|e\|\le\kappa_{\rm adj}\|r\|,
$$

$$
a_*=-\frac g{2h}(XZ-ZX)
-\frac{g^2}{4h}(XXZ-ZXX+YYZ-ZYY),
\qquad
\kappa_{\rm adj}^2=\frac18+\frac{g^2+3}{8h^2}+\frac1{4g^2}.
$$

Four short coefficient combinations are therefore bounded by the first equation at every support. Modulo $\mathcal F_{10}$ and the controlled residual error, the short descendant is exactly $g\alpha q_1+g\beta q_2$, where $q_1=XIY+YIX$ and $q_2=XZY+YZX$. The first critical norm alone still permits these two coefficients to grow as $\eta^{-1/2}$. The finite-adjoint argument does not bound them or prove that they diverge.

The [fixed-source remainder calculation](../work/relative-remainder-response.md) addresses spectral response directly. For the saved joint first trials, let $w=(I-\Pi_{\rm all}-P_v)Ca$. Complete support-eight response trials give

| Fixed first trial | Certified $\eta m_w(\rho)$ |
| --- | --- |
| Unit point | $[0.0307544195074011,0.0328112435088977]$ |
| Curve point $(8/27,4/9)$ | $[0.0308968976085820,0.0555871429080468]$ |

The source is nonlocal: its geometric tail has nonzero norm beyond the numerical right-side support. The exact certificate uses its full quadratic-field norm and an inner-product oracle, so no source cutoff or derivative of the source is needed. Four response pairs, including a variant retaining $v$, passed self-contained source-oracle and trial readback. The original first trials were unchanged. These are two fixed-source responses, not a bound for their small-frequency family.

The [enlarged projection](../work/local-remainder-response.md) removes the local block jointly with the entire relative-current channel: $w_F=(I-\Pi_{\mathcal D_{\rm all}+\mathcal F_5})Ca$. The contact directions and local sources overlap, so sequential orthogonal subtractions would give the wrong source. The exact finite Schur block now has rank nine, coupled to the same infinite half-line tail. With the same two first trials and support-eight response spaces,

| Fixed first trial | Certified $\eta m_{w_F}(\rho)$ | Squared remainder norm |
| --- | --- | --- |
| Unit point | $[0.0153543051293863,0.0170460461690964]$ | $0.1778114555$ |
| Curve point $(8/27,4/9)$ | $[0.0234766342022648,0.0475625310850116]$ | $1.0528312945$ |

The larger controlled space captures about 60% and 45% of the old remainder's squared norm. At the unit point its response upper bound is below the old lower bound, proving a strict response decrease. At the curve point the intervals overlap; only the certified upper bound improves. Both new exact source oracles and response pairs passed archive readback, retaining their infinite tails. Hilbert orthogonality does not eliminate dynamical cross terms, and no limiting statement follows from these two points.

The [complete known-channel comparison](../work/known-local-source-isolation.md) now applies the larger $\mathcal F_{10}$ projection to both saved curve-point first trials. Define $f_R=(I-\Pi_{\mathcal D+\mathcal F_{10}})Ca_R$, with first support $R=8,10$. Both response problems use complete support ten and exterior derivatives through eleven; the fourteen-coordinate source Schur block has rank thirteen and retains its exact dependence and infinite tail.

| Saved first support | Certified $\eta m_{f_R}(\rho)$ at $(8/27,4/9)$ | Squared remainder norm |
| --- | --- | --- |
| Eight | $[0.0225205012749613,0.0338505692801482]$ | $0.7496984854$ |
| Ten | $[0.0347076406524353,0.0581910785818927]$ | $1.2926773104$ |

The intervals are disjoint: the second response exceeds the first by more than $0.0008570713722872$. Thus lowering the selected initial cost did not also lower this remainder response. The local $q_1,q_2$ part has squared norm about $0.05349$ and $0.06319$, respectively; most static norm remains at span at least four. Both low- and high-weight remainder norms increase, so the spectral increase cannot be assigned to high weight alone. In particular the projected $q_2$ coefficient receives both $D_1$ and $D_2$ corrections, and the span-at-least-four component is not separately orthogonal to the relative-current channel. All four response trials passed exact archive readback; the two-case run took 168 seconds and less than 1.66 GB.

The [nonlocal recurrence](../work/short-source-recurrence.md) gives exact alternative sources,

$$
q_1=\delta B_1+\frac1g(ZYIZ+ZIYZ),\qquad
q_2=\delta B_2+\frac1g(ZYZZ+ZZYZ),
$$

with explicit finite $B_i$. Their Abel square roots differ from those of the four-site insertion sources by at most $\sqrt\rho\|B_i\|$. This transfers the spectral question without resolving it. A unique exterior Pauli coefficient excludes an exact inverse in the completed energy-pair channel plus any finite primitive. A scalar $XZ^nX$ string recurrence also leaks into independent interior-$Y$ words; even with the local image added, its residual-squared floors are about $1.28523$ for $q_1$ and $1.41524$ for $q_2$. More general coupled strings and Hilbert-space primitives remain open.

## Local coefficient and spectral criterion

Let $Ue_i=p_i/\sqrt2$, $Ve_i=q_i/\sqrt2$. These are isometries, and the actual vertex satisfies $CU=gV$, $CV=gU$. Thus the bad local component of any selected descendant is $gVU^\dagger a$. The [canonical coefficient criterion](../work/excluded-source-spectral-criterion.md) assumes first-current criticality and only the punctured two-input spectral bound

$$
U^\dagger\mathbf1_{\{0<|L_0|\le r\}}U\le C_Pr^\gamma I_2.
$$

For the canonical first corrector, $c_\eta=U^\dagger a_\eta$ then grows at most as $\eta^{(\gamma-1)/2}$ for $\gamma<1$, logarithmically for $\gamma=1$, and stays bounded for $\gamma>1$. Consequently any $\gamma>2/3$ makes $\eta m_{gVc_\eta}(\eta^{2/3})\to0$ even with the worst-case output response $1/\rho$. Input invariant components do not contribute to this canonical vector. The hypotheses remain unproved, and arbitrary jointly selected correctors can carry additional invariant components.

The weaker sufficient test $\eta^{1/6}\|c_\eta\|\to0$ has a quantitative finite-ring version. For the corresponding canonical overlaps $c_{\eta,n}$ on a ring, outward span coupling $\beta_*=2\sqrt2$ gives, for $n>2R+2$,

$$
\|c_\eta-c_{\eta,n}\|
\le4\beta_*\|j\|\eta^{-2}
e^{-\operatorname{arsinh}(\eta/(4\beta_*))(R-3)}.
$$

Choosing $n=O(\eta^{-1}\log(1/\eta))$ with the explicit constant in the note preserves the sufficient coefficient test. This is an analytic bridge, not a feasible asymptotic diagonalization proposal. Reflection combined with complex conjugation removes selected finite-ring diagonals but does not bound near-zero off-diagonal sums or degenerate blocks. No positive spectral exponent follows from that symmetry.

The [energy-polarization identity](../work/two-input-polarization.md) provides an actual spatial target for those coefficients. With $u_i=p_i/\sqrt2$, let $E_i(x,t)=\tau(u_i\alpha_t(e_x))$ and $\mathcal P_i(t)=\sum_x(x-1/2)E_i(x,t)$. Exact continuity and reflection give

$$
c_\eta=-\eta\int_0^\infty e^{-\eta t}\mathcal P(t)\,dt,
\qquad
\mathcal P(t)=2\sum_{n\ge1}\mathcal A(n,t)-\mathcal A(1,t),
$$

where $\mathcal A_i(n,t)=\tau(u_i\int_0^t\alpha_s(j_n)\,ds)$ is the signed energy-transfer amplitude across a cut. Uniform $n^{-1}$ decay of this amplitude gives logarithmic coefficients; summable decay gives bounded coefficients, and decay faster than $n^{-5/6}$ suffices for the local transfer-curve test. The note retains both the finite-box seam and omitted current tail. Conservation fixes the total cross response but does not prove these spatial bounds. A periodic boost identity also retains an order-one seam after volume normalization.

The [isolated local vertex formula](../work/two-source-vertex-resolvent.md) distinguishes this transfer-curve control from diffusive memory. In the actual zero-momentum bath, switch on only $sC_b$ with $C_b=g(UV^\dagger+VU^\dagger)$. Write $P_\eta=U^\dagger(\eta-iL_0)^{-1}U$, $Q_\eta=V^\dagger(\eta-iL_0)^{-1}V$ on the energy-orthogonal space. Both matrices are positive by parity. The exact response increment is

$$
m_j^b(s,\eta)-m_j(\eta)
=s^2g^2c_\eta^\dagger Q_\eta^{1/2}
(I+s^2g^2Q_\eta^{1/2}P_\eta Q_\eta^{1/2})^{-1}
Q_\eta^{1/2}c_\eta\ge0.
$$

The stronger diagonal condition $\eta m_{gVc_\eta}(\eta)\to0$ therefore preserves the joint current-memory limit for this isolated deformation. Bounded coefficients and zero output invariant weight suffice. Conversely, conditional nonzero output invariant weight has an explicit $z$-dependent contribution on $\eta=s^2z$, even when the same source has vanishing cost on $\rho=\eta^{2/3}$. The physical family also includes the complementary vertex, cosine term, and moving energy projection; their dressed finite matrix elements are not controlled by this unperturbed formula. It is not a full-chain diffusion theorem.

The [physical update](../work/physical-two-source-resolvent.md) now includes those terms exactly. Define the baseline bath by removing only $sC_b$ from $Q_k[L_0+sC+tF_\Sigma]Q_k$, with $t=\cos(k/2)-1$ and the actual moving $Q_k$. Let $R_*$ be its resolvent, $m_*=\langle j,R_*j\rangle$, and

$$
\begin{pmatrix}U^\dagger R_*U&U^\dagger R_*V\\
V^\dagger R_*U&V^\dagger R_*V\end{pmatrix}
=\begin{pmatrix}P&iT\\iT^{\mathsf T}&Q\end{pmatrix},
\qquad U^\dagger R_*j=a,\quad V^\dagger R_*j=i\beta.
$$

Here $P,Q$ are positive real matrices and $T,a,\beta$ are real. The last two quantities that vanished by zero-momentum reflection, $T$ and $\beta$, are retained. Put $\lambda=sg$, $A=I+\lambda T$, $H=A^{\mathsf T}P^{-1}A+\lambda^2Q$, and

$$
E_0=\min_u\left[\|P^{-1/2}(a-Au)\|^2+\lambda^2\|Q^{1/2}u\|^2\right],
\qquad
B_{\rm eff}=\lambda^2\beta^{\mathsf T}H^{-1}\beta,
\quad B=\beta^{\mathsf T}Q^{-1}\beta\le m_*.
$$

The exact four-dimensional update has a positive two-dimensional Schur representation and yields

$$
\boxed{|\mathcal M-\mathcal M_*|
\le\frac{E_0+B_{\rm eff}+2\sqrt{BE_0}}{\|E_k\|^2}.}
$$

Bounded baseline current response together with $E_0,B_{\rm eff}\to0$, uniformly on $\eta=s^2z$ for compact positive $z$, therefore transfers a baseline memory limit to the full physical memory. No inverse of $A$ is required for this statement. The baseline limit and these selected vanishing estimates are unproved. Unlike the isolated update, the physical correction can have either sign.

The [chiral stationary certificate](../work/chiral-response-certificate.md) makes the dressed matrices computable with rigorous finite-trial errors. For sources $F$ of fixed $Y$ parity, $D=\eta-\delta$, trial columns $X$, and full residuals $\mathcal E=F-DX$, the signed Hermitian response matrix has exact error $\mathcal E^\dagger S D^{-1}\mathcal E$, bounded in Loewner order by $\pm\mathcal E^\dagger\mathcal E/\eta$. A paired resolvent identity then bounds the memory difference from current–local form factors, instead of subtracting two broad scalar enclosures. The full residual Grams retain correlations between the four local sources.

The [single actual-chain calculation](../work/dressed-local-vertex-computation.md) uses $\tan(k/2)=1/2$, $\eta=4/5$, and common support eight with all span-nine residuals:

| Physical symmetric-density bath | Certified memory |
| --- | --- |
| Full bath | $[0.5516760553121832,0.5801318342961605]$ |
| Only $C_b$ removed | $[0.5510066520468999,0.5796350746621101]$ |

The stronger paired enclosure is

$$
\boxed{\mathcal M-\mathcal M_*
\in[-0.0039163728856792,0.0050751652896876].}
$$

Its magnitude is below 1% of the certified full memory at this point, but the sign remains unresolved; the positive stationary center is not a certified positive effect. The dressed current–$q_1$ form factor is certified nonzero in both baths. These physical memories use the moving-density norm $16112481/5000000$ and are distinct from the earlier finite-momentum fixed-$q$ memory. Gaussian-rational gauge coordinates preserve the entire cosine vertex and one-site correction. All sources, trials, form matrices, and residual Grams passed exact archive readback; the run took 43 seconds and less than 1 GB. No second momentum or support increase was used.

The [selected-cost postprocessing](../work/physical-selected-cost-certificate.md) uses those saved matrices alone to certify

$$
E_0\in[0.0000114979302683382,0.00462485232681871],
\qquad
B_{\rm eff}\in[0.000116690660695399,0.00642297483552825].
$$

These are current-response costs before division by the density norm. Correlated residual information excludes a zero two-component input form factor even though its individual entry disks contain zero, so the lower bound on $E_0$ is strictly positive. The matrix enclosure also gives uniform invertibility of the finite $A$ throughout this point's uncertainty set. No new solve or generator action was used. Positivity at one momentum does not decide whether either cost vanishes in the joint limit, and their interference leaves the memory-difference sign unresolved.

The [dressed-resonance comparison](../work/dressed-source-symmetry-counterexample.md) explains why the extra estimates cannot be inferred from the earlier input conditions. Its finite core has a gapped atomless input $U$, identically zero initial selected coefficient, and an isolated contact with zero current effect. The complementary vertex nevertheless rotates both current and input into bath zero modes, which the contact couples at order $s^2$. It preserves the balanced symmetries, exact sine/cosine form, moving density norm, current norm, and density continuity. Adding a Gaussian current sector makes the initial response tend to $D_0>0$, yet the two joint bath responses are

$$
D_0+\frac{C_f}{z},\qquad
D_0+\frac{C_fz}{z^2+\Omega^2}.
$$

Here $E_0=0$ while $B_{\rm eff}$ has a nonzero limit, so the sharper selected condition also fails. The normalized density limit differs from every single heat-kernel resolvent. This is a comparison family, not the Ising generator. Its output atom is deliberately retained and is not asserted for the chain. It shows that positive initial Green–Kubo response, input Hölder regularity, exact symmetry, and continuity do not by themselves establish the dressed source estimate. The finite core passed 25 symbolic checks; the Gaussian extension is analytic.

## Output spectral weight

The [actual output-source calculation](../work/output-atom-certificate.md) constrains that invariant mechanism quantitatively. With $V=(q_1,q_2)/\sqrt2$ and the full invariant projection $P_0$, one complete support-ten calculation at zero momentum gives

$$
\boxed{0\preceq W:=V^\dagger P_0V\preceq G_{E,*},\qquad
\|W\|\le0.0111031337616723,}
$$

$$
G_{E,*}\simeq
\begin{pmatrix}
0.006878818390969316&-0.004718029518626801\\
-0.004718029518626801&0.005833687570932409
\end{pmatrix}.
$$

The matrix inequality is a Loewner bound, not an entrywise constraint on the unknown atom. It applies to every normalized coherent source combination. The largest-eigenvalue direction of the residual bound is approximately $0.7450121V_1-0.6670509V_2$; it is not asserted to be an eigenvector of $W$. The same primitive and residual Grams give

$$
\boxed{\|V^\dagger\mathbf1_{[-0.01,0.01]}(L_0)V\|
\le0.0123352067335357.}
$$

The trial columns were selected at the single regularizer $\eta=0.1$. Every full commutator includes exterior span eleven. An exact two-column mixing improves their residual Gram without another solve, while retaining the changed primitive Gram in the window bound. The archive also contains independent matrix Abel lower/upper endpoints. All four original columns and the derived mixing passed exact readback; numerical selection took 40 seconds and peak memory was below 1.66 GB. The resulting upper bounds do not prove a zero atom, a positive atom, or a small-frequency exponent.

There is also an [analytic source-copy bound](../work/output-atom-observability.md) that requires no optimized trial. Five mutually orthogonal four-site copies of the two local sources agree with specified input combinations modulo exact finite derivatives. Bessel's inequality, or an explicit two-column primal construction, gives

$$
W\preceq M^{-1},\qquad
M=\begin{pmatrix}g^2+2+2h^2&3h\\3h&g^2+3+h^2\end{pmatrix}.
$$

This is an unconditional constraint on arbitrary Hilbert invariants. An infinite orthogonal-copy hierarchy with diverging source Gram would prove zero atom. To infer Abel regularity as well, its primitive Gram must be controlled: frame growth $M_N\succeq cN^bI$ and primitive cost $G_{X,N}\preceq CN^aI$ would give $\mu_V(\eta)=O(\eta^{(b-a)/(a+b)})$. No hierarchy with these growth bounds is established. A separate odd-$Y$, even-reflection row elimination improves the factorial tail constraint, but its reciprocal-square shell constants remain summable and do not exclude general Hilbert tails.

The subsequent [copy-transfer construction](../work/output-copy-transfer.md) closes an exact hierarchy through block Lanczos on the whitened two-column frame residual. Linear $Y$ parity removes every diagonal block. With positive nondeflated off-diagonal blocks $B_n$, its even steps obey

$$
A_0=I_2,\qquad A_n=A_{n-1}B_{2n-1}B_{2n}^{-1},\qquad
H_N=\sum_{n=0}^N A_nA_n^\dagger,
$$

$$
\boxed{W=M^{-1/2}\left(\lim_{N\to\infty}H_N^{-1}\right)M^{-1/2}.}
$$

The note also retains rank-loss constraints and explicit finite primitives, including their cross Grams. Thus closure itself is now available; the unproved step is growth of these paired transfer products. Locality bounds the size of individual blocks but does not provide the required lower growth. Multiplying the original source identities by a distant energy block transports a decorated input rather than the original source, and nested prefixes have correlated Grams that prevent the proposed accumulation of independent information.

The new [leading-word argument](../work/output-transfer-growth.md) removes the rank-loss uncertainty for the actual $U,V$ pairs and for this five-copy seed. A grading that increases by at most one under each commutator isolates unique outward Pauli paths. Their coefficients prove rank two at every block step and give explicit lower bounds on complete products $B_n\cdots B_1$. They also prove infinite rank of the endpoint map on these cyclic spaces. The alternating ratios $B_{2n-1}B_{2n}^{-1}$ remain uncontrolled; cumulative lower bounds cannot be divided to obtain the needed ratio bound.

The [finite-ring window theorem](../work/output-window-criterion.md) gives another exact route to the atom. Let $V_n$ contain the normalized translated source sums on an $n$-site ring. For every $r_n\to0$ with $nr_n\to\infty$,

$$
\boxed{V^\dagger P_0V
=\lim_{n\to\infty}V_n^\dagger\mathbf1_{[-r_n,r_n]}(L_n)V_n}
$$

in two-dimensional operator norm. Bounded span hopping gives a compact-time locality bridge, and positive Fejér filters give the shrinking-window sandwich. This includes all invariant vectors visible to the sources, not only finite conserved densities. A suitable vanishing bound on the source-weighted near-gap matrix elements would therefore exclude the atom; such a bound is not established. Simple finite-ring energy–momentum blocks remove exact diagonals but do not estimate the required near-gap weight.

The [fixed-algebra analysis](../work/odd-invariant-algebra.md) gives a separate quantitative route and prevents a change of Hilbert space from hiding the same gap. If $F_{\rm loc}(T)$ is the ordinary product-trace Gram of the local time-averaged output sources, locality gives

$$
F_\chi(T)\preceq C_NT F_{\rm loc}(T)+C_NT^{-N}I_2.
$$

Therefore $T\|F_{\rm loc}(T)\|\to0$ suffices to exclude the output atom, and a rate $F_{\rm loc}(T)=O(T^{-1-\gamma})$ yields susceptibility-window mass $O(r^\gamma)$. Ordinary source ergodicity alone does not pass through the unbounded spatial-sum map. In a real nearest-neighbor free-fermion spin chain, an explicit reflection-even, odd-$Y$ conserved density has integrable local autocorrelation $O(t^{-3})$ and local time-average norm squared $1/(6\pi T)+O(T^{-2})$, yet invariant susceptibility norm squared $3/32$. The actual words $q_1,q_2$ also have invariant matrix $I_2/4$ in a classical Ising comparison. These examples delimit deductions from realness, product trace, locality, and ordinary mixing; they do not describe the prescribed mixed-field chain.

## Source criterion for dressed stability

The [intermediate-scale theorem](../work/dressed-source-stability.md) now supplies a sufficient zero-momentum condition for the full physical local-vertex update. Define

$$
\mu_U(\epsilon)=\left\|U^\dagger\frac\epsilon{\epsilon^2+L_0^2}U\right\|,
\qquad
\mu_V(\epsilon)=\left\|V^\dagger\frac\epsilon{\epsilon^2+L_0^2}V\right\|.
$$

If the dressed baseline current response is bounded on $\eta=s^2z$, uniformly on compact positive $z$ intervals, then

$$
\boxed{\mu_U(|s|)\mu_V(|s|)\longrightarrow0
\quad\Longrightarrow\quad E_0,B_{\rm eff},\Delta\mathcal M\longrightarrow0.}
$$

The proof uses canonical source trials at the intermediate scale $|s|$, rather than expanding a resolvent in $s/\eta$. An exact rank-two lift handles the moving energy projection. Reflection makes one static cross term vanish, yielding $s^2\|T\|^2=O(\mu_U\mu_V)$; the selected Schur bounds then control both costs. The cosine term and projection contacts remain present. Ordinary bounded responses in both source pairs do not by themselves make their product vanish.

A finite-Hilbert-norm primitive for $U$, together with no atom in $V$, is a rate-free sufficient corollary. Suitable atomless source-window exponents whose sum exceeds two give another. A weaker alternative requires no input atom and bounded dressed output response, which can in turn follow from bounded zero-momentum output response and bounded ordinary norm of its selected corrector descendant. These hypotheses are unproved. The new finite atom upper bound does not replace a zero-atom conclusion, and the theorem does not establish the baseline joint limit.

The [anisotropic refinement](../work/anisotropic-source-stability.md) retains the two response matrices $\mathsf U_\epsilon,\mathsf V_\epsilon$ before taking norms. Under bounded baseline current response it suffices that

$$
\boxed{\|\mathsf V_\epsilon^{1/2}\mathsf U_\epsilon^{1/2}\|^2\to0,}
$$

equivalently $\operatorname{tr}(\mathsf U_\epsilon\mathsf V_\epsilon)\to0$. A weighted inverse controls the exact Schur terms without requiring a bounded unweighted inverse. This can allow complementary singular directions even when the norm product diverges. The angles are in the contact-label space and must be retained when changing source bases. Orthogonal rank-deficient atoms alone do not suffice: each atom pairs with the other local source's unavoidable $O(\epsilon)$ response, and an explicit finite chiral example has a nonvanishing correction despite orthogonal atom spaces.

For bounded source responses, [a more selective theorem](../work/bounded-source-stability.md) instead requires

$$
\mu_U(\epsilon),\mu_V(\epsilon)=O(1),\qquad
\boxed{\epsilon\|CA_\epsilon^X\|^2\to0
\quad\text{for either }X=U\text{ or }V.}
$$

Here $A_\epsilon^X$ is the zero-momentum canonical source corrector. The resulting conclusion is relative stability,

$$
|m-m_*|=o(1+m_*),
$$

so boundedness of either current-response family transfers to the other, and their finite memory limits agree. The proof chooses a slightly smaller intermediate source regularizer only for the selected pair. This condition allows its descendant norm to diverge as $o(\epsilon^{-1/2})$ and is weaker than requiring bounded descendant norm. Finite-rank vertex terms satisfy it automatically on normalized correctors; the unresolved content is the noncompact endpoint action.

The subsequent [actual endpoint theorem](../work/endpoint-kernel-low-frequency.md) identifies a strict limitation of this ordinary-norm route. At the prescribed $g,h$, five exact endpoint rows give

$$
\boxed{\|a\|\le K\bigl(\|\delta a\|+\|Ca\|+\|P_{\le3}a\|\bigr).}
$$

The proof uses the positive gaps $4(g-1)=8/5$ and $\operatorname{dist}(2h,\{-2,-1,0,1,2\})=191/1000$. Every extension, contraction, and short-span contact is retained. A closed-range argument removes the compact term on canonical vectors, without classifying possible localized joint zero modes. Consequently,

$$
\boxed{\epsilon\|CA_\epsilon^f\|^2\to0
\quad\Longleftrightarrow\quad m_{f-P_0f}(\epsilon)\to0.}
$$

If the full source response tends to $D>0$, then $\epsilon\|A_\epsilon^f\|^2\to D/2$ and the endpoint cost has a strictly positive lower limit. The derivative implication needed here follows from the Abel kernel itself. Thus the selected ordinary-norm condition cannot cover the positive-Abel regime of the actual chain. Compact endpoint action on a reducing cyclic subspace would also force a punctured spectral gap near zero. These are restrictions on that sufficient route, not failures of dressed stability: a large ordinary descendant norm can still have little low-frequency return.

The same endpoint frame gives a useful [auxiliary resolvent theorem](../work/endpoint-damping-resolvent.md). The joint estimate is uniform in real frequency after removing at most eighteen eigenmodes annihilated by $C$. Those possible modes are reflection even, while $j,U,V$ are automatically orthogonal to them through $Cq=-j$, $CU=gV$, and $CV=gU$. For every $\gamma>0$,

$$
\sup_{\omega\in\mathbb R}
\|(i\omega-\delta+\gamma C^2)^{-1}\|
\le2K+\frac{K^2(1+\gamma\|C\|)^2}{\gamma}
$$

on that complement. The proof includes surjectivity, not just a lower operator bound. This auxiliary damping acts on anchored fluctuation vectors; complete positivity or a physical noise realization is not claimed. Its allowed $O(\gamma^{-1})$ divergence does not control the noiseless hydrodynamic limit.

The necessity of additional information is concrete. A fixed bounded-operator comparison has atomless input and output responses both tending to $\pi/2$, positive finite initial current response, exact source annihilation, the balanced symmetries, and the prescribed moving-density identity. Nevertheless, at $\eta=s^2z$ its short contact changes the current response by

$$
\Delta m\longrightarrow
-\frac{(J_f^2\pi/8)\Omega^2}{z(z^2+\Omega^2)},
\qquad \Omega^2=\frac{g^2\pi^2}{8}.
$$

Hidden bath zero modes acquire source overlap under the remainder, although neither initial source has an atom. In this example both selected quantities $\epsilon\|C_{\rm rem}A_\epsilon^X\|^2$ tend to $\pi/4$, explicitly violating the sufficient condition. This is not an Ising counterexample; it shows why bounded atomless source responses and source annihilation cannot replace selected propagation control.

The [atomless-bath extension](../work/atomless-bath-comparison.md) now replaces each hidden zero direction by a fixed pair of frequencies $\pm x^p$, $p>2$. The continuum bath becomes purely absolutely continuous, and the full density-embedded generator has $\ker L_0=\mathbb Cq$. The same nonzero correction survives. Squared chiral blocks differ by a positive $x^{2p}$ term, so inverse monotonicity supplies a global upper bound; rescaling $x=s\xi$ and a Fatou squeeze supply the matching lower limit with all tails retained. At $x\asymp s$, these nonzero frequencies are still below the bath scale $s^2z$. Thus a unique conserved density and absence of every other zero-frequency atom are insufficient even with bounded source responses, initial positive finite current response, and exact moving-density continuity. The comparison has no claimed Ising Pauli realization.

The further [observable-bath construction](../work/observable-bath-comparison.md) also imposes joint generator/vertex coercivity with explicit constants. It adds gapped auxiliary pairs and a vertex that annihilates $U,V,j$. Eliminating those pairs changes either slow bath resolvent only by positive damping $\eta B_s$, with $0\preceq B_s\preceq s^2I/16$. An exact energy inequality bounds each response change by $(s^2/16)\sqrt{m_{\rm old}m_{\rm new}}$, so both previous bath limits and their nonzero difference survive. The selected ordinary cost tends to $5\pi/16$. Thus the qualitative endpoint-observability property itself is also insufficient; the unresolved return estimate must use additional properties of the actual Pauli dynamics.

The first [actual-chain postprocessing of this selected quantity](../work/output-descendant-cost.md) uses the previously saved output trial at $\epsilon=0.1$. Its trial cost matrix has norm $0.06495463828$, but the saved defects and Abel bound certify only

$$
0\le\chi_V(0.1):=0.1\|CA_{0.1}^V\|^2\le1.125393946336736.
$$

Thus the finite trial value does not closely identify the canonical cost. The exact endpoint spectrum $\{0,\pm g,\pm2g\}$ gives

$$
P_{C\ne0}=\frac14\left(\frac{5C^2}{g^2}-\frac{C^4}{g^4}\right),
$$

so the selected little-$o$ condition is equivalent to vanishing scaled canonical mass outside $\ker C$. Merely escaping every finite support does not imply this, and the actual endpoint theorem excludes it for a positive Abel limit. That initial postprocess applied only the endpoint map and used saved response matrices.

One subsequent [selected adjoint calculation](../work/output-descendant-selected.md) now gives a positive canonical lower endpoint at the same point:

$$
\boxed{0.0005489184574045\le\chi_V(0.1)\le1.125393946336736.}
$$

The short goal source uses $f=Q_0Cw$ and the already saved output resolvent trial. Its first stationary certificate still admitted zero. The [Cayley refinement](../work/canonical-descendant-certificate.md), based on $\|R_\epsilon-I/(2\epsilon)\|\le1/(2\epsilon)$, shifts the center by an exact residual cross term and quarters the error Gram. The corrected separation threshold $1.54219$ exceeds the effective residual parameter $0.96594$, establishing the displayed positive lower bound. The one new adjoint solve took 50 seconds with peak memory below 1.82 GB; the no-solve refinement took 18.8 seconds and retained its exact cross data. No original output-source commutator or certificate was rerun. The interval remains broad and gives no small-frequency rate.

## Output return

The [second-corrector theorem](../work/output-return-stability.md) supplies a more selective route compatible with the endpoint result. With $\eta=s^2z$, $\epsilon=|s|$, define

$$
\mathcal R_V(s,z)=
\epsilon\,(Ca_\eta^V)^\dagger
\frac\epsilon{\epsilon^2+L_0^2}Ca_\eta^V.
$$

The physical trial $x=Q_ka-is b$, where $\delta a=V-r$ and $\delta b=Ca-d$, cancels the leading endpoint term. It retains both cosine actions, the moving-density correction, and the second application of the remainder vertex. This proves

$$
Q(k,s^2z)\preceq K_zM_V(s^2z)+L_z\mathcal R_V(s,z)
$$

with explicit constants bounded on compact positive $z$ intervals. A single-curve joint formulation permits independently selected $a,b$ and uses the four costs

$$
\mathfrak J_\epsilon(a,b)=
\epsilon^2a^\dagger a+\epsilon^{-2}(V-\delta a)^\dagger(V-\delta a)
+\epsilon^2b^\dagger b+(Ca-\delta b)^\dagger(Ca-\delta b).
$$

Here $a$ is even in both symmetries and must satisfy $a\perp q$; $b$ is even in $Y$ and odd in reflection. The energy-complement restriction is substantive because removing an energy component changes the descendant by $Cq=-j$. The note supplies the corresponding exact four-defect dual certificate.

Bounded joint output cost plus $U^\dagger P_0U=0$ implies $|m-m_*|=o(1+m_*)$, without an a priori current bound. Boundedness of either response then transfers and their finite limits agree. A descendant separated from zero frequency can satisfy this return condition despite positive ordinary scaled norm. Both resonance comparisons fail it; the canonical return diverges as $\pi/(4s^2z)$, and their nonvanishing correction also excludes a bounded independently selected joint cost. For the actual chain, the required joint bound, input atom exclusion, and baseline limit remain unproved.

## Input inverse

The inverse route was explored in a [coupled-string class](../work/coupled-string-closure.md). Even allowing all $Y$ insertions and arbitrary coefficients in eventual $X/Y$ interiors, a finite local derivative forces the tail itself to be finite. Hence this class cannot supply either adjoint input inverse. A separate [local-divergence MPO analysis](../work/product-bulk-divergence-obstruction.md) forces a scalar product bulk to identity; commuting auxiliary tensors can carry only bounded Pauli weight. An explicit [scaled permutation bulk](../work/permutation-bulk-source.md) does solve the noncommuting divergence equation and has transfer spectral radius $|\lambda|^2<1$, but its source boundary remains restrictive.

The new [endpoint closure theorem](../work/permutation-endpoint-closure.md) covers arbitrary one-letter endcaps and arbitrary span-dependent envelopes: each coefficient may depend on the first letter, last letter, interior length, and ordered interior Pauli product through a general two-by-two table. Two exact polynomial minors have gcd $r^{15}(r-1)^2$. Applied as forward-shift polynomials, their boundary equations force every table to become affine in span; Hilbert summability then forces the tail to terminate. This excludes finite-source inverses throughout that class, including valid infinite geometric mixtures, without another matrix calculation. Wider physical caps have complete finite boundary equations but unresolved kernels. General recurrent endpoint sectors and other noncommuting bulks remain possible; no matched Hilbert primitive has been obtained.

The [cap-gauge calculation](../work/permutation-cap-peeling.md) now identifies why ordinary width peeling does not extend that theorem. Identity padding and one bulk extension differ by an exact finite contact, $\Psi((E_I-\lambda E_V)F)=[FR]$. Canonicalizing a cap retains this contact and does not reduce its width. An explicit Pauli example also gives nonzero feedback from a discarded wider-cap component into the solved channel. Replacing the complete boundary equation by a homogeneous finite intertwiner would lose those terms. The general wider-cap problem remains open.

## Weight interface and propagation

The [Pauli-weight theorem](../work/remainder-weight-obstruction.md) distinguishes this remaining problem from a uniform bath estimate. All modifications in $W-C$ act at weight at most four, so $W=C$ on every word with at least five occupied sites. Separated slow packets can be placed entirely above any fixed weight cutoff, including after applying the generator. They preserve the $c_*^2/\rho$ operator-norm obstruction for every modification confined below that cutoff, both in the full bath and its high-weight compression. Actual current correctors obey a stricter equation,

$$
\delta_{>4}a_{\rm high}=-r_{\rm high}-J_{45}a_{\rm low},
\qquad J_{45}=P_5\delta P_4,\qquad J_{45}Q=0.
$$

Their high-weight source must therefore arise from a particular bounded interface. The escaping bath vectors have not been shown to arise from that forcing. After the local extension, the saved $w_F$ has about 18% and 29% of its squared norm above weight four at the two points; high weight is not the only part left to control. These static fractions do not split its Abel response.

The [exact interface calculation](../work/weight-interface-coercivity.md) resolves its static spectrum at every separation:

$$
\sigma(J_{45}^\dagger J_{45}|_{P_4})
=\{0,8,16,24,32,40,48,56,16\pm8\sqrt3\}.
$$

Consequently $\|J_{45}\|=2\sqrt{14}$ and its sharp nonzero singular gap is $\kappa_{45}=2(\sqrt3-1)$. The kernel projection is the rational polynomial $(1-X/2+X^2/64)\prod_{n=1}^7(1-X/(8n))$ in $X=J_{45}^\dagger J_{45}$ on weight four. Extending it by identity below weight four gives $\Gamma$. For any weight-at-most-four trial $a$, the projected trial $\Gamma a$ has no weight-five leakage, no larger norm, and full residual at most $\sqrt{1+(B_4/\kappa_{45})^2}\|j-\delta a\|$, where $B_4\le8(g+h+2)$. Thus critical families within this bounded-weight ansatz exist exactly when they exist within the explicit interface kernel, up to fixed constants. The finite dual result below excludes both possibilities.

The [dual witness](../work/weight-four-current-obstruction.md) is a real, odd-$Y$, reflection-odd vector $w$ with 58 nonzero anchored coefficients and span five. Its full exact commutator satisfies

$$
\langle w,j_0\rangle=2,\qquad P_{\le4}\delta w=0,
\qquad \|w\|^2=\frac{7438166422970773643248450664292856160297929}
{429732375218014154493870298599040000000000}.
$$

For every primitive supported on Pauli weight at most four, $\langle w,\delta a\rangle=0$. Cauchy–Schwarz therefore proves the all-separation bound

$$
\boxed{\|j_0-\delta a\|^2\ge\frac4{\|w\|^2}
>0.2310958646426094.}
$$

The normalized residual floor is about $0.1155479323$; for the physical current the unnormalized floor is about $0.4529478947$. Exact finite coefficients prove the theorem over the entire bounded-weight Hilbert space, not just the span used to find the witness. No optimality of this floor is claimed. For a general vanishing-residual family, $\delta w$ has weight five or six and forces a nonzero higher-weight component; it does not force the critical cost to diverge. In particular this floor does not bound the unrestricted invariant current weight or disprove diffusion.

An [exact retuning](../work/weight-five-retuning.md) extends the exclusion through weight five. It preserves all weight-at-most-three coefficients of the previous witness and changes only weights four through six, within span six. One affine rational solve gives a 930-term $w^{(5)}$ with $\langle w^{(5)},j_0\rangle=2$, $P_{\le5}\delta w^{(5)}=0$, and $\|w^{(5)}\|^2<96000$. Thus

$$
\boxed{\|j_0-\delta a\|^2>1/24000,
\qquad a=P_{\le5}a,}
$$

at every separation, including infinite Hilbert combinations. The exact selected floor is about $4.21988\times10^{-5}$; its norm was not optimized, so this deterioration does not measure the best possible dual cost. It closes another entire approximation class without bounding the unrestricted current atom.

The [general interface theorem](../work/weight-interface-general.md) supplies an exact finite block catalog at every fixed cutoff $M$: weighted Boolean raising matrices with boundary weights $1^{2N}2^c$, occupancy $z$, and $N+c+z\le M$. Diagonal similarity to uniform Boolean raising proves a nonzero singular gap at least $2^{1-\lfloor(2M-1)/5\rfloor}$ and a safe norm bound $\sqrt2(M+2)$. A finite rational polynomial gives the exact kernel projection, with support enlargement at most one site on each side. Critical families at weight at most $M$ can be projected into that kernel up to a fixed cost factor. Further dual continuation still requires a coupled compatibility condition inside the kernel; the positive singular gap only completes the last layer once that condition is solved. No obstruction at every fixed weight has been proved.

The [ordered-product quotient](../work/ordered-product-functional.md) provides a related exact formal stationary object: multiplying Pauli letters in reverse order intertwines the chain derivation with the onsite commutator. Its current-coupled functional is constant along arbitrarily long empty gaps and is already unbounded on weight two. Directly unfolding a finite-ring conserved translation witness also leaves a unique nonzero weight-three exterior term. These constructions explain a stationary seed, but cannot replace the normalizable, spatially retuned duals above.

The [boundary-forcing consequence](../work/weight-four-boundary-forcing.md) locates that necessary component more precisely. With $u=P_{\le4}w$, $y=P_5w$, and physical-current residual $r$, the exact relation is $\langle y,J_{45}a_{\rm low}\rangle+\langle J_{45}u,a_{\rm high}\rangle=-2g+\langle u,r_{\rm low}\rangle$. Both test vectors have weight five and finite span; the second term cannot be dropped. For the canonical resolvent this becomes a propagated-forcing matrix element tending to $2g$ under first criticality. Its associated dissipation lower bound is only of order $\eta$, compatible with the incoming-source upper bound below. The present witness cannot be continued by appending only higher-weight terms: a nonzero weight-five force lies in $\ker J_{56}$ and requires retuning existing layers.

For unrestricted first-critical correctors the actual incoming source $f_\eta=J_{45}a_{\eta,\rm low}$ obeys a stronger source restriction. The high equation supplies the trial primitive $-a_{\eta,\rm high}$, yielding

$$
\boxed{m^H_{f_\eta}(\eta)\le C_J,\qquad
\eta m^H_{f_\eta}(\rho)\le C_J\max\{\rho,\eta^2/\rho\},\qquad
\eta\|\mathbf1_{[-\lambda,\lambda]}(L_H)f_\eta\|^2
\le C_J(\lambda^2+\eta^2).}
$$

Its weighted response is therefore $O(\eta^{2/3})$ on the transfer curve. The canonical low Schur equation also gives the positive identity $m_j(\eta)=\eta\|b_{\rm low}\|^2+m^H_{J_{45}b_{\rm low}}(\eta)$ for $b=(\eta-\delta)^{-1}j$. Neither identity controls the source obtained after bath propagation followed by $C$. The static interface gap does not provide a dynamical gap.

The [endpoint-force calculation](../work/endpoint-force-propagation.md) now gives an exact identity for that propagation. With $D=[\delta,C]$, $R_H=(\eta-\delta_H)^{-1}$, and $D_{54}=P_5DP_4$,

$$
C_HR_HJ=R_HJC_L-R_HD_{54}-R_HD_HR_HJ.
$$

The interface defect is restricted to endpoint action and has norm at most $4\sqrt2g$. The full commutator is bounded, with explicit onsite, insertion, and removal rules, but $D_H$ acts nontrivially at every high weight in the actual first-corrector symmetry sector. For a selected first-critical family, the combination $g_\eta=C_HJa_L-D_Ha_H=-\delta_H(C_Ha_H)-C_Hr_H$ automatically satisfies

$$
\eta m^H_{g_\eta}(\rho)
\le4g^2C_J\max\{\rho,\eta^2/\rho\}.
$$

The corresponding full-generator bound holds for $g_\eta+J^\dagger P_5C_Ha_H$; the low-weight return is necessary. These bounds preserve an exact cancellation in the selected force before inverse propagation. They still do not control the response of $C_Ha_H$, nor close that problem on a finite set of weight-five sources.

Finally, [spectral-window localization](../work/corrector-frequency-window.md) extracts another consequence of the first equation. Under an all-scale first critical bound $C_J$,

$$
\|(I-P_\lambda)a_\eta\|
\le\sqrt{C_J}\left(\sqrt{2/\lambda}+\sqrt\eta/\lambda\right),
\qquad P_\lambda=\mathbf1_{[-\lambda,\lambda]}(L_0).
$$

For any fixed bounded source map $T$, including $W$, this permits replacement of $Ta_\eta$ by $P_\lambda TP_\lambda a_\eta$ in the weighted response, with vanishing square-root error on the transfer curve whenever $\lambda\to0$ and $\eta^{1/3}=o(\lambda)$. The assertion concerns the selected corrector, not the norm of the whole compressed operator. Pauli weight and Liouvillian frequency remain distinct decompositions, and the first critical assumption itself remains unproved.

A [quantitative local obstruction](../work/local-inverse-span-cost.md) also limits complete source-block estimates. Bounded coupling between adjacent span shells permits compact-time spectral packets of span $O(T)$ and frequency error $O(T^{-1})$. The exact separated embedding then gives normalized odd-$Y$, reflection-even vectors $v_R$ of span at most $R$ with $\|Lv_R\|\le K/R$ and $\|Cv_R\|\ge c_*$. Their associated input vectors obey

$$
\left\langle u_R,C\frac\rho{\rho^2+L^2}Cu_R\right\rangle
\ge\frac{c_*^2}{\rho+K^2/(\rho R^2)}.
$$

An inverse for the entire local descendant source space through span $R$, even with any fixed operator-norm error below one, must therefore have norm at least proportional to $R$. An analogous bound holds for a primitive map for $C$ on the entire local input sector. This sharpens the qualitative bath obstruction and prevents treating increasing complete local blocks as having uniform inverse constants. It does not test the selected first-current family.

The $7/4$ exponent is itself sharp under the abstract second-source hypotheses. A [two-channel Gaussian construction](../work/second-vertex-counterexample.md) obeys both critical corrector bounds for every positive pair $(\eta,\rho)$, including the full invariant component. Its perturbation first transfers the source corrector into higher target frequencies with just enough suppression to satisfy the descendant estimate. Its next action shifts the target channel into resonance, producing bath source mass $w_n\sim c_*k_n^{3/2}$ at zero. An explicit bound on the entire complementary response then proves

$$
\langle q,e^{itL_{k_n}/k_n^{7/4}}q\rangle
\longrightarrow\cos(\sqrt{c_*}\,t),
\qquad
c_*=\frac2{\sqrt\pi}\left(\arctan2-\frac\pi4\right).
$$

A doubled version is exactly even in momentum and replaces $c_*$ by $c_*/2$. Both have Gaussian unperturbed source decay, zero source atom, and a bounded analytic perturbation. All their energy spectral mass escapes every fixed $k^2$ window. Consequently neither a better use of the two-parameter condition nor its stronger full-axis form can universally yield diffusive-scale tightness. Subsequent channel dynamics or additional spin-chain structure must be controlled. These counterexamples do not realize the Ising Pauli commutator and do not refute the target.

Rapid zero-momentum current decay alone remains insufficient. An [exact abstract operator-family example](../work/gaussian-current-counterexample.md) has Gaussian current correlation $e^{-t^2/4}$, a positive Green–Kubo value $\sqrt\pi$, and bounded analytic momentum dependence, yet its joint diffusive scaling limit is unrelaxed. Its bath perturbation opens a gap on scale $|k|$. Two intervening bath perturbations undo the Gaussian phase mixing and create a nonintegrable multitime amplitude. This is a counterexample to an abstract inference, not to the Ising proposition.

The [transport-criterion note](../work/transport-criterion-literature.md) proves a more discriminating sufficient condition: absolute integrals of all current-endpoint amplitudes with $n$ bath-perturbation insertions, over their $n+1$ time gaps, must be bounded by $CR^n$ uniformly in the actual small-momentum perturbation. A geometric Dyson bound then gives joint momentum/frequency convergence. Strict positivity of the limiting current integral remains an additional condition. This estimate concerns current-accessible amplitudes rather than the entire bath operator norm, so the full-bath obstruction does not automatically rule it out.

The same note proves that nontrivial strictly local Lindblad jumps cannot simultaneously preserve this Hamiltonian exactly and leave the tracial state stationary, under the stated finite-range periodic formulation. The fixed-point identity forces every jump to commute with $H$, and a boundary Pauli argument forces each finitely supported commuting jump to be scalar. Nonlocal noise and approximate energy conservation are outside this result; both introduce a separate limit-control problem.

## Finite-degree energy-product obstruction

A different constructive attempt averages oriented products of three energy densities over their two relative separations. The [complete ansatz](../work/three-energy-current-obstruction.md) can now be excluded exactly. With full Hermitian symmetrization, set $P_{r,s}=\operatorname{Sym}(e_0,e_r,e_{r+s})-\operatorname{Sym}(e_0,e_s,e_{r+s})$, and let $\mathcal T_-$ be their Hilbert closure, including all overlapping contacts. For the unit current $j_0=YZ-ZY$,

$$
\boxed{\inf_{a\in\mathcal T_-\cap D(\delta)}
\frac{\|j_0-\delta a\|^2}{2}
=\frac{g^2}{g^2+h^2}
=\frac{7840000}{11112481}\simeq0.7055130173.}
$$

The two-site witness $w=j_0+(h/g)(XY-YX)$ has $\delta w=(2h/g)(XXZ-ZXX+YYZ-ZYY)$. Every oriented triple is orthogonal to this derivative: an all-separation support lemma reduces the proof to six contact expansions. The continuous pairing extends to the Hilbert closure, without a graph-density assumption. Cauchy–Schwarz then gives the displayed floor, attained by $a_*=-h(XZ-ZX)/[2(g^2+h^2)]$. The formulas remain regular at $h=0$, where the current is conserved. Thirty-eight exact symbolic checks retain the contacts and continuity identities.

The relative two-dimensional continuity complex and favorable bulk packet norms still hold, but any current-isolating corner leaves a compensating contact detected by $w$. No choice of spatial coefficients or primitive norm growth removes it. This closes this entire averaging ansatz, not general first correctors, higher-degree products, or the diffusion proposition. In particular, the floor is not a lower bound on the actual current's invariant weight.

Degree four does escape both this witness and the separate Pauli-weight-four witness, so it requires a different argument. A [new twelve-term symbolic dual](../work/four-energy-current-obstruction.md) excludes the Hilbert closure of all oriented fully symmetrized energy products of degree at most four:

$$
\frac{\|j_0-\delta a\|^2}{2}
\ge\frac{g^4}{g^4+8g^2h^4+g^2h^2+4h^6+8h^4+h^2}
\simeq0.1580704310.
$$

No sharpness is claimed. The general contact-reduction lemma is useful beyond this case: a local odd force of span $L$ that already annihilates energy degrees at most $d-2$ annihilates degree $d$ at every separation if it does so for contacts of total gap at most $L+d-2$. Scalar cluster contractions remove at least two energy factors; the remaining nonempty outer clusters enforce the span bound. Here 62 symbolic contacts establish the all-separation result, with 69 checks in the complete archive. An explicit fifth-degree local product has nonzero pairing with the new force. It is a concrete escape from this dual, but has not supplied a critical corrector or propagation estimate.

## Remaining step

A sufficient route is to prove an integrable bound on the projected current correlation uniform for small $k$, together with a strictly positive integral at $k=0$. Another is to prove a finite positive projected-current spectral density near zero, uniformly as $k\to0$. Neither condition is currently established for this Hamiltonian in the work or the inspected sources.

The constructive diffusion target still requires a common finite positive limiting primal value. Its unrestricted defect construction has impractical support and generic rank cost. The narrower current-corrector target requires uniform joint cost on $\rho=\eta^{2/3}$; neither the joint certificates nor the finite physical contact comparison establishes it. The output atom is quantitatively small but not excluded. Exact nondeflating copy transfer, finite-ring windows, and the local time-average bridge give distinct all-scale routes to its absence. Actual endpoint observability limits the ordinary-norm stability route, while the second-corrector output-return criterion retains a possible path through a positive-Abel regime. The strengthened comparison shows that even a unique invariant density leaves this selected propagation gap. The new positive finite-point canonical certificate supplies no limiting rate. Neither the baseline joint limit nor the required return bound is known. Most remaining source norm also lies beyond the short local block. Selected inverse propagation and the propagated Ward remainder remain unresolved; even bounded joint current cost would stop at the conditional $7/4$ scale.

The partial derivations are recorded with their arguments and computational checks; the target proposition is not being claimed solved. No independent full proof review has been performed.
