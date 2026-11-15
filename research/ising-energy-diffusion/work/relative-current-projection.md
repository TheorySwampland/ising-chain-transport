# Exact relative-current projection of selected descendants

The six saved sources $z=Ca$ from the [joint-corrector calculation](joint-descendant.md) have now been decomposed using the exact infinite relative-current channel. The separated channel, $r\ge4$, captures only $0.67$–$5.84$ parts per million of $\|z\|^2$. Adding the four Hermitian contacts raises the captured fraction to approximately 8.13%–9.66%.

The forced local component $\beta v$, $v=XY+YX$, remains separate: it is orthogonal to every contact-completed relative current. After removing both the completed channel and this local component, the remaining squared norm is approximately 42%–47% of the source at unit frequencies and 60%–61% at the transfer-curve point. None of the conservative full-source Abel bounds obtained from this decomposition improves the retained direct descendant certificate.

No optimization or new response solve was performed. The [projection data](relative-current-projection-data.json) contain exact algebraic coefficients, rational outward intervals, geometric tails, source fingerprints, and all comparison bounds.

## Source and physical channel

The inputs are the joint first trial $a$ and sequential first trial $a_0$ in each of three exact archives: support six at $\eta=\rho=1$, support eight at the same parameters, and support eight at $(\eta,\rho)=(8/27,4/9)$. Every input is a selected rational vector for the physical source $j=g(YZ-ZY)$, with $g=7/5$ and $h=1809/2000$. None is identified with the infinite-volume canonical corrector.

The balanced vertex is $C=(\mathsf T_L-\mathsf T_R)/2$. The relative currents use the physical local density and current

$$
e_x=Z_xZ_{x+1}+\frac g2(X_x+X_{x+1})+\frac h2(Z_x+Z_{x+1}),
$$

$$
j_x=g(Y_xZ_{x+1}-Z_{x-1}Y_x),\qquad
\mathcal D_r=j_0e_r-e_0j_{r+1}\quad(r\ge4).
$$

The [source-extraction script](relative_current_projection.py) forms these local products before translation anchoring. This retains the density offsets that determine the Gram matrix. For the contact extension, $\mathcal D_0,\ldots,\mathcal D_3$ use the centered Hermitian Jordan convention and the authoritative [contact archive](relative-contact-check.json).

## Infinite separated projection

Put $i=r-4$, $\chi=15112481/4000000$, and

$$
q=\frac{\sqrt\chi-1}{\sqrt\chi+1}\simeq0.3205918787202504.
$$

The exact separated Gram matrix is

$$
G_{ij}=4g^2c(i-j),\qquad
c(0)=\frac{\chi+1}{2},\qquad c(\pm1)=\frac{\chi-1}{4}.
$$

For $d_i=\langle\mathcal D_{i+4},z\rangle$, its full half-line inverse is

$$
(G^{-1})_{ij}=
\frac{(-q)^{|i-j|}-(-q)^{i+j+2}}{4g^2\sqrt\chi}.
$$

Each $\mathcal D_r$ has minimum span $r+1$ and maximum span $r+3$. Hence a support-$R$ source has $d_r=0$ for $r\ge R$: there are two potentially nonzero overlaps for $R=6$ and four for $R=8$. This finite overlap support does not make the projection coefficient sequence finite.

If $N$ is the last nonzero overlap index and $f=G^{-1}d$, then

$$
f_{N+n}=(-q)^n f_N\quad(n\ge0),
$$

$$
\|\Pi_{\rm sep}z\|^2=d^Tf,\qquad
\|f\|_1=\sum_{i=0}^{N-1}|f_i|+\frac{|f_N|}{1-q}.
$$

The [radical helper](relative_current_radical.py) evaluates these expressions in $\mathbb Q(\sqrt\chi)$, checks the boundary and tail recurrence exactly, and encloses the scalars using rational integer-square-root bounds. The coefficient signs used in the absolute values are decided algebraically. A finite principal Gram inverse is never substituted for the half-line inverse.

This is a static Gram inverse. It is distinct from the frequency-dependent Green upper bound on the Abel kernel in [the spatial Green theorem](relative-current-green.md).

## Contact completion

Write the full Gram matrix in contact/tail blocks, with contacts $0,1,2,3$ and tail $r\ge4$. The finite-rank extension uses

$$
S=G_{cc}-G_{ct}G_{tt}^{-1}G_{tc},\qquad
w=d_c-G_{ct}G_{tt}^{-1}d_t,
$$

$$
c=S^{-1}w,\qquad
\alpha=G_{tt}^{-1}(d_t-G_{tc}c).
$$

