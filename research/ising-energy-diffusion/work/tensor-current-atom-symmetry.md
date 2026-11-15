# Symmetry projection of the tensor current corrector

Status: the three-sector integer certificate and complete selected-sector archive readback have passed.

Symmetry projection and exact scalar rescaling of the retained support-twelve tensor corrector give

\[
\boxed{w_0\le0.26536701638274324.}
\]

This improves the previous certified bound \(0.2655927718460583\). The selected primitive also has squared norm at most \(1.308008059580\), below the previous primitive's approximately \(1.360125361121\). No zero-atom or diffusion conclusion follows from these finite bounds.

Floating projection onto even \(Y\) parity and odd reflection predicts a stronger value, \(0.2634813196\), or \(0.2634484729\) after scalar rescaling. Those values remain diagnostics. The exact result above uses a conservative lower bound on leakage from only three orthogonal span sectors.

This is post-processing of the retained trial, with no further physical optimizer, support continuation, or rank search. All original numerical and exact core archives remain unchanged. The projected primitive is a lazy sum of tensors and is not claimed to have bond 64.

## Projection

Let \(v\) be the retained raw primitive, \(b=\delta_0v\), and \(j=YZ-ZY\). Denote canonical reflection by \(\mathscr R\) and the linear Pauli sign operator \(Y\mapsto-Y\) by \(\mathscr Y\). They are commuting self-adjoint involutions. At zero momentum,

\[
[\delta_0,\mathscr R]=0,\qquad
\delta_0\mathscr Y=-\mathscr Y\delta_0,
\qquad \mathscr Rj=\mathscr Yj=-j.
\]

Consequently the primitive and derivative projections are

\[
P_a=\frac{(1+\mathscr Y)(1-\mathscr R)}4,
\qquad
P_b=\frac{(1-\mathscr Y)(1-\mathscr R)}4,
\qquad \delta_0P_a=P_b\delta_0.
\tag{1}
\]

The energy density is reflection even, so \(P_av\) is automatically orthogonal to it. The source overlap is unchanged, and orthogonal projection cannot increase the full residual:

\[
\langle j,P_bb\rangle=\langle j,b\rangle,
\qquad
\|j-\delta_0P_av\|\le\|j-\delta_0Qv\|.
\tag{2}
\]

The floating contraction evaluates

\[
\|P_bb\|^2
=\frac{\|b\|^2-\langle b,\mathscr Yb\rangle
-\langle b,\mathscr Rb\rangle
+\langle b,\mathscr Y\mathscr Rb\rangle}{4}.
\tag{3}
\]

The improvement is almost entirely reflection leakage; the additional even-\(Y\) projection changes the numerical atom bound by only about \(5\times10^{-12}\) after reflection projection.

## Anchored reflection

[tensor_atom_symmetry.py](tensor_atom_symmetry.py) splits each of the three full derivative branches into exact-span sectors. For span \(\ell\), it contracts all trailing identity slices, masks the last remaining site to its nonidentity components, and removes virtual states with no exactly nonzero path between the tensor boundaries. It then reverses the prefix core order and transposes the two virtual axes, without complex conjugation. Right identity padding restores the fixed total support.

Different exact spans are orthogonal and are preserved by reflection and \(\mathscr Y\). Thus reflection overlaps are sums of small tensor contractions, with no full-support coefficient basis. The largest floating reflected contraction took approximately 0.046 seconds; the complete retained diagnostic took 1.20 seconds. Its span-partition norm agrees with the original contraction within \(1.09\times10^{-14}\), and an independent short-word reversal permutation agrees within \(9.77\times10^{-15}\).

For the support-twelve base train, \(P_av\) can be represented by at most 26 lazy TT summands, each with bond at most 64. Their sum has no imposed combined bond cap. This distinction also applies to the exact projected/rescaled primitive.

## Conservative leakage certificate

Let \(E_\ell\) project onto Pauli words of exact span \(\ell\). For any selected set of spans \(\mathcal S\),

\[
\ell_{\mathcal S}
=\sum_{\ell\in\mathcal S}
\left\|E_\ell\frac{1+\mathscr R}{2}b\right\|^2
=\frac12\sum_{\ell\in\mathcal S}
\left[\|E_\ell b\|^2+\langle E_\ell b,\mathscr R E_\ell b\rangle\right]
\tag{4}
\]

is a lower bound on the discarded derivative norm. Reuse the previously verified full derivative norm \(d=\|b\|^2\) and real source overlap \(s=\operatorname{Re}\langle j,b\rangle\). Then

\[
\|\delta_0P_av\|^2\le U:=d-\ell_{\mathcal S}.
\]

For the explicit primitive \(a_{\mathrm{new}}=\alpha P_av\), with rational scalar \(\alpha=s/U\),

\[
\boxed{
w_0\le1-\frac{s^2}{2U},\qquad
\|a_{\mathrm{new}}\|^2\le\alpha^2\|Qv\|^2.}
\tag{5}
\]

The residual includes every unmeasured span, including the exterior span thirteen: (4) subtracts only rigorously identified unwanted components from the full norm. It does not truncate the physical residual.

The leakage is distributed across many words. Exact evaluation of the three selected sectors \(\mathcal S=\{9,10,11\}\) gives the following rounded diagnostics; the archive retains their exact rational values.

| Exact span | Removed reflection-even derivative norm squared |
| --- | ---: |
| 9 | 0.002305214406745634 |
| 10 | 0.002215368989683906 |
| 11 | 0.001635504095639957 |

