# Invariant weight of the two output sources

Date: 2026-11-15. Scope: one complete support-ten calculation at zero momentum for $q_1=XIY+YIX$ and $q_2=XZY+YZX$. The single regularizer is $\eta=1/10$. This concerns the even-reflection output block of the balanced local vertex, not the earlier odd-reflection current atom.

## Result

The selected two-column refinement gives the actual invariant-weight bound

$$
\boxed{0\preceq W\preceq G_{E,*},\qquad
\|W\|\le0.0111031337616723.}
$$

The exact rational upper matrix, displayed approximately, is

$$
G_{E,*}\simeq
\begin{pmatrix}
0.006878818390969316&-0.004718029518626801\\
-0.004718029518626801&0.005833687570932409
\end{pmatrix}.
$$

This improves the identity upper bound $1$ for every normalized linear combination of the two output sources. The largest-eigenvalue direction of this residual bound is approximately

$$
0.7450121011\,\frac{q_1}{\sqrt2}
-0.6670509495\,\frac{q_2}{\sqrt2}.
$$

The two diagonal bounds alone are approximately $0.00687882$ and $0.00583369$; the cross-Gram increases the worst-direction bound to $0.01110313$. The displayed direction is not claimed to be an eigenvector of the unknown invariant matrix. Its exact algebraic form follows from $(\lambda_+-d,b)$ for $G_{E,*}=\left(\begin{smallmatrix}a&b\\b&d\end{smallmatrix}\right)$ and $\lambda_+=(a+d+\sqrt{(a-d)^2+4b^2})/2$, with normalization. All rational entries and outward eigenvalue enclosures are saved.

The same trial gives a finite-window bound

$$
\boxed{\left\|V^\dagger1_{[-0.01,0.01]}(L_0)V\right\|
\le0.0123352067335357.}
$$

These are small finite upper bounds. Neither a zero atom nor a positive atom is inferred. In particular, no numerical finite-section kernel count enters the result.

## Source normalization and trial

Let $F=(q_1,q_2)$, so $F^\dagger F=2I_2$, and set $V=F/\sqrt2$. The target invariant matrix is

$$
W=V^\dagger P_0V,\qquad 0\preceq W\preceq I_2,
$$

where $P_0$ is the full zero-momentum invariant spectral projection. No finite-section kernel projection is substituted for $P_0$.

The selected raw primitive columns $A=(a_1,a_2)$ minimize the finite trial objective $\|F-\delta A\|^2+\eta^2\|A\|^2$ columnwise, with $\delta=iL_0$. They are even in $Y$ parity and even under reflection. The independent dual columns $B=(b_1,b_2)$ have odd $Y$ parity and even reflection. Both sectors are complete through span ten, and every derivative retains the full exterior span eleven. No first-current corrector, frequency grid, or tensor-rank restriction enters this calculation.

All saved columns are for the raw sources, so each matrix Gram used below includes the factor $1/2$. Define

$$
E=F-\delta A,\qquad G_E=\frac{E^\dagger E}{2},\qquad G_A=\frac{A^\dagger A}{2}.
$$

Since $P_0\delta A=0$, the exact full-space bound is

$$
\boxed{W\preceq G_E.}
$$

This implication requires no numerical convergence claim. The rounded finite vectors and their exact full residuals are sufficient.

## Two-column refinement

The existing derivative/source cross-Grams give a small exact residual refinement without another generator action or solve:

$$
G_\delta=\frac{(\delta A)^\dagger\delta A}{2},\qquad
K=\frac{(\delta A)^\dagger F}{2},\qquad
T=G_\delta^+K.
$$

The inverse/range calculation is exact. With $A_*=AT$,

$$
G_{E,*}=I_2-K^\dagger G_\delta^+K,
\qquad G_{A,*}=T^\dagger G_AT,
$$

$$
W\preceq G_{E,*}\preceq G_E,\qquad
G_E-G_{E,*}=(I_2-T)^\dagger G_\delta(I_2-T).
$$

This is a Loewner residual improvement inside the selected two-dimensional primitive image. It is not a claim of global minimum residual at support ten. The original regularized columns and their Abel certificate remain separate from the mixed atom/window trial. Both primitive Grams, the derivative and source cross-Grams, and the exact mixing matrix are retained.

The exact retune has rank two and is close to the identity:

$$
T\simeq\begin{pmatrix}
1.001527018328&-0.001234270488\\
-0.001227563417&1.002666894912
\end{pmatrix}.
$$

The original atom operator-norm upper bound was $0.0111140411503341$, versus $0.0111031337616723$ after the no-solve refinement. Its primitive Gram changes from

$$
G_A\simeq\begin{pmatrix}
0.1503166219408&-0.1203052062569\\
-0.1203052062569&0.2628495226188
\end{pmatrix}
\quad\text{to}\quad
G_{A,*}\simeq\begin{pmatrix}
0.1510722565785&-0.1213197677150\\
-0.1213197677150&0.2645513755368
\end{pmatrix}.
$$