Then

$$
\Pi_{\rm all}z=\sum_{i=0}^3c_i\mathcal D_i+\sum_{r\ge4}\alpha_r\mathcal D_r,
\qquad
\|\Pi_{\rm all}z\|^2=d_t^TG_{tt}^{-1}d_t+w^TS^{-1}w.
$$

The contact Gram and contact–tail overlaps are computed exactly from the physical Pauli vectors. The only nonzero contact–tail coupling is between $\mathcal D_3$ and $\mathcal D_4$. The exact Schur rank is **four**. The implementation nevertheless tests rank and range algebraically rather than assuming invertibility or applying a numerical cutoff.

The new tail forcing lies in $\mathbb Q(\sqrt\chi)$ and again has a finite prefix followed by its exact geometric coefficient tail. Completion changes the tail coefficients as well as adding the four contacts; simply adding contact vectors to the old separated projection would be incorrect.

## Forced local component and remainder

For every selected source,

$$
\beta=\frac{\langle v,z\rangle}{2}
=\frac{\langle j,j-\delta a\rangle-2g^2}{4h},\qquad v=XY+YX.
$$

This forced-contact identity was checked exactly. Since $\|v\|^2=2$ and $v\perp\mathcal D_r$ for all completed separations,

$$
z=\Pi_{\rm all}z+\beta v+w_\perp,
$$

$$
\|w_\perp\|^2=\|z\|^2-\|\Pi_{\rm all}z\|^2-2\beta^2.
$$

All three terms are orthogonal in the fluctuation Hilbert norm. The projection and remainder generally have infinite tails even though $z$ is local; their opposite tails cancel in the sum. This static orthogonality does not imply orthogonality in the Abel metric.

## Six-source decomposition

All norm entries in the following table are squared norms. Decimal displays are approximate; exact $a+b\sqrt\chi$ expressions and rational outward intervals are retained in the data. “Curve” means $(\eta,\rho)=(8/27,4/9)$.

| Source | $\|z\|^2$ | Separated projection | Completed projection | Forced $\|\beta v\|^2$ | Final $\|w_\perp\|^2$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Support 6, unit, joint | 0.889433 | $5.19572\times10^{-6}$ | 0.0727868 | 0.439239 | 0.377407 |
| Support 6, unit, sequential | 1.014432 | $5.48754\times10^{-6}$ | 0.0880266 | 0.478389 | 0.448017 |
| Support 8, unit, joint | 0.983050 | $2.60506\times10^{-6}$ | 0.0799547 | 0.458246 | 0.444849 |
| Support 8, unit, sequential | 1.136500 | $7.59946\times10^{-7}$ | 0.0971241 | 0.501598 | 0.537777 |
| Support 8, curve, joint | 3.198059 | $3.76392\times10^{-6}$ | 0.3089753 | 0.973168 | 1.915916 |
| Support 8, curve, sequential | 3.386562 | $6.95235\times10^{-6}$ | 0.3235133 | 0.991824 | 2.071225 |

The coefficient norms include the entire infinite tail. For completion, the final column below is $\sum_{i=0}^3|c_i|+\|\alpha\|_1$; it is not the separated projection's coefficient norm.

| Source | $\beta$ | Separated $\|f\|_1$ | Completed tail $\|\alpha\|_1$ | Completed total coefficient $\ell^1$ |
| --- | ---: | ---: | ---: | ---: |
| Support 6, unit, joint | −0.468636 | 0.000564065 | 0.000575540 | 0.122274 |
| Support 6, unit, sequential | −0.489075 | 0.000646114 | 0.000734627 | 0.134866 |
| Support 8, unit, joint | −0.478668 | 0.000625656 | 0.000650244 | 0.128235 |
| Support 8, unit, sequential | −0.500799 | 0.000427505 | 0.000719747 | 0.141686 |
| Support 8, curve, joint | −0.697556 | 0.000862952 | 0.001685728 | 0.253304 |
| Support 8, curve, sequential | −0.704210 | 0.001075231 | 0.001742062 | 0.258119 |

Contact completion is therefore a substantial change to the static projection, while the forced $v$ component and a large orthogonal remainder persist. Joint source adaptation does not place the selected descendant predominantly inside the relative-current channel.

## Rigorous Abel bounds

For a separated coefficient sequence, the uniform theorem gives

$$
\eta m_{\mathcal Df}(\rho)\le\eta C_{\rm rel}\|f\|_1^2,
\qquad C_{\rm rel}=2g\chi^{3/2}.
$$

