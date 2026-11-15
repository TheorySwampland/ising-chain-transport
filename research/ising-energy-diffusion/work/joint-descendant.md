# Joint first and descendant corrector

The [joint sparse solver](joint_descendant_solver.py) implements the flexible four-trial certificate from [the descendant identity](descendant-certificate.md), with physical current $f=j=g(YZ-ZY)$ and balanced vertex $C=(\mathsf T_L-\mathsf T_R)/2$. Three finite-parameter cases now have exact rational certificates and complete archive readbacks.

Joint selection lowers the chosen sequential cost in every case. At support eight and $\eta=\rho=\lambda=1$, it gives

$$
\boxed{\mathcal J_1(1,1)\in[2.15836042,\ 2.18817878],}
$$

while the selected initial-only/posthoc pair costs approximately $2.197949971920461$. At the transfer-curve point $(\eta,\rho)=(8/27,4/9)$, the enclosure is broader:

$$
\boxed{\mathcal J_1(8/27,4/9)\in[2.55190015,\ 4.71232037].}
$$

These are enclosures of the full-space joint infimum, not the finite-space optimizer alone. They are not memory values or diffusion coefficients. The curve upper cost is dominated by the initial contribution; it does not demonstrate a divergent descendant response.

## Functional and normalization

The computation uses the full zero-momentum generator $\delta=i[H,\cdot]_0$, with no energy projection, and

$$
j=\frac75(YZ-ZY),\qquad \|j\|^2=\frac{98}{25}.
$$

The primal and independently optimized dual are

$$
J_\lambda(a,b)=P_{\eta,j}(a)+\lambda\eta P_{\rho,Ca}(b),
$$

$$
\mathcal D_\lambda(x,y)=2\langle j,x\rangle-\eta\|x\|^2
-\frac{\rho}{\lambda\eta}\|y\|^2
-\eta^{-1}\|\delta x+Cy\|^2
-\frac{\|\delta y\|^2}{\lambda\eta\rho}.
$$

Every selected quadruple satisfies

$$
\max\{0,\mathcal D_\lambda(x,y)\}
\le\mathcal J_\lambda(\eta,\rho):=\inf_{a,b}J_\lambda(a,b)
\le J_\lambda(a,b).
$$

The difference is exactly the sum of the four weighted squared defects in the [joint certificate, Eq. (11)](descendant-certificate.md). All four first commutators retain the complete support-$R+1$ output. The source already contains $g$; no susceptibility division or finite-momentum memory prefactor is applied to any joint cost in this note.

The [single-curve theorem](joint-transfer-curve.md) identifies the relevant relation $\eta=s^{3/2}$, $\rho=s$, with $\lambda=1$. The smaller case uses the exact rational choice $s=(2/3)^2$, giving $\eta=8/27$ and $\rho=4/9$. The generator in this calculation remains $\delta_0$; no approximation to a physical momentum is required. No diagonal $\eta=\rho=0.3$ case was run.

## Vertex and symmetry

On an anchored word, $C$ flips a first $Y$ or $Z$ to the other letter with coefficient $-g$, and flips a last $Y$ or $Z$ with coefficient $+g$. It annihilates an $X$ endpoint. The two actions cancel on every one-site word. Thus $C$ preserves support, is self-adjoint, reverses reflection, and reverses linear $Y$ parity.

The exact symmetry sectors are:

| Trial | $Y$ parity | Reflection |
| --- | --- | --- |
| First primal $a$ | even | odd |
| Descendant primal $b$ | even | even |
| First dual $x$ | odd | odd |
| Descendant dual $y$ | odd | even |

The forcing and both operators close on these sectors; complementary components enter homogeneous positive quadratics. Real coefficients suffice because the source and operators are real and imaginary parts cannot improve either objective. No invariant component is otherwise discarded. In particular the complete even-reflection trial space includes the energy vector rather than imposing an additional projection.

Numerical coordinates use orthonormal reflection pairs $(|w\rangle\pm|\mathscr Rw\rangle)/\sqrt2$ and normalized palindromic even words. Exact output is formed by rounding the actual Pauli coefficients, with reflected coefficients tied algebraically. This preserves both symmetries exactly.

Focused new-vertex checks passed: one-site cancellation, self-adjointness of the assembled sector maps, and the exact identities

$$
Cj=2g^2(YY-ZZ),\qquad
\delta j=2hC(XY+YX).
$$