The slight increase in primitive norm is retained when forming the window bound. It is not discarded in favor of the improved atom residual.

## Finite window and Abel matrix

For the symmetric spectral window $P_{\epsilon}=1_{[-\epsilon,\epsilon]}(L_0)$ and any $\theta>0$,

$$
V^\dagger P_\epsilon V
\preceq(1+\theta)G_{E,*}+(1+\theta^{-1})\epsilon^2G_{A,*}.
$$

Equivalently, each coefficient direction $c$ obeys

$$
\sqrt{c^\dagger V^\dagger P_\epsilon Vc}
\le\sqrt{c^\dagger G_{E,*}c}+\epsilon\sqrt{c^\dagger G_{A,*}c}.
$$

Thus a scalar worst-direction bound is $(\sqrt{\lambda_{\max}(G_{E,*})}+\epsilon\sqrt{\lambda_{\max}(G_{A,*})})^2$. The identity upper bound may cap this scalar norm bound. It does not justify eigenvaluewise clipping of a matrix Loewner bound. A single illustrative window $\epsilon=\eta/10=1/100$ is evaluated from these same Grams, without another source solve.

For this window the saved rational Young parameter is approximately $0.05717873354$, chosen by the fixed trace-balancing formula. Its matrix upper bound is approximately

$$
\begin{pmatrix}
0.007551458308323&-0.005212108829404\\
-0.005212108829404&0.006656379998757
\end{pmatrix}.
$$

The rigorous operator-norm endpoint above comes from the exact rational matrix and outward square-root evaluation; the decimal matrix is only a display. The all-radius formula remains available from the retained two Grams.

At the chosen $\eta$, the original primal and dual columns provide the complete matrix enclosure for

$$
M_V(\eta)=V^\dagger\frac{\eta}{\eta^2+L_0^2}V:
$$

$$
D\preceq M_V(\eta)\preceq P,
\qquad
P=\eta G_A+\frac{G_E}{\eta},
$$

$$
D=\frac{F^\dagger B+B^\dagger F}{2}
-\frac\eta2B^\dagger B-\frac{(\delta B)^\dagger\delta B}{2\eta}.
$$

The exact matrix gap, including both off-diagonal entries, is

$$
P-D=\frac{R_1^\dagger R_1+R_2^\dagger R_2}{2\eta},
\quad R_1=F-\delta A-\eta B,\quad R_2=\delta B+\eta A.
$$

No positive-part clipping of $D$ is used. A positive finite-frequency response lower bound does not supply a positive atom lower bound, and a finite residual upper bound does not prove a zero atom.

The actual matrix endpoints at $\eta=0.1$ are, approximately,

$$
D\simeq\begin{pmatrix}
0.01542404740315&-0.01041749726309\\
-0.01041749726309&0.02036433135557
\end{pmatrix},
\qquad
P\simeq\begin{pmatrix}
0.08385756795445&-0.05926145308324\\
-0.05926145308324&0.08470677609318
\end{pmatrix}.
$$

These are Loewner inequalities, not entrywise bounds on off-diagonal entries. The original matrix gap and both exact defect Grams are retained, so every source combination can be assessed without another solve.

## Artifact and reproduction

The numerical wrapper is [output_atom_solver.py](output_atom_solver.py), and the exact matrix certificate is [output_atom_certificate.py](output_atom_certificate.py). The [result](output-atom-span-ten.json), [numerical columns](output-atom-span-ten.npz), and [exact four-column archive](output-atom-span-ten.trial.json.gz) retain the full residual and primitive Grams, the independent dual certificate, the small mixing matrix, source normalization, and worst-direction information.

The compact [output-atom-summary.json](output-atom-summary.json) indexes the exact bounds and archive. All four original columns and both raw sources passed exact readback, including the matrix gap, mixed residual improvement, and window bound. The mixed primitive is reproduced from the archived original columns and exact $T$, without rounding it again.

The two shared sparse maps occupy $81805316$ bytes and took $16.732$ seconds to assemble. The primitive solves used $1022$ and $1040$ CG iterations, and the dual solves used $666$ and $673$. All four converged, with floating relative normal residual below $1.98\times10^{-10}$. These numerical diagnostics select the trials; exact rational arithmetic supplies the atom, window, and Abel enclosures.

Numerical selection took $39.681$ seconds. The first full run took $251.344$ seconds including its wait for the exact certificate helper, with peak resident memory $1653014528$ bytes, below $1.66$ GB. One BLAS thread was used. No second regularizer, support choice, or source sector was run, and no process remains active.

From the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/output_atom_solver.py
```

The scalar/matrix index can be regenerated without solving or differentiating any trial:

```sh
uv run research/ising-energy-diffusion/work/output_atom_solver.py --summarize-existing
```