Their exact sum is approximately \(0.006156087492069497\), exceeding the \(0.00572908\) needed for an improvement. Formula (5), with \(\alpha\approx1.004100587883445\), gives the stated bound. It is weaker than the full floating projection prediction because all other discarded components are left uncredited.

Both the certified residual and the certified primitive-norm upper bound improve on the previous explicit corrector. Therefore the same trial also improves the finite frequency-window and Abel upper bounds derived from those two norms in [local-current-corrector.md](local-current-corrector.md). A fixed trial's Abel upper bound still diverges at zero frequency.

## Bounded diagnostic choice

The retained [full floating diagnostic](tensor-current-atom-symmetry-sector-diagnostic.json) reports total reflection-even derivative leakage \(0.00995198511\). Two cheaper certificate candidates were examined before selecting whole span sectors:

* The 256 largest reflection word-orbits through span eight capture only \(0.00046803905\). Their [orbit list](tensor-current-atom-symmetry-sector-orbit.json) is retained, but it is insufficient for the desired improvement.
* One bond-32 zip-up compression of the lazy leakage tensor captures only \(9.97\times10^{-6}\), or about 0.10% of its norm. This [witness diagnostic](tensor-current-atom-leakage-witness-cap-thirty-two.json) took 2.17 seconds and approximately 581 MB peak resident memory. It was stopped after that single attempt. Branch-concatenation truncation lost the cancellation-sensitive target; this is not a lower bound against all bond-32 witnesses.

The exact real-integer profile for a span-ten opened-branch pair took 23.74 seconds for its norm and 14.43 seconds for its reflected overlap. That measured cost motivated certification of only spans nine through eleven, rather than a complete exact reflected contraction. The [profile](tensor-current-atom-symmetry-sector-profile.json) and all unsuccessful diagnostics remain available.

## Exact artifact

[tensor_atom_symmetry_sector.py](tensor_atom_symmetry_sector.py) performs the selected-span calculation using Python integer contractions after verifying that the archived cores are exactly real. It accumulates suffix denominators exactly, trims only identically unreachable virtual states, and retains all cross terms between the three raw derivative branches.

The [new certificate](tensor-current-atom-symmetry-sector-certificate.json) and [archive](tensor-current-atom-symmetry-sector-certificate.trial.json.gz) contain the unchanged exact base archive, the selected sectors, the projection/rescaling recipe, and all exact certificate values. The archive records a digest of the base archive. The full derivative norm and source overlap are inherited from that [previously verified certificate](tensor-current-atom-span-twelve-cap-sixty-four-certificate.json); the new calculation certifies only the additional leakage subtraction. This dependency is explicit and does not replace the full residual norm with a truncated norm.

The first exact pass took 132.80 seconds using the retained profile pair. Archive readback took 161.80 seconds and recomputed every selected-sector pair without that cache; all rational pair and scalar results matched. No further optimization or complete reflected-norm certificate was run.

The selected primitive is reproducible from the saved base cores and the recipe \(\alpha(1+\mathscr Y)(1-\mathscr R)v/4\), without expanding its full coefficient basis. To rerun the certificate under a new output name:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_atom_symmetry_sector.py \
    --from-archive research/ising-energy-diffusion/work/tensor-current-atom-span-twelve-cap-sixty-four-certificate.trial.json.gz \
    --sectors 9 10 11 --output <new-symmetry-certificate.json>
```

## Finite-frequency consequence

The same exact recipe also improves a retained symmetric-current Abel upper bound. The [primal variational inequality](corrector-variational.md), with \(J=g(YZ-ZY)\), gives

\[
F_J(\eta)\le\frac{g^2}{\chi}
\left[\eta A_{\mathrm{upper}}^2+\frac{R_{\mathrm{upper}}^2}{\eta}\right],
\]

where \(A_{\mathrm{upper}}^2\) and \(R_{\mathrm{upper}}^2\) are the certified primitive and residual squared-norm upper bounds. At \(\eta=1/10\), exact rational substitution gives

\[
\boxed{F_J(1/10)\le2.8211798239828805,}
\]

improving the retained \(2.824786499169167\). The [derived rational record](tensor-current-atom-symmetry-abel.json) uses \(g^2/\chi=7840000/15112481\), not the finite-momentum memory prefactor \(4g^2/\chi\). This requires no new contraction or optimization and makes no assertion about \(\eta\downarrow0\).

An exact frequency-specific scalar improves this further without another tensor calculation. Let \(A_0\) bound the squared norm of the unscaled projected base vector, and retain \(U=d-\ell_{\mathcal S}\) and \(s\) from (5). The scalar

\[
c_\eta=\frac{s}{U+\eta^2A_0}
\]

minimizes the certified primal quadratic, giving

\[
F_J(\eta)\le\frac{g^2}{\chi}
\left[\frac2\eta-
\frac{s^2}{\eta(U+\eta^2A_0)}\right].
\]

At \(\eta=1/10\), \(c_\eta\approx0.9952404997582558\) yields

\[
\boxed{F_J(1/10)\le2.8205810656989447.}
\]

The [separate rational record](tensor-current-atom-symmetry-abel-rescaled.json) retains this scalar and its norm/residual bounds. The atom certificate continues to use \(\alpha\) from (5); \(c_\eta\) defines a different scalar multiple of the same projected base vector. This is an exact one-variable minimization, not an additional numerical optimization run or frequency grid.

## Scope

The certificate improves a finite current-atom upper bound by enforcing known source symmetries on an existing trial. It does not establish zero invariant current weight, a globally optimal tensor approximation, or diffusion. The full floating projection estimate remains a diagnostic unless its additional leakage is separately certified.
