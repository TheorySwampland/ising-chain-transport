# Corewise tensor refinement

The [corewise optimizer](tensor_core_optimizer.py) refines the existing physical tensor trials by solving convex single-core quadratic problems in a mixed canonical gauge. Four selected pairs have been rounded, exactly certified, and recertified from their saved archives. The refinements improve every selected interval, but the gains are small: roughly $0.01\%$–$2.53\%$ in width. Three sweeps leave a substantial gap against the complete finite-support reference.

Small solver residuals immediately after individual updates do not certify local objective accuracy in a nearly singular projected Gram metric, and later core changes can increase earlier gradients. The fresh final-pair diagnostic below addresses these two issues at the selected support-eight, bond-sixteen pair. The calculation still does not distinguish rank limitation from unfavorable multicore geometry or slow convergence of alternating minimization, and it does not prove a global optimum at fixed rank.

## Local equation

Fix all cores except site $j$, and let $V_jx$ be the anchored vector represented by the active complex core $x$. Define

$$
T_j=QV_j,\qquad C_j=QA_kQV_j,\qquad A_k=i[H,\cdot]_k.
$$

Both the primal and dual objectives use the same positive semidefinite local matrix,

$$
H_j=\eta T_j^\dagger T_j+\eta^{-1}C_j^\dagger C_j.
$$

Their separate right-hand sides are

$$
r_a=\eta^{-1}C_j^\dagger u,\qquad r_b=T_j^\dagger u,
$$

and their costs are

$$
P_j(x)=\eta^{-1}+x^\dagger H_jx-2\Re(r_a^\dagger x),
\qquad
-D_j(x)=x^\dagger H_jx-2\Re(r_b^\dagger x).
$$

Thus each unrestricted local minimizer solves $H_jx=r_a$ or $H_jx=r_b$. The primal and dual cores are optimized independently.

The implementation reuses the [validated numerical objective](tensor-optimizer.md), including its fixed-$q$ correction and full support-$R+1$ exterior action. It retains an automatic-differentiation graph for the local real Hessian, so each conjugate-gradient matrix-vector product applies that Hessian without rebuilding the forward graph or constructing an effective dense matrix. The real coordinates are the active core's real and imaginary parts; the first site's identity slice is excluded.

Conjugate gradient solves the incremental Newton equation, with relative tolerance $10^{-8}$, absolute tolerance $10^{-12}$, and at most 160 iterations. A $10^{-10}$ diagonal shift stabilizes possible null directions. A quadratic line step is checked against the actual complete objective; worsening candidates are rejected, and the best represented vector is retained separately. Consequently, neither an incomplete CG solve nor numerical gauge drift can discard the best selected trial.

## Gauge

Before the first sweep, a right-to-left QR sequence makes the right block isometric and puts the center at site zero. A forward move QR-factorizes the active core as a matrix with combined left/physical index and absorbs its triangular factor into the next core. A backward move applies QR to the conjugate transpose of the core's combined physical/right matrix and absorbs the adjoint triangular factor into the preceding core. The zero first-site identity slice is preserved.

This mixed canonical gauge gives $V_j^\dagger V_j=I$. Therefore

$$
T_j^\dagger T_j=I-\frac{f_jf_j^\dagger}{\chi},\qquad f_j=V_j^\dagger q,
$$

which removes conditioning caused solely by nonorthogonal left and right tensor environments. Physical near-null directions and coupling between different core updates remain.

Each retained run used three bidirectional sweeps, with a 90-second budget per independent trial; no run approached the time limit. The bond rank and support were held fixed. A separately explored environment-cache prototype gives the same local quadratic form, but the retained Hessian-graph implementation was already sufficient for these bounded runs and avoids a second production version of the objective.

## Result

The seeds are the selected [global L-BFGS trials](tensor-optimizer.md). All rows use $z=1$ and 28-bit dyadic rounding of each real or imaginary core entry. Displayed interval endpoints are rounded outward to six decimal places; the linked certificate stores exact rational values.

| $t$ | Support | Bond | Refined memory interval | Width reduction | Exact result |
| --- | ---: | ---: | --- | ---: | --- |
| $1/2$ | 6 | 4 | $[0.461652,0.765572]$ | $0.1328\%$ | [Certificate](tensor-core-optimizer-span-six-bond-four-certificate.json) |
| $1/2$ | 6 | 8 | $[0.534165,0.681851]$ | $0.0749\%$ | [Certificate](tensor-core-optimizer-span-six-bond-eight-certificate.json) |
| $1/2$ | 8 | 16 | $[0.578219,0.637247]$ | $2.5264\%$ | [Certificate](tensor-core-optimizer-span-eight-bond-sixteen-certificate.json) |
| $1/4$ | 6 | 4 | $[0.246082,2.161337]$ | $0.0110\%$ | [Certificate](tensor-core-optimizer-quarter-span-six-bond-four-certificate.json) |

The largest improvement occurs at support eight, bond sixteen: the earlier interval $[0.57741133,0.63796901]$ becomes $[0.57821905,0.63724680]$. It remains wider than the complete support-eight enclosure $[0.59179290,0.62362694]$. The earlier support-ten, bond-sixteen tensor pair also remains tighter. At $t=1/4$, the complete support-six reference $[0.41694872,1.65211934]$ is much tighter than the refined bond-four pair.

The four searches took 4.16, 5.62, 12.29, and 3.15 seconds. Their numerical core archives and per-core histories have the same stems as the certificate files, without `-certificate`; for example, the [support-eight history](tensor-core-optimizer-span-eight-bond-sixteen.json) records every CG status, accepted objective, local gradient residual, and elapsed time. The [corewise certificate index](tensor-core-physical-certificate.json) links all four exact result files and exact trial archives. All preceding artifacts remain unchanged.

