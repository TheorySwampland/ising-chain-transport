# Local corrector bound on persistent current

The normalized zero-frequency atom of the specified current is at most $0.2655927718460583$, certified here by one explicitly retained local corrector of support ten. The residual uses the full infinite-volume commutator, including support eleven. This improves the bound obtained from the 28 exact Lanczos coefficients, but still permits a nonzero persistent current component. A subsequent [symmetry-projected tensor recipe](tensor-current-atom-symmetry.md) slightly improves the atom bound to $0.265367016383$ and reduces the primitive norm upper bound. Neither result establishes zero atom or diffusion.

## Spectral target

Let $\delta=i[H,\cdot]$ be the skew-adjoint time generator in the zero-momentum fluctuation Hilbert space, and let $P_0$ project onto its kernel. Write

$$
j=YZ-ZY,\qquad J=g j,\qquad \|j\|^2=2.
$$

The normalized persistent fraction and its susceptibility-normalized weight are

$$
w_0=\frac{\|P_0j\|^2}{2},\qquad
W_0=\frac{\|P_0J\|^2}{\chi}=\frac{2g^2}{\chi}w_0.
$$

They are spectral atom weights, with no extra conventional factor of $\pi$ or inverse temperature. They are not diffusion constants. The [Drude criterion](drude-criterion.md) proves that the requested heat-kernel limit forces $w_0=0$, using temporal spectral convergence and the bounded momentum perturbation rather than an assumed Green–Kubo limit interchange. The converse is false without further low-frequency and momentum control.

## Residual inequality

For every local primitive $a$, $P_0\delta a=0$. Therefore

$$
P_0(j-\delta a)=P_0j,\qquad
\boxed{w_0\le\frac12\|j-\delta a\|^2.}
\tag{1}
$$

This holds for every chosen trial vector, regardless of whether it minimizes the residual. It does not require identifying any conserved vectors. A sequence of local primitives with residual norm tending to zero would prove $w_0=0$; finitely many decreasing residuals do not prove that convergence.

The previous polynomial/Christoffel construction minimizes over a Krylov-generated trial class. The present calculation instead permits every local primitive with a specified support span and the relevant symmetries. The trial classes are not generally nested across these two methods.

## Construction

[local_current_corrector.py](local_current_corrector.py) represents translated Pauli sums by anchored words. It restricts the primitive to reflection-odd words with even $Y$ parity. This loses no useful component: $\delta$ preserves reflection and reverses $Y$ parity, while $j$ is reflection odd with odd $Y$ parity. Every omitted symmetry component produces a residual component orthogonal to the target.

At support $r$, choose one representative from each pair $(w,\mathscr Rw)$ with $w\ne\mathscr Rw$, and use the orthonormal numerical columns $(w-\mathscr Rw)/\sqrt2$. The rectangular commutator matrix maps these columns into the complete support-$r+1$ space. Sparse least squares chooses coefficients; it does not drop the exterior commutator rows or assume a finite ring.

After solving, the coefficient of each original Pauli word is rounded to a multiple of $2^{-44}$, with the reflection partner assigned its exact opposite. The commutator $i[2000H,\cdot]$ is applied with integer arithmetic, and the residual norm is evaluated as an exact rational number. Floating-point solver error and coefficient rounding are therefore included in the certificate.

## Bound

The support-dependent bounds below are rounded upward in their final displayed decimal place.

| Primitive support | Numerical symmetry columns | Upper bound on $w_0$ |
| --- | ---: | ---: |
| 3 | 6 | 0.599956688 |
| 4 | 37 | 0.487791449 |
| 5 | 165 | 0.431638783 |
| 6 | 721 | 0.382434039 |
| 7 | 2961 | 0.345432720 |
| 8 | 12097 | 0.314176020 |
| 9 | 48705 | 0.288015159 |
| 10 | 195841 | 0.265592772 |

The strongest exact bound is

$$
\boxed{
w_0\le
\frac{4109849080162779375561770679027}
{15474250491067253436239052800000}
<0.2655927718460583.}
\tag{2}
$$

Equivalently,

$$
W_0\le
\frac{201382604927976189402526763272323}
{730794739173420428991710615306240}
<0.2755665772248907.
\tag{3}
$$

The support-ten primitive has 391682 nonzero anchored Pauli terms. Its exact residual has 752000 terms and maximum support eleven. The numerical rectangular matrix has 195841 columns, 3145728 rows, and 6262016 nonzero entries. Generation, solve, and rational residual evaluation took about 23 seconds in the retained run; this timing is implementation-specific and is not used in the bound.