The exact cumulative sequence $F_m=\sum_{r\ge m}f_r$ has a geometric tail as well. With $\sigma=\sum_rf_r$ and $A_3=B_3$, the [contact primitive](relative-current-contact.md) gives

$$
\mathcal Df=\delta\left(\sigma B_3+\sum_{m\ge4}F_mP_m\right),
$$

$$
\eta m_{\mathcal Df}(\rho)
\le\eta\rho\left(|\sigma|\|B_3\|+\chi\|F\|_2\right)^2.
$$

The contact norm is reused from the authoritative archive:

$$
\|B_3\|^2=\frac{5415184313482581}{128000000000000}.
$$

For the completed projection, the primitive is

$$
b=\sum_{i=0}^3c_iB_i+\sigma B_3+\sum_{m\ge4}F_mP_m.
$$

The finite part's squared norm is evaluated with the exact Gram matrix of $B_0,\ldots,B_3$, and its norm is combined with $\chi\|F\|_2$ by the triangle inequality. The old separated $C_{\rm rel}\|f\|_1^2$ bound alone is not applied to the completed source.

For the full source, channel and complement bounds are combined through

$$
\sqrt{\eta m_z(\rho)}
\le\sqrt{\eta m_{\Pi z}(\rho)}
+\sqrt{\eta m_{(I-\Pi)z}(\rho)},
$$

using the complement's bound $\eta\|(I-\Pi)z\|^2/\rho$. The result is intersected with the trivial full-source bound $\eta\|z\|^2/\rho$. No dynamic cross term is discarded.

The following upper bounds are rounded outward. In every case the resulting full-source bound equals the trivial norm bound and is weaker than the retained direct certificate.

| Source | Best separated-channel bound | Completed-channel primitive bound | Full-source decomposition bound | Retained direct upper bound |
| --- | ---: | ---: | ---: | ---: |
| Support 6, unit, joint | $6.543\times10^{-6}$ | 0.017404 | 0.889433 | 0.067244 |
| Support 6, unit, sequential | $8.585\times10^{-6}$ | 0.022579 | 1.014432 | 0.082283 |
| Support 8, unit, joint | $8.050\times10^{-6}$ | 0.019106 | 0.983050 | 0.072311 |
| Support 8, unit, sequential | $1.807\times10^{-6}$ | 0.025059 | 1.136501 | 0.089840 |
| Support 8, curve, joint | $1.047\times10^{-6}$ | 0.011623 | 2.132040 | 0.072986 |
| Support 8, curve, sequential | $2.774\times10^{-6}$ | 0.012825 | 2.257709 | 0.091701 |

These are bounds for $\eta m(\rho)$ of the indicated sources. They are not response values inferred from static norm fractions. The [finite-contact completion theorem](relative-current-green.md) further shows that the added contact projection is a fixed bounded coboundary map on the first corrector. For a critical family its weighted Abel cost is $O(\rho)$, even if its Hilbert norm fraction is substantial. The static fractions above therefore do not identify the leading low-frequency contribution.

## Verification and reproduction

The source script checks the physical separated Gram, minimum and maximum spans, reflection and $Y$ parity, contact orthogonality, and the relative-current continuity identity. Each selected source satisfies the forced-contact identity exactly. The radical helper checks the full half-line recurrence and its homogeneous tail, and solves the contact Schur system by exact rank/range elimination. All source and remainder squared norms are nonnegative by exact algebraic comparison.

The [overlap record](relative-current-projection-overlap.json) contains the rational forcing and archive fingerprints. The [separated record](relative-current-projection-separated.json) preserves the original half-line-only results. The [final record](relative-current-projection-data.json) adds the contact-completed projection, coefficient tails, exact primitive Gram calculations, and comparisons with the previously certified descendant bounds. Forty-digit rational root enclosures are used; the exact quadratic-field expressions remain authoritative.

Reproduce all six sources with:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/relative_current_projection.py \
    --output research/ising-energy-diffusion/work/relative-current-projection-data.json
```

The scalar-only continuation can instead reuse `--overlap-input research/ising-energy-diffusion/work/relative-current-projection-separated.json`; input archive fingerprints are checked. The retained extraction and exact-field passes each took less than one second. No old optimization or response certificate was rerun.

## Remaining issue

The infinite-channel projection is now quantified for the six explicit sources, with contact completion and all geometric tails retained. A substantial component remains orthogonal to both the completed channel and the forced local $v$. Its static norm does not determine its low-frequency response. The [stress-source reduction](stress-channel-reduction.md) and the contact-coboundary theorem control particular parts analytically, but these finite selected-source decompositions do not supply a uniform bound for the remaining family or a diffusion theorem.
