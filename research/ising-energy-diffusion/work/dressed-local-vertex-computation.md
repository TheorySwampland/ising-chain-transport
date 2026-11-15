# Dressed local vertex at one momentum

Date: 2026-11-15. Scope: one physical momentum point $t=\tan(k/2)=1/2$, $z=1$, $\eta=4/5$, with complete span-eight trial spaces and full span-nine residuals. The comparison removes only the actual local component $C_b$ of the balanced endpoint vertex. It retains the moving symmetric energy density, physical current, remaining endpoint vertex, and full cosine term.

## Result

The exact certificates enclose both physical symmetric-density memories:

| Bath | Certified memory |
|---|---|
| Full balanced bath | $[0.5516760553121832,\ 0.5801318342961605]$ |
| Only $C_b$ removed | $[0.5510066520468999,\ 0.5796350746621101]$ |

The displayed intervals are widened from the exact rational endpoints. The correlated paired certificate gives the stronger direct comparison

$$
\boxed{M_+-M_-\in[-0.0039163728856792,\ 0.0050751652896876].}
$$

Its stationary center is $0.0005793962020042061$, but its certified error radius is $0.004495769087683350$. The sign is therefore **unresolved**. Using separate entry disks would give the larger error radius $0.007671450371674044$; the retained residual Grams materially sharpen the result without new trial solves.

This point provides a correctly normalized dressed comparison and a certified bound on its possible effect, not evidence for a nonzero limiting channel correction. The calculation stops at the agreed support eight; no larger support or second momentum was run to force a sign.

## Physical target and rational gauge

In the balanced representation,

$$
\widehat L_k=L_0+sC+(c-1)F_\Sigma,
\quad s=2\sin(k/2)=\frac2{\sqrt5},\quad c=\cos(k/2)=\frac2{\sqrt5},
$$

$$
E_k=ZZ+c(gX+hZ),\qquad j=g(YZ-ZY),\qquad
C_b=\frac g2\sum_{i=1}^2\bigl(|p_i\rangle\langle q_i|+|q_i\rangle\langle p_i|\bigr),
$$

where $p_1=XIZ-ZIX$, $p_2=XZZ-ZZX$, $q_1=XIY+YIX$, and $q_2=XZY+YZX$. Both projected baths use $Q_{E_k}$; the modified bath is $Q_{E_k}(\widehat L_k-sC_b)Q_{E_k}$. Since $C_bE_k=0$, both retain $\widehat L_kE_k=-s j$ and the same density/source normalization.

An exact inverse of the balanced diagonal gauge gives entirely Gaussian-rational coordinates. Set

$$
w=e^{ik}=\frac{3+4i}{5},\qquad
e_k=ZZ+\frac{1+w}{2}(gX+hZ),\qquad
j_k=g(wYZ-ZY).
$$

The source norm is $2g^2$ and the density norm is

$$
s_e(k)=1+\frac45(g^2+h^2)=\frac{16112481}{5000000}.
$$

The physical symmetric-density memories compared below are

$$
M_\pm=\frac1{s_e(k)}\Re\langle j_k,(\eta-\delta_\pm)^{-1}j_k\rangle,
$$

with $\delta_+=Q_{e_k}\delta_kQ_{e_k}$ and $\delta_-=\delta_+-D_b$. Here

$$
r_1=(w-1)XIZ+(\bar w-1)ZIX,\qquad
r_2=(w-1)XZZ+(\bar w-1)ZZX,
$$

$$
D_b=\frac g2\sum_{i=1}^2\bigl(|r_i\rangle\langle q_i|-|q_i\rangle\langle r_i|\bigr)
=G_k^\dagger(i s C_b)G_k.
$$

Thus the removal includes the correct momentum factor and gauge phases. The full raw finite-momentum commutator retains the cosine term automatically. The focused gauge check also compares against $L_0+sC+(c-1)F_\Sigma$ and explicitly retains $F_\Sigma=F_L+F_R-2F_1$, including the one-site cancellation.

The older fixed-$q$ memory archive uses source $ZY$ and prefactor $4g^2/\chi$. Its endpoints are not reused as endpoints for this observable. Only its numerical trials provide a warm start, projected onto the correct moving energy complement and with the local primitive correction following $j_k=-2gZY-(w/2)\delta_k(gX+hZ)$.

## Dressed finite matrix and paired certificate

Let $W=(r_1,r_2,q_1,q_2)$, $S=\operatorname{diag}(1,1,-1,-1)$, and

$$
J=\frac g2\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},\qquad D_b=WJW^\dagger.
$$

The factors $i s$ are already in $r_i$; no additional sine or factor two is inserted. With $R_\pm=(\eta-\delta_\pm)^{-1}$ and $a_\pm=W^\dagger R_\pm j_k$, the exact cross-bath identity is

$$
\boxed{M_+-M_-=-\frac{a_+^\dagger SJa_-}{s_e(k)}.}
$$

This uses linear $Y$ parity, which anticommutes with both projected generators and has signs $(+,+,-,-)$ on the four local sources and sign $-$ on $j_k$. It preserves reality of the current memory. The zero-momentum reflection-block formula is not substituted at nonzero momentum.

Each bath has four local resolvent trials in addition to its current primal–dual pair. For sources $f_i\in\{r_1,r_2,q_1,q_2,j_k\}$ and right trials $x_i$, define full residuals $\epsilon_i=f_i-(\eta-\delta)x_i$. The stationary bilinear center and its error are

