# Structure of the retained current corrector

The support-ten corrector is moderately compressible as a finite tensor, but its residual is not concentrated at the outer boundary. This diagnostic does not identify a uniform finite-bond construction or prove convergence as support increases. Its purpose is to test concrete simplifying assumptions before investing in an all-scale ansatz.

## Support distribution

[analyze_current_corrector.py](analyze_current_corrector.py) reads the saved dyadic primitive from [current-primitive-span10.npz](current-primitive-span10.npz). It groups squared coefficients by support span, nonidentity weight, and the number of connected occupied clusters. For the primitive,

* 24.24% of its squared norm has span two, 20.24% span three, and 20.54% span four.
* Only 0.42% lies at span ten.
* 70.75% lies in a single connected cluster, 24.90% in two clusters, and 4.17% in three clusters.

Applying the full exact commutator gives a different residual distribution:

* 37.65% of the residual's squared norm is at span two.
* Only 4.07% is at the exterior span eleven.
* 62.71% is in a single connected cluster, 26.67% in two, and 9.51% in three.

These fractions come from integer sums of squared coefficients; displayed percentages are rounded. The full profiles are in [current-corrector-structure.json](current-corrector-structure.json). They refute the description of this finite residual as merely a distant boundary term. They do not rule out a different sequence whose residual eventually escapes or decreases.

## Tensor diagnostic

Represent the anchored primitive on ten sites by padding shorter words on the right with identities. In this fixed density representation, every site has Pauli dimension four. Across the cut after site five, Schmidt ranks 30, 92, and 221 retain 99%, 99.9%, and 99.99% of the squared coefficient norm, respectively. The rank required at a single cut is not the same as the maximum rank needed by a complete tensor train with the same global error.

[compress_current_corrector.py](compress_current_corrector.py) performs a sequential tensor-train truncation, projects the result back to reflection-odd and even-$Y$ symmetry, and rounds its Pauli coefficients to a dyadic grid. It then computes the full commutator exactly and optimizes a single overall rescaling. For a trial primitive $a$ and $b=\delta a$, this rescaling gives the exact bound

$$
w_0\le1-\frac{|\langle j,b\rangle|^2}{2\|b\|^2},
\qquad j=YZ-ZY.
$$

The retained result is:

| Maximum tensor rank before projection | Relative coefficient error | Certified upper bound on $w_0$ after rescaling |
| --- | ---: | ---: |
| 16 | 0.23843 | 0.478541271 |
| 32 | 0.12834 | 0.369036888 |
| 64 | 0.05742 | 0.295450611 |
| 128 | 0.02123 | 0.271322623 |
| Original primitive | 0 | 0.265592772 |

The bound endpoints shown here are rounded upward; [current-corrector-compression.json](current-corrector-compression.json) retains exact rational bounds. The coefficient errors are numerical diagnostics, not interval-certified values. The actual residual bounds remain exact because all post-rounding commutators and norms are rational.

Projection under reflection of an anchored word and subsequent entrywise rounding can increase exact tensor rank. Accordingly the first column labels the truncation stage, not a claim that the final rational primitive has that exact bond dimension. No translation-invariant tensor core or support-independent recursion has been inferred. The tensor ordering was checked on a rank-one product tensor and an untruncated dense tensor.

## Implication

A very small tensor rank does not retain the full residual certificate. Rank 128 gives a useful finite approximation, suggesting that a tensor variational search could explore larger supports without enumerating every Pauli coefficient. Such a search would still need full commutator norm evaluation and an analytic all-scale argument. A good finite tensor approximation does not supply a fixed-bond infinite primitive, a residual convergence theorem, or the optimal norm-residual function in the [variational criterion](corrector-variational.md).

The appreciable multi-spin and multi-cluster content also fits the [analytic ansatz obstruction](corrector-ansatz.md): increasing the separation of two-spin terms alone cannot improve their exact optimum, and a naive inverse around the diagonal Hamiltonian encounters a resonant component. Any continued construction must handle those channels rather than treating the small outermost coefficient norm as a convergence proof.

Reproduce the diagnostic with:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/analyze_current_corrector.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/compress_current_corrector.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/check_corrector_compression.py
```