## Check

At a middle core of each independent trial, the local tests verify Hessian symmetry, quadratic Taylor prediction, and equality of the full norm with the center-core Frobenius norm in mixed gauge. Across the four runs, their largest absolute errors were respectively $7.2\times10^{-15}$, $1.7\times10^{-14}$, and $4.5\times10^{-16}$.

All low-rank local solves reached the requested CG tolerance. Five of the 90 support-eight, bond-sixteen blocks reached the 160-iteration cap; even including these, the largest predicted local gradient norm after an accepted update was $5.4\times10^{-9}$. The largest corresponding residual in the other three runs was below $10^{-9}$. These are local stationarity checks, not bounds on the full nonlinear optimization error after other cores move.

The independent integer backend then projected and acted on every rounded pair, retained all exterior rows, checked the exact primal-dual gap identity, and recertified all four saved archives. The largest discrepancy between a floating and selected dyadic primal or dual value was $1.15\times10^{-11}$. No solver convergence claim is needed for validity of those exact intervals.

## Final-pair diagnostic

The [final-pair diagnostic](tensor_core_diagnostic.py) recomputes every local gradient at the same selected support-eight, bond-sixteen pair, without performing another update. Its [saved result](tensor-core-final-diagnostic.json) records all sixteen core snapshots. It evaluates the projected local Gram matrix

$$
G_j=T_j^\dagger T_j=I-f_jf_j^\dagger/\chi
$$

in mixed gauge. Since $H_j\geq\eta G_j$ and $\ker H_j=\ker G_j$, the exact local quadratic gain obeys

$$
F_j(x)-\min_yF_j(y)
=\frac14\gamma_j^\dagger H_j^+\gamma_j
\leq\frac{\|(G_j^+)^{1/2}\gamma_j\|^2}{4\eta},
\qquad \gamma_j=2(H_jx-r_j).
$$

Packing real and imaginary parts gives the same gradient norm, with no additional factor of two. For $e=f_j/\|f_j\|$ and $\lambda=1-\|f_j\|^2/\chi>0$, the weighted norm is

$$
\|(G_j^+)^{1/2}\gamma_j\|^2
=\|\gamma_j-e(e^\dagger\gamma_j)\|^2
+\frac{|e^\dagger\gamma_j|^2}{\lambda}.
$$

A small positive $\lambda$ must not be discarded as a null direction. Only an established exact null allows omission of that direction, and its gradient component must then vanish. The numerical diagnostic marks unresolved near-null cases explicitly instead of imposing a pseudoinverse cutoff. All sixteen modes in this pair are numerically positive and well separated from the measured QR-isometry error, which is below $3.1\times10^{-15}$.

| Trial | Minimum nonzero Gram eigenvalue | Maximum fresh gradient norm | Maximum weighted gradient norm | Largest local gain estimate |
| --- | ---: | ---: | ---: | ---: |
| Primal | $5.92687\times10^{-4}$ | $0.0314817$ | $0.0314856$ | $3.09794\times10^{-4}$ |
| Dual | $5.58751\times10^{-4}$ | $0.0207815$ | $0.0207815$ | $1.34960\times10^{-4}$ |

The fresh gradients are much larger than the immediate post-update residuals: later updates have changed the coordinate optima. After multiplication by the physical prefactor, the sum of the largest primal and dual gain estimates is $0.000922911$, or about $1.56\%$ of the current interval width $0.05902774$. Summing the bounds over all cores gives $0.00184856$, about $3.13\%$ of that width. This second sum describes one fixed snapshot; it is not a bound on successive or coupled updates, because each update changes the other local problems.

These numbers are binary64 evaluations of a rigorous local-gap formula, not interval-arithmetic certificates or new response enclosures. They suggest that one further single-core update per trial has limited benefit at this selected point, while leaving alternating convergence and multicore improvements unresolved. No additional sweep or response certification was performed for this diagnostic.

## Reproduction

The support-six, bond-four run is:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_core_optimizer.py \
    --seed-npz research/ising-energy-diffusion/work/tensor-optimizer-span-six-bond-four.npz \
    --sweeps 3 --cg-maxiter 160 --check \
    --output research/ising-energy-diffusion/work/tensor-core-optimizer-span-six-bond-four.json
```

The other retained seeds are `tensor-optimizer-span-six-bond-eight.npz`, `tensor-optimizer-span-eight-bond-sixteen.npz`, and `tensor-optimizer-quarter-span-six-bond-four.npz`, with the same sweep and local-solve budgets. The source metadata supplies $t$ and $z$ automatically. Use the [exact archive workflow](tensor-certificate.md) to quantize and certify each new pair; numerical metadata and cores must share a stem unless `--seed-metadata` is supplied explicitly.

Reproduce the fixed-final-pair diagnostic with:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_core_diagnostic.py \
    --seed-npz research/ising-energy-diffusion/work/tensor-core-optimizer-span-eight-bond-sixteen.npz \
    --output research/ising-energy-diffusion/work/tensor-core-final-diagnostic.json
```

## Remaining issue

The nonorthogonality caused by tensor gauge choice can now be removed explicitly, but the projected Gram matrix can still have small eigenvalues. The fresh diagnostic gives a more informative local error estimate than an unweighted solver residual, while the physical enclosure remains limited. Coupled core motion or rank-adaptive updates could further test the roles of optimization and representation, but no such result or all-scale bond estimate is established here.

These fixed-rank comparisons are separate from support-cost bounds for unrestricted finite-section trials. An existence bound giving small defects at a large support does not by itself bound tensor rank or identify a common limiting primal value. Conversely, the limited improvement seen here is not a lower bound on the support needed by the actual Ising model.