The earlier 28-coefficient Christoffel bound is $w_0\le0.3946732408787138$. The local-corrector construction improves that finite upper bound. Its monotone-looking values do not establish an asymptotic exponent, exclude a positive limiting residual, or prove absence of conserved current weight.

## Retained certificate

The smaller runs are in [local-current-corrector.json](local-current-corrector.json), and support nine and ten are in [local-current-corrector-large.json](local-current-corrector-large.json). The strongest explicit primitive is saved in [current-primitive-span10.npz](current-primitive-span10.npz), with its result in [current-primitive-certificate.json](current-primitive-certificate.json).

The NPZ contains three arrays: anchored integer word labels, signed integer numerators, and a common positive integer denominator. It contains no pickled object. Thus the rational primitive and its full residual can be checked without repeating the least-squares optimization.

Reproduce or verify with:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/local_current_corrector.py --span 10 --save-primitive --output research/ising-energy-diffusion/work/current-primitive-certificate.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/local_current_corrector.py --verify-primitive research/ising-energy-diffusion/work/current-primitive-span10.npz
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/check_local_current_corrector.py
```

The saved primitive was read back and its exact residual reproduced (2). The smallest-support check compares the one-dimensional trial space at support two with its analytic optimum, $7840000/11112481$, obtained independently from the first two Lanczos coefficients. The rounded certificate exceeds that optimum by less than $10^{-20}$. The possible support-three terms cancel in this smallest example; higher-support certificates retain all nonzero exterior terms.

## Finite-time consequence

There is also an exact finite-time consequence of any retained corrector. If $r=j-\delta a$, then

$$
\int_0^T e^{t\delta}j\,dt
=e^{T\delta}a-a+\int_0^T e^{t\delta}r\,dt,
$$

so

$$
\left\|\frac1T\int_0^T e^{t\delta}j\,dt\right\|
\le\frac{2\|a\|}{T}+\|r\|.
\tag{4}
$$

For the specified symmetric density, the exact second-moment/current identity then gives

$$
0\le
\frac{M_2(T)-M_2(0)}{\chi T^2}
\le\frac{g^2}{\chi}
\left(\frac{2\|a\|}{T}+\|r\|\right)^2.
\tag{5}
$$

Indeed, the numerator is $g^2\|\int_0^T e^{t\delta}j\,dt\|^2$. Equation (5) bounds spreading on the ballistic scale; it does not prove linear growth of the second moment or the Fourier diffusion limit.

## Frequency window

The same corrector bounds more than the atom. Since the spectral projection $P_{[-\omega,\omega]}$ commutes with $\delta$,

$$
\mu_j([-\omega,\omega])
\le\frac12\left(\omega\|a\|+\|r\|\right)^2,
\qquad r=j-\delta a.
\tag{6}
$$

For the susceptibility-normalized symmetric-current Abel response $F_J(\eta)$, positivity of $\operatorname{Re}(\eta-\delta)^{-1}$ and its spectral representation similarly give

$$
\boxed{
F_J(\eta)\le\frac{g^2}{\chi}
\left(\sqrt\eta\|a\|+\frac{\|r\|}{\sqrt\eta}\right)^2.}
\tag{7}
$$

Indeed the squared norm of the derivative part in that positive quadratic form is at most $\eta\|a\|^2$, while that of the residual is at most $\|r\|^2/\eta$; the cross term is bounded by Cauchy–Schwarz. For a fixed corrector this still diverges as $\eta\downarrow0$.

A genuinely stronger constructive result would provide correctors at every sufficiently small $\eta$ with $\|a_\eta\|\le A/\sqrt\eta$ and $\|j-\delta a_\eta\|\le B\sqrt\eta$. Equation (7) would then bound the Abel response uniformly by $g^2(A+B)^2/\chi$. Such an all-scale estimate has not been proved by the finite calculations; even if established, existence and strict positivity of the limit and joint momentum control would remain additional requirements.

## Continuation

The targeted remaining question is whether one can construct local primitives with residuals provably tending to zero, with an analytic estimate valid at every support. The retained vector permits structural investigation of such a construction. A larger numerical support can lower the finite bound, but it cannot substitute for a convergence argument; even a zero-atom theorem would leave the continuous spectral density and joint momentum-frequency limit unresolved.