An explicit eigenvector realizes eigenvalue $2g$. The numerical $C$ maps were also compared with the separately implemented rational endpoint action. These checks validate the new balanced vertex and its factors/signs; the previously validated commutator backend was reused.

## Independent numerical solves

For the primal, mass scaling

$$
u=\sqrt\eta\,a,\qquad v=\sqrt{\lambda\eta\rho}\,b
$$

puts the objective in the form

$$
\|u\|^2+\|v\|^2
+\|j/\sqrt\eta-\delta u/\eta\|^2
+\|\sqrt{\lambda/\rho}\,Cu-\delta v/\rho\|^2.
$$

The dual uses $r=\sqrt\eta\,x$, $s=\sqrt{\rho/(\lambda\eta)}\,y$ and has the same positive-mass structure. Both normal operators are at least the identity. They are applied matrix-free using rectangular sparse derivative maps and a fixed positive Jacobi preconditioner. The dual derivative maps are built with their own exterior rows; they are not obtained by transposing and compressing the primal maps.

The sequential comparator first optimizes $P_{\eta,j}(a_0)$ in the complete chosen support and then optimizes $P_{\rho,Ca_0}(b_0)$ for that selected source. The jointly chosen $a,b$ solve the coupled primal system. The same independent $x,y$ certify both selected primal pairs.

All twelve numerical solves across the three cases converged. Fresh normal residuals were at most $4.38\times10^{-10}$. Since the mass-scaled normals are at least $I$, the recorded residual norms provide numerical trial-error estimates and squared-residual objective-error estimates; the latter are below $1.92\times10^{-19}$. These are floating checks, not interval proofs of globally optimal sequential cost. The exact selected-cost comparisons below do not require solver optimality.

## Certified joint value

All cases use $\lambda=1$. Bounds in this table are rounded outward to eight decimal places. The dual column is independent of which of the two selected primal pairs is evaluated.

| Support | $\eta$ | $\rho$ | Independent dual lower bound | Joint primal upper bound | Exact result |
| ---: | --- | --- | ---: | ---: | --- |
| 6 | $1$ | $1$ | $2.11734802$ | $2.22447603$ | [Result](joint-descendant-span-six-unit.json) |
| 8 | $1$ | $1$ | $2.15836042$ | $2.18817878$ | [Result](joint-descendant-span-eight-unit.json) |
| 8 | $8/27$ | $4/9$ | $2.55190015$ | $4.71232037$ | [Result](joint-descendant-span-eight-curve.json) |

The positive gap is the full four-defect gap. It remains after accurately solving both finite-support systems, because their full exterior residuals are retained.

## Source adaptation

The following entries are decimal approximations to exact selected costs. The descendant column is a primal bound for that row's selected source $Ca$, not an asserted value of a canonical descendant response.

| Case | Selection | Initial $P_{\eta,j}$ | Weighted descendant $\eta P_{\rho,Ca}$ | Joint $J_1$ |
| --- | --- | ---: | ---: | ---: |
| Support 6, unit | Sequential | $2.150526830709$ | $0.082282448580$ | $2.232809279289$ |
| Support 6, unit | Joint | $2.157232285084$ | $0.067243744861$ | $2.224476029945$ |
| Support 8, unit | Sequential | $2.108110659435$ | $0.089839312485$ | $2.197949971920$ |
| Support 8, unit | Joint | $2.115868756351$ | $0.072310021607$ | $2.188178777958$ |
| Support 8, curve | Sequential | $4.631066635671$ | $0.091700997970$ | $4.722767633640$ |
| Support 8, curve | Joint | $4.639334946483$ | $0.072985415542$ | $4.712320362025$ |

The exact total gains are approximately $0.008333249344$, $0.009771193963$, and $0.010447271615$. In each case the joint choice pays a slightly larger initial cost and obtains a larger reduction in weighted descendant cost. This proves improvement over the retained sequential pair. It does not assert the globally best sequential cost or identify either finite first trial with the infinite-volume canonical corrector.

The same saved $y/(\lambda\eta)$ is a valid dual trial for each selected descendant source. At support eight and unit parameters it proves

$$
\eta m_{Ca_0}(\rho)\ge0.0836007995508743,
\qquad
\eta m_{Ca}(\rho)\le0.0723100216066984.
$$

The exact certificates imply that the actual responses of these two explicit selected sources differ by at least $0.0112907779441760$ in the favorable direction. The analogous support-six lower drop is $0.0028609195686468$. These displayed lower bounds are rounded downward. At the curve point the selected-response enclosures overlap, so only the selected primal-cost improvement is asserted there.

