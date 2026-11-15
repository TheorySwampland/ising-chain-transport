# Exact finite-momentum memory certificate

Date: 2026-11-15. Complex local primal and dual trials now give exact rational bounds on the actual fixed-density memory $M_q(k,\eta)$ at nonzero momentum. Increasing the trial span from six to eight improves all three retained intervals. The intervals widen sharply as momentum decreases, so these computations establish neither a joint limit nor a finite diffusion coefficient.

## Quantity

Use the fixed density $q=ZZ+gX+hZ$, its orthogonal complement $Q$, and the unit source $u=ZY$. With $\delta_k=iQL_kQ$, the response is

$$
M_q(k,\eta)=\frac{4g^2}{\chi}\langle u,(\eta-\delta_k)^{-1}u\rangle.
$$

It is real for positive $\eta$: reality of $q$ and $H$ gives time reversal symmetry, and the density Schur complement transfers this property to the memory, as in the [momentum note](momentum-curvature.md). The [density gauge estimate](memory-kernel.md) relates its hydrodynamic limit to the original symmetric density. At positive frequency this memory is a different quantity from the symmetric-current response $F_J(\eta)$ in the [zero-momentum corrector formula](corrector-variational.md); their currents have different equal-time norms and prefactors.

The rational parameterization

$$
t=\tan(k/2),\qquad \sin k=\frac{2t}{1+t^2},\qquad \cos k=\frac{1-t^2}{1+t^2},\qquad
\eta=\frac{4t^2z}{1+t^2}
$$

keeps every operator coefficient rational when $t,z$ are rational. It samples the lattice diffusive scale $\eta=4\sin^2(k/2)z$, for which $\eta/k^2\to z$ as $t\to0$.

## Certificate

The [primal-dual identity](corrector-variational.md) applies without change to the complex Hilbert space and the skew-adjoint operator $\delta_k$. For local $a,b\in Q\mathcal H$, set

$$
P=\eta\|a\|^2+\eta^{-1}\|u-\delta_k a\|^2,\qquad
D=2\operatorname{Re}\langle u,b\rangle-\eta\|b\|^2-\eta^{-1}\|\delta_kb\|^2.
$$

Then

$$
\frac{4g^2}{\chi}\max(0,D)\le M_q(k,\eta)\le\frac{4g^2}{\chi}P,
$$

and the exact unclipped gap is

$$
P-D=\eta^{-1}\|u-\delta_k a-\eta b\|^2+\eta^{-1}\|\delta_kb+\eta a\|^2.
$$

The [implementation](joint_memory_certificate.py) uses every anchored Pauli word of span at most $r$ as a trial coordinate and every word of span at most $r+1$ as an output coordinate. The rectangular numerical operator $C_r$ applies the fixed $Q$ on both sides of the full commutator. Independent conjugate-gradient solves select trials from

$$
(\eta^2 I+C_r^\dagger C_r)a=C_r^\dagger u,\qquad
(\eta^2 I+C_r^\dagger C_r)b=\eta u.
$$

These solves optimize the regularized local objectives; numerical accuracy is not an assumption behind the interval. Real and imaginary coefficients are rounded separately to a $2^{-40}$ grid, projected off $q$ exactly, and retained as rational vectors. If $A_0=i[H,\cdot]$, $C=QV_1Q$, and $D_2=QiV_2Q$, the exact action is

$$
\operatorname{Re}\delta_kv=A_0v_R+(\cos k-1)D_2v_R-\sin k\,Cv_I,
$$

$$
\operatorname{Im}\delta_kv=A_0v_I+(\cos k-1)D_2v_I+\sin k\,Cv_R.
$$

Every residual keeps its full exterior support. All squared norms, endpoints, and the gap identity are evaluated with integer and rational arithmetic. The interval therefore concerns the infinite-volume projected generator, rather than the resolvent of a support-truncated square matrix.

## Result

All samples use $z=1$. Table entries are rounded outward; the linked data retain exact fractions.

| $t$ | $\eta$ | Span-six lower | Span-six upper | Span-eight lower | Span-eight upper |
| --- | --- | --- | --- | --- | --- |
| $1/2$ | $4/5$ | 0.563848007090 | 0.651799324550 | 0.591792906357 | 0.623626936587 |
| $1/4$ | $4/17$ | 0.416948728987 | 1.652119339357 | 0.534018339467 | 1.382288782892 |
| $1/10$ | $4/101$ | 0.090012900310 | 9.844488220229 | 0.128966436532 | 8.012702633800 |

Span six has 3,072 trial and 12,288 output coordinates. Span eight has 49,152 trial and 196,608 output coordinates. Every retained full residual reaches span $r+1$. The larger trial spaces improve both endpoints, but the span-eight width is still approximately $7.88$ at the smallest sample. This support comparison provides no rate uniform in $t$, no control between sampled momenta, and no result for the required continuum of $z$ values.

The retained artifacts are the [span-six result](joint-memory-certificate.json) and [exact pair archive](joint-memory-certificate.trial.json.gz), together with the [span-eight result](joint-memory-certificate-span-eight.json) and [exact pair archive](joint-memory-certificate-span-eight.trial.json.gz). Reproduce the optimization with:

```sh
uv run research/ising-energy-diffusion/work/joint_memory_certificate.py
uv run research/ising-energy-diffusion/work/joint_memory_certificate.py --span 8 --output research/ising-energy-diffusion/work/joint-memory-certificate-span-eight.json
```

The saved-pair verification recomputes every rational certificate without reoptimizing. It also checks the full complex commutator against the independently assembled phase-weighted rectangular matrix and checks the nonzero-momentum continuity identity $\delta_k^{\rm full}q=2g(1-\cos k+i\sin k)ZY$. Both archives passed:

```sh
uv run research/ising-energy-diffusion/work/joint_memory_certificate.py --verify research/ising-energy-diffusion/work/joint-memory-certificate.trial.json.gz
uv run research/ising-energy-diffusion/work/joint_memory_certificate.py --verify research/ising-energy-diffusion/work/joint-memory-certificate-span-eight.trial.json.gz
```

The remaining task is an all-scale construction whose two defect norms are $o(\sqrt\eta)$ and whose primal value has a common finite positive limit. The finite certificates above supply a concrete objective and reproducible checkpoints for such a construction.