$$
\widehat R_{ij}=\langle f_i,x_j\rangle+
\langle\sigma_i\Pi_Yx_i,\epsilon_j\rangle,
\qquad
\left|\langle f_i,Rf_j\rangle-\widehat R_{ij}\right|
\le\frac{\|\epsilon_i\|\,\|\epsilon_j\|}{\eta}.
$$

The exact data retain all twenty-five entries and their radii, the complete residual Gram, and the joint Hermitian stationary enclosure from [the chiral response certificate](chiral-response-certificate.md). The difference certificate evaluates the paired identity at the stationary current/local centers and bounds the error using both entry disks and the correlated residual Grams, taking the better bound. It does not require a certified inverse of an uncertain feedback matrix.

For the correlated bound, set $B=SJ$, $G_\pm^{\rm adj}=S[\langle\epsilon_i,\epsilon_j\rangle]_{i,j\le4}S$, and $\kappa_\pm=\|\epsilon_{j,\pm}\|/\eta$. With center vectors $\widehat a_\pm$, the numerator error is at most

$$
\begin{aligned}
&\kappa_+\sqrt{(B\widehat a_-)^\dagger G_+^{\rm adj}(B\widehat a_-)}
+\kappa_-\sqrt{(B^\dagger\widehat a_+)^\dagger G_-^{\rm adj}(B^\dagger\widehat a_+)}\\
&\qquad+\kappa_+\kappa_-\sqrt{\operatorname{tr}(G_+^{\rm adj}B G_-^{\rm adj}B^\dagger)}.
\end{aligned}
$$

All square roots receive rational outward upper bounds. The same identity is split into its two actual vertex terms to report which local matrix elements contribute, holding both dressed resolvents fixed. Those terms are not separate experiments removing one channel at a time.

## Form-factor content

The stationary current/local form factors $a_i=\langle W_i,Rj_k\rangle$ have negligible real centers in this gauge. The table displays their imaginary centers together with certified complex-disk radii. The exact complex centers and full matrices are saved.

| Local source | Full-bath $\operatorname{Im}\widehat a_i$ | Full radius | Removed-bath $\operatorname{Im}\widehat a_i$ | Removed radius |
|---|---:|---:|---:|---:|
| $r_1$ | $0.02746483760$ | $0.06568056771$ | $0.05041062290$ | $0.06754219884$ |
| $r_2$ | $0.05289823226$ | $0.06191264748$ | $0.04098116564$ | $0.06170517954$ |
| $q_1$ | $-0.07622467156$ | $0.04487519714$ | $-0.07846937842$ | $0.04977831195$ |
| $q_2$ | $0.03147987197$ | $0.04721745171$ | $0.03857050260$ | $0.05143149393$ |

In particular, the dressed current–$q_1$ matrix element is nonzero in both baths: even its imaginary-coordinate enclosure excludes zero. The remaining current/local disks are too wide to establish their signs.

The two algebraic contributions to the exact cross-bath identity show partial cancellation at their centers:

| Actual vertex pair | Stationary contribution center | Certified contribution interval |
|---|---:|---|
| $(p_1,q_1)$ | $+0.001302833914$ | $[-0.0019496028357776,\ 0.0045552706628145]$ |
| $(p_2,q_2)$ | $-0.000723437712$ | $[-0.0031483980918368,\ 0.0017015226688084]$ |

These are the terms of $R_+D_bR_-$ with the full and removed resolvents held fixed. Their signs remain uncertified, and the intervals are not summed to obtain the sharper joint bound. The positive first-channel and negative second-channel centers help explain the small total center; they do not prove a channel-by-channel response ordering.

The removed-bath dressed matrix is $T_-=W^\dagger R_-W$. Evaluating the exact feedback formula

$$
\frac{j_k^\dagger R_-W\,J(I-T_-J)^{-1}W^\dagger R_-j_k}{s_e(k)}
$$

at its stationary matrix centers gives $0.0005908082125108632$. This is a diagnostic value, close to the paired center, not an additional certified endpoint. The rigorous result above avoids inversion of uncertain matrix data and retains all feedback through the full-bath local form factors.

The later [selected-cost postprocessing](physical-selected-cost-certificate.md) uses the saved correlated matrix enclosure to bound the positive quantities $E_0$ and $B_{\rm eff}$ rigorously. It requires no new trial solve or commutator action. Those cost bounds do not replace the paired memory interval or resolve its sign.

## Artifact and reproduction

The numerical implementation is [dressed_local_vertex_solver.py](dressed_local_vertex_solver.py); its exact action and certificate are in [balanced_memory_certificate.py](balanced_memory_certificate.py). The [result](dressed-local-vertex-span-eight.json), [numerical trials](dressed-local-vertex-span-eight.npz), and [exact trial archive](dressed-local-vertex-span-eight.trial.json.gz) preserve both baths, the moving density and current, all local sources, both current pairs, all five resolvent trials per bath, and their exact form/residual-Gram certificates.

All exact trials and form certificates were reloaded and reproduced, and the archived source and density metadata were decoded exactly. The new gauge checks passed, including the one-site $F_\Sigma$ correction and the exact transformed local vertex. Every numerical solve converged; their normal residuals are at most $1.96\times10^{-10}$. Exact certification does not depend on those numerical tolerances. The single-thread run took $43.013$ seconds and peaked at $995213312$ resident bytes, below $1$ GB. No process remains active.

From the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/dressed_local_vertex_solver.py
```