At the curve point, $4.639334946483413$ of the upper cost comes from the initial term and only $0.07298541554156084$ from the weighted descendant term. Its broad joint enclosure is therefore not evidence of descendant blowup. A uniform bound along the curve remains unproved.

## Intrinsic and canonical unit consequence

The joint dual gives a statement stronger than a comparison of selected baselines. The retained [support-ten current-response certificate](regularized-pair-span10.json) at unit frequency has normalization $F_J(1)=m_j(1)/\chi$, with $\chi=15112481/4000000$. Combining its exact endpoints with the new support-eight joint endpoints proves

$$
\boxed{\mathcal J_1(1,1)-m_j(1)
\in[0.06243358177532839,\ 0.10199669186369790].}
$$

The positive lower bound is an intrinsic full-space extra cost. It does not depend on claiming that the selected sequential pair is canonical or optimal.

There is also a separate consequence for the actual canonical descendant. Let

$$
a_{\rm can}=-\delta(1-\delta^2)^{-1}j,
\qquad H_{\rm can}=m_{Ca_{\rm can}}(1).
$$

The [Schur comparison, Eq. (10)](joint-source-schur.md) gives, at these unit parameters,

$$
\mathcal J_1-m_j\le H_{\rm can}
\le\frac{221}{25}(\mathcal J_1-m_j).
$$

Hence

$$
\boxed{H_{\rm can}(1,1)
\in[0.06243358177532839,\ 0.9016507560750895].}
$$

This is a canonical-response enclosure obtained through the exact comparison theorem, separately from the selected-source bounds above. No additional source solve or contraction was needed. Both derived intervals, their exact rational endpoints, and their input references are stored in the [summary index](joint-descendant-summary.json).

## Archive and resource

The [exact backend](joint_descendant_certificate.py) computes all four defects in rational arithmetic. Each case saves all six vectors $a,b,x,y,a_0,b_0$ in a single compressed exact archive, then reloads every vector, checks its exact symmetry sector, and recomputes both joint and sequential certificates. All three readbacks passed. Residual supports are seven for the support-six case and nine for both support-eight cases.

The exact archives are [support six/unit](joint-descendant-span-six-unit-trial.json.gz), [support eight/unit](joint-descendant-span-eight-unit-trial.json.gz), and [support eight/curve](joint-descendant-span-eight-curve-trial.json.gz). Numerical coefficients and basis representatives have the corresponding `.npz` stems. The [summary](joint-descendant-summary.json) links each result and archive.

Numerical case times, including assembly, were 0.14, 2.22, and 2.73 seconds. The largest case stored about 8.74 MiB of sparse matrices; its measured peak resident memory, including exact certification and readback, was about 354.5 MiB. Cases ran sequentially with one BLAS thread and stayed well below the five-minute numerical-case budget.

## Reproduction

Start with the focused new-vertex checks and moderate support-six case:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/joint_descendant_solver.py \
    --span 6 --eta 1 --rho 1 --weight 1 --check --seconds 300 \
    --output research/ising-energy-diffusion/work/joint-descendant-span-six-unit.json
```

For the support-eight unit continuation, use `--span 8 --seed-npz research/ising-energy-diffusion/work/joint-descendant-span-six-unit.npz` with the same frequencies. For the one curve point use `--span 8 --eta 8/27 --rho 4/9 --weight 1 --seed-npz research/ising-energy-diffusion/work/joint-descendant-span-eight-unit.npz`. Each output stem must be distinct.

An exact archive can be rechecked independently with:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/joint_descendant_certificate.py \
    --verify <joint-descendant-trial.json.gz>
```

## Remaining issue

The balanced flexible objective is now an implemented, exactly certified numerical target. Joint source selection gives a small but definite improvement, and the unit certificates also quantify a positive intrinsic extra cost and a canonical descendant bound. The finite curve sample does not prove that $\mathcal J_1(s^{3/2},s)$ stays uniformly bounded as $s\downarrow0$. Even that bound would give the conditional $7/4$ transfer scale, not diffusion. No support beyond eight or further frequency case was added in this batch.

The subsequent [support-ten continuation](joint-support-continuation.md) improves the same curve-point enclosure to $[2.908768494619667,4.296103884324224]$ without adding a frequency. It retains all four exact trials and exterior span eleven; the coupled first-equation block still accounts for most of the certificate gap. Its changed first trial does not replace the span-eight source used in the separate fixed-remainder archives.
