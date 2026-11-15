# Adaptive local current certificate

The adaptive search constructs certified trial vectors beyond a uniform support cutoff by selecting Pauli directions from the full normal residual. It reaches span fourteen with about half as many trial coordinates as the previous complete span-ten calculation. Its final interval is slightly wider than that previous best interval, so it supplies no improved low-frequency physics conclusion. The result is a tested alternative search representation and a quantitative limit of the present selection heuristic.

## Paired coordinate

At zero momentum, use orthonormal reflection-odd Pauli pairs

$$
\phi_w=(w-\mathscr Rw)/\sqrt2,
\qquad w<\mathscr Rw,
$$

where the order is the existing integer word encoding. The primitive uses even $Y$ parity and the dual uses odd $Y$ parity. The numerical source is $j/\sqrt2=-\phi_{ZY}$, with $j=YZ-ZY$.

If $\delta w=\sum_vd_{vw}v$, reflection invariance gives the exact matrix entry

$$
\langle\phi_v,\delta\phi_w\rangle=d_{vw}-d_{\mathscr Rv,w}.
$$

Thus one exact anchored-word commutator suffices to construct a paired column. Output rows are the union of every nonzero output of the chosen columns, without imposing a second support cutoff. The resulting rectangular matrix therefore retains the full commutator.

[check_adaptive_current_pair.py](check_adaptive_current_pair.py) compares the paired Gram matrices with the earlier full-word rectangular matrices at supports two through four and checks exact cross-parity skew-adjointness. These checks passed.

## Selection and certificate

[adaptive_current_pair.py](adaptive_current_pair.py) begins with every allowed pair through a seed support and solves the regularized primal and dual normal equations separately. The global normal residual is computed by another full commutator, so it also identifies directions outside the current trial space.

Candidate selection first uses residual magnitude divided by a simple occupied-site weight, then ranks a shortlist by the exact numerical diagonal of $\eta^2-\delta^2$. A fixed number of candidates is added to each space. This is a heuristic for choosing trials; no completeness, optimality, or convergence rate is asserted for that rule.

The selected coefficients are rounded to dyadic rationals. Multiplying the paired-coordinate trial by $\sqrt2$ gives original-word coefficients with equal and opposite rational values on reflection partners. The existing full-residual certificate then applies with the physical factor $g^2/\chi$. At every stage the two defect norms and the primal-dual gap are evaluated exactly, including all exterior outputs. The best interval over the retained stages is also stored.

## Initial search

Starting from support five and adding at most 1024 directions per stage, twelve solves produced:

| $\eta$ | Final primal/dual coordinate count | Maximum selected span | Certified interval for $F_J(\eta)$ |
| --- | --- | --- | --- |
| $0.1$ | 10800 / 10847 | 11 | $[0.32103667778920,3.252517826182]$ |
| $0.3$ | 10800 / 10847 | 11 | $[0.65074081922483,1.199154861221]$ |

For comparison, the complete span-eight calculation used 12097 primal and 12224 dual coordinates and gave the slightly wider intervals $[0.31515777,3.30600550]$ and $[0.64301531,1.21345378]$. This is a modest reduction in trial dimension at comparable certificate quality; it is not a comparison of equal support spaces or a statement about optimal runtime.

The exact histories and final pairs are retained for [frequency 0.1](adaptive-current-eta01.json) and [frequency 0.3](adaptive-current-eta03.json), with their corresponding [0.1 archive](adaptive-current-eta01.npz) and [0.3 archive](adaptive-current-eta03.npz). A smaller [pilot](adaptive-current-pilot.json) is retained as well.

## Larger search

A second run starts from complete support eight and adds 8192 directions per stage. At its twelfth solve it has 102209 primal and 102336 dual coordinates, reaching support fourteen. The support cap of twenty was not reached. The first full defect reaches support fifteen and the second reaches support fourteen.

At $\eta=0.1$, its final exact interval, displayed outward, is

$$
F_J(0.1)\in[0.39511522920170,2.868906722256].
$$

The run used 650422 cached commutator columns and took about 126 seconds in the retained execution. The previous complete span-ten interval is $[0.40665502791617,2.824786499170]$, which is narrower, although it used 195841 primal and 196352 dual coordinates. The adaptive space contains longer words but omits many shorter ones; the two final spaces are not nested. Reaching a larger maximum span by itself does not improve the response bound.

The [full history](adaptive-current-refined.json) and [exact final pair](adaptive-current-refined.npz) are saved. The archive was read back using the independent certificate path and reproduced its rational endpoints. All reported solver stages had the exact two-defect gap identity; the certificate does not depend on assuming that a numerical solve reached its optimal value.

## Continuation

The present per-word selection gives useful finite sparse trials, but no clear improvement over the strongest existing certificate and no all-scale error estimate. A coherent block selection or tensor optimizer could represent extended correlations more efficiently. It must still minimize the regularized objective and certify full residuals; a larger support label or a monotone sequence of central estimates is insufficient.

The [tensor operator](tensor-operator.md) and [exact tensor certificate](tensor-certificate.md) provide the complementary representation needed to pursue that direction without enumerating every Pauli coefficient. Neither implementation yet supplies useful small-momentum tensor trials.

Reproduce the larger adaptive run and its readback with:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/adaptive_current_pair.py --eta 0.1 --seed-span 8 --stages 12 --add 8192 --max-span 20 --output research/ising-energy-diffusion/work/adaptive-current-refined.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/regularized_current_pair.py --verify-pair research/ising-energy-diffusion/work/adaptive-current-refined.npz
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/check_adaptive_current_pair.py
```
