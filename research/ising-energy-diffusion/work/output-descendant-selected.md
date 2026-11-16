# One canonical descendant goal certificate

Date: 2026-11-15. Scope: one new support-ten adjoint-resolvent calculation at $\epsilon=0.1$, followed by a no-solve Cayley refinement of the same goal. It reuses the original output-source pair and its saved matrix gap. The initial row bound fails, but the refined certificate gives a positive canonical lower bound. No second goal, support, or frequency was tried.

## Outcome

For

$$
V=(XIY+YIX,\ XZY+YZX)/\sqrt2,
\qquad
\chi_V(\epsilon)=\epsilon\|Ca_\epsilon^V\|_{\rm op}^2,
$$

the final certified interval is

$$
\boxed{0.000548918457404584
\le\chi_V(0.1)\le1.125393946336736.}
$$

The upper endpoint is the retained Abel cap from [the endpoint-only postprocess](output-descendant-cost.md). The single goal first produces a stationary row estimate and an error ellipsoid that admits zero. A subsequent Cayley shift uses the same trial and a new exact cross contraction to reduce that ellipsoid. The decisive numbers are

| Quantity | Value, displayed |
|---|---:|
| Selected-row preflight threshold | $2.4759799946$ |
| Corrected stationary-row threshold | $2.0758179239$ |
| New goal residual parameter $\Gamma_f$ | $3.8637414062$ |
| Cayley-shifted row threshold | $1.5421865459$ |
| Cayley residual parameter $\Gamma_f/4$ | $0.9659353516$ |

The original residual parameter exceeds its threshold, explaining the initial failure. After the Cayley shift, the threshold exceeds $\Gamma_f/4$, so the refined row-error ellipsoid excludes zero. This proves a nonzero canonical descendant cost at this particular regularizer. The interval is still wide and gives no conclusion about the small-frequency limit.

## Goal selection before the solve

The old original raw primal columns are $A=(a_1,a_2)$; the atom-refined columns are not used. The part of $CA$ through span three contributes a selected cost matrix with largest eigenvalue $0.03395461416353561$, compared with the full selected value $0.06495463827568396$. This supplied a concrete short-source signal before deciding to run the adjoint calculation.

With

$$
d=\frac1{10^8}(-56341591,\ 82617341)^{\mathsf T},
\qquad
w=P^{\rm span}_{\le3}CAd,
$$

the chosen test vector is odd in $Y$ parity and odd under reflection. Its exact coefficients are saved in [the preflight record](output-descendant-selected-preflight.json). Define the new source

$$
f=Q_0Cw,\qquad Q_0=I-|q\rangle\langle q|/\chi.
$$

The projection is allowed because the canonical corrector of $V$ is energy orthogonal. It preserves the target row $w^\dagger Ca_\epsilon^V$. The values are $\|w\|^2\simeq0.6790922772$ and $\|f\|^2\simeq2.7727817447$. Both vectors have span at most three.

The preflight used only saved short coefficients and the endpoint map. It did not differentiate any old trial or repeat an old certificate. Its threshold was a reason to attempt one goal solve, not a lower-bound certificate.

## Stationary row without old commutators

Write $A,B$ for the original raw primal and dual columns and

$$
X_V=(B-A)/\sqrt2,\qquad \Delta=P-D.
$$

The saved gap and parity imply that the residual of this old right-resolvent trial has exact Gram $\epsilon\Delta$. Its residual vectors need not be reconstructed.

The one new right trial $x_f$ approximates $(\epsilon-\delta_0)^{-1}f$. Its full exterior residual is

$$
r_f=f-(\epsilon-\delta_0)x_f,
\qquad \Gamma_f=\|r_f\|^2/\epsilon.
$$

Since $f$ has even $Y$ parity, the parity transform of $x_f$ is an adjoint trial. The canonical row

$$
z=w^\dagger Ca_\epsilon^V=-f^\dagger(\epsilon-\delta_0)^{-1}V
$$

has stationary center $\widehat z=r/\sqrt2$, where the raw rational row can be evaluated as

$$
r_j=\langle x_f,q_j\rangle+\langle r_f,a_j+b_j\rangle.
$$

Only the new goal trial is differentiated in this formula. The old $a_j,b_j$ appear in finite inner products, and their previously certified $\Delta$ is reused unchanged. The exact goal theorem in [the canonical descendant certificate](canonical-descendant-certificate.md) yields

$$
(z-\widehat z)^\dagger(z-\widehat z)\preceq\Gamma_f\Delta.
$$

For invertible $\Delta$, this ellipsoid excludes zero exactly when

$$
\widehat z\Delta^{-1}\widehat z^\dagger>\Gamma_f.
$$

The initial returned raw row is approximately $(-0.3599960287,\ 0.5149425487)$, with $\|r_f\|^2\simeq0.3863741406$. Its threshold is below $\Gamma_f$, so $z=0$ is admitted by that initial ellipsoid.

For completeness, the attempted coefficient direction was chosen by the exact $2\times2$ solve $c\propto\Delta^{-1}r^{\mathsf T}$; its unit display is $(0.1119359502,\ 0.9937154236)$. In that direction the squared stationary signal is approximately $0.1111136259$ and the squared error allowance is $0.2068169429$. The positive-part lower formula vanishes. The row-norm alternative also gives zero. These are evaluations of the same saved row certificate, not additional trial searches.

The proposed same-/opposite-parity block estimate cannot certify positivity in that direction either: even the most favorable hypothetical parity split gives error radius at least approximately $0.40010$, above the signal $0.33334$. This conclusion uses only the saved two defect Grams and total new residual norm; it does not require another derivative.

## Cayley refinement of the same goal

For the full skew-adjoint generator,

$$
R_\epsilon=(\epsilon-\delta_0)^{-1}
=\frac{I+U_\epsilon}{2\epsilon},
\qquad
U_\epsilon=(\epsilon+\delta_0)(\epsilon-\delta_0)^{-1},
$$

and $U_\epsilon$ is unitary. Let $E_V=V-(\epsilon-\delta_0)X_V$. The exact stationary error is $z-\widehat z=-r_f^\dagger\Pi_YR_\epsilon E_V$. Subtracting the explicit center of this resolvent disk gives

$$
\widetilde z=\widehat z-\frac{r_f^\dagger\Pi_YE_V}{2\epsilon},
\qquad
\boxed{(z-\widetilde z)^\dagger(z-\widetilde z)
\preceq\frac{\Gamma_f}{4}\Delta.}
$$

The old residual columns are not archived. Integration by parts computes the required raw cross row without differentiating them:

$$
\kappa_j=-\langle r_f,q_j\rangle
+\langle(\epsilon-\delta_0)r_f,a_j+b_j\rangle,
\qquad
\widetilde r_j=r_j-\frac{\kappa_j}{2\epsilon}.
$$

The retained new trial first reconstructs $r_f$. Only the contractions of $\delta_0r_f$ into support ten are then evaluated, because $a_j+b_j$ has that support. The full span-eleven norm of $r_f$ remains unchanged in the radius. No old trial derivative, old certificate, or new solve is needed.

The exact cross row is approximately $(-0.008755941865,\ 0.014098501517)$, yielding

$$
\widetilde r\simeq(-0.3162163194,\ 0.4444500411),
\qquad
\frac12\widetilde r\Delta^{-1}\widetilde r^{\mathsf T}
\simeq1.5421865459>\Gamma_f/4.
$$

The exact rational direction $c\propto\Delta^{-1}\widetilde r^{\mathsf T}$ has unit display $(0.0906449914,\ 0.9958832690)$. Its squared signal and error allowance are approximately $0.08568017173$ and $0.05366504268$. Outward rational square roots in

$$
\chi_V(\epsilon)\ge
\frac{\epsilon}{\|w\|^2}
\left(|\widetilde zc|-\sqrt{(\Gamma_f/4)c^\dagger\Delta c}\right)_+^2
$$

give the positive endpoint in the outcome. This is a statement about the canonical map, rather than the selected trial. It uses one frequency only and is compatible with a descendant cost that vanishes as the frequency tends to zero.

## Numerical and exact scope

The right resolvent has even- and odd-$Y$ components, selected by two normal solves for the same new source $f$ at the same support. The warm start is an exact small least-squares combination of the four original columns, using their stored normal Grams and one new short derivative $\delta_0f$. No old trial derivative is evaluated for the warm start.

Both normal solves converged, in $1206$ and $624$ iterations. Their floating relative normal residuals are below $1.95\times10^{-10}$. The exact full residual used by the goal certificate remains much larger; numerical normal convergence does not remove it. These floating diagnostics do not prove global optimality or a support-independent residual floor.

The new trial is rounded to $44$ dyadic bits and projected off energy exactly. The stationary row, its ellipsoid, and the zero lower result are rationally certified with full residual span eleven. The exact new goal archive was reloaded and its certificate reproduced. Only the new goal-source derivative and new goal-trial derivatives were taken; there were no old commutator evaluations or old certificate reruns.

The one goal run took $50.079$ seconds and peaked at $1818558464$ resident bytes, below the $3$ GB cap. The subsequent Cayley contractions took $18.765$ seconds and peaked at $1146372096$ bytes. Both used one BLAS thread; no additional numerical solve was performed. No process remains active.

## Artifact and reproduction

The goal implementation is [output_descendant_selected.py](output_descendant_selected.py). The [initial result](output-descendant-selected.json), [new numerical right trial](output-descendant-selected.npz), and [exact goal archive](output-descendant-selected.trial.json.gz) preserve the initial failed bound, the full new residual norm, the old gap reference and archive hash, and the original exact direction.

The successful no-solve refinement is in [output-descendant-selected-cayley.json](output-descendant-selected-cayley.json), generated by [output_descendant_selected_cayley.py](output_descendant_selected_cayley.py). It retains all exact cross contractions, the shifted row, the new direction, and the rational lower endpoint. Its scalar certificate was reloaded and reproduced without reconstructing a residual or applying another derivative. Existing source trials and earlier archives are unchanged.

To reproduce only the short preflight:

```sh
uv run research/ising-energy-diffusion/work/output_descendant_selected.py
```

To reproduce the one approved goal calculation:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/output_descendant_selected.py --solve
```

To reproduce the authorized new cross contraction from the retained goal:

```sh
uv run research/ising-energy-diffusion/work/output_descendant_selected_cayley.py
```

Once the cross data exist, scalar recomputation uses no derivative or solve:

```sh
uv run research/ising-energy-diffusion/work/output_descendant_selected_cayley.py --recompute-bound
```
