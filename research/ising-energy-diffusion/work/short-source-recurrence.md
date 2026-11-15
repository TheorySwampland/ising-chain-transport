# Nonlocal recurrence for the two excluded short sources

Date: 2026-11-15. Status: exact source reductions and rigorous closure limitations for two natural infinite-support ansätze. No unconditional Abel bound, Hilbert inverse, or quasilocal inverse for the two sources is established.

## Result

Consider the actual balanced-vertex sources

$$
q_1=XIY+YIX,\qquad q_2=XZY+YZX.
$$

[The local range theorem](local-source-range.md) excludes an exact finite-local primitive for either source at every span. This note does not extend that exclusion to all infinite-support vectors. It identifies what two concrete nonlocal approaches must add to succeed:

* Completing the relative energy-current channel in its natural $\ell^2$ coefficient norm does not place either source in that channel, even after a finite local derivative is added. An infinite energy-pair primitive with square-summable coefficients cannot invert either source.
* The scalar string family $XZ^nX$ has an exact recurrence, but each string produces independent interior-$Y$ outputs. These outputs prevent critical correctors within the scalar family, even after correction by the known ten-dimensional local source image. A larger coupled family must cancel those outputs explicitly.

There is a useful exact spectral reduction to four-site insertion sources:

$$
\boxed{
q_1=\delta B_1+\frac1g T_1,
\quad T_1=ZYIZ+ZIYZ,
\qquad
q_2=\delta B_2+\frac1g T_2,
\quad T_2=ZYZZ+ZZYZ.}
\tag{1}
$$

These identities retain all contact and exterior terms. They transfer, rather than solve, the low-frequency question.

## Exact local reduction

Use the established primitives $\delta a_v=XY+YX$ and $\delta a_z=ZYZ$ from [local-source-inverse.md](local-source-inverse.md). Define

$$
B_1=\frac{XIZ+ZIX}{2g}
+\frac{hZIZ+ZZZ}{2g^2}-\frac{a_z}{g},
$$

$$
B_2=\frac{XZZ+ZZX}{2g}+\frac{XX}{2}+ha_v
+\frac{hZZZ+ZIZ}{2g^2}-\frac{ha_z}{g}.
\tag{2}
$$

Both have span at most three. To verify (1), the relevant endpoint identities are

$$
\delta(XIZ+ZIX)
=2gq_1-2h(YIZ+ZIY)-2(YZZ+ZZY)-2T_1,
$$

$$
\delta(XZZ+ZZX)
=2g(q_2+XYZ+ZYX)-2h(YZZ+ZZY)
-2(YIZ+ZIY)-2T_2.
\tag{3}
$$

The remaining terms are in the attained local image:

$$
\delta ZIZ=2g(YIZ+ZIY),\qquad
YZZ+ZZY=\delta\left(\frac{ZZZ}{2g}-a_z\right),
$$

$$
XYZ+ZYX=\delta(-XX/2-ha_v).
$$

Substitution proves (1). The exact norms at the specified parameters are

$$
\|B_1\|^2=\frac{87282389767361}{181030507338240},
\qquad
\|B_2\|^2=\frac{498710386015361}{553190400000000}.
\tag{4}
$$

For either $i=1,2$, the Abel norm and spectral-window triangle inequalities give

$$
\boxed{
\left|\sqrt{m_{q_i}(\rho)}-\frac1{|g|}\sqrt{m_{T_i}(\rho)}\right|
\le\sqrt\rho\,\|B_i\|,}
$$

$$
\left\|\mathbf1_{[-\epsilon,\epsilon]}(L_0)
\left(q_i-\frac1gT_i\right)\right\|
\le\epsilon\|B_i\|,
\qquad
P_0^{\rm inv}q_i=\frac1gP_0^{\rm inv}T_i.
\tag{5}
$$

Thus bounded Abel response near zero, or zero invariant weight, for $T_i$ would give the corresponding statement for $q_i$, and conversely. The four-site sources in (1) have not been shown to satisfy either bound.

## Why the completed relative-current channel is insufficient

Let $\mathcal D_r$ be the Hermitian relative energy currents, including the finite contacts, from [relative-current-contact.md](relative-current-contact.md). Every fixed $\mathcal D_r$ is a finite-local derivative. The separated map

$$
\mathcal D f=\sum_{r\ge4}f_r\mathcal D_r
$$

is bounded and bounded below on $\ell^2$, by its exact Gram multiplier. Its range is therefore closed.

There is also an elementary coefficient that identifies every sufficiently separated source individually. The word

$$
W_r=ZYI^{r-1}ZZ,\qquad r\ge4,
$$

occurs in $\mathcal D_r$ with coefficient $-g$ and in no other $\mathcal D_s$. It comes from $-gZ_{-1}Y_0$ in $j_0$ multiplied by the bond $Z_rZ_{r+1}$ in $e_r$. The other current-energy product starts with a different pair, so it cannot produce this word. Consequently

$$
\langle W_r,\mathcal D f\rangle=-gf_r.
\tag{6}
$$

Suppose a finite local source obeyed

$$
q_i=\delta a_{\rm loc}+\mathcal D f,
\qquad f\in\ell^2,
$$

with $a_{\rm loc}$ finite local. At sufficiently large $r$, both finite terms have zero $W_r$ coefficient, so (6) forces $f_r=0$. Thus $f$ is finitely supported, and $\mathcal Df$ is itself a finite-local derivative. This would give a finite-local inverse of $q_i$, contradicting the established range theorem. Hence

$$
\boxed{
q_i\notin\delta(\text{finite local vectors})
+\operatorname{ran}\mathcal D,
\qquad i=1,2.}
\tag{7}
$$

The statement is about this specified sum; it does not assert closedness of the union of all finite-local derivative spaces.

In particular let

$$
\mathcal U=\mathcal F_{10}
+\operatorname{span}\{\mathcal D_0,\mathcal D_1,\mathcal D_2,\mathcal D_3\}
+\operatorname{ran}\mathcal D.
$$

This is a closed subspace, because it adds only finite-dimensional spaces to the closed separated range. Equation (7) implies $\operatorname{dist}(q_i,\mathcal U)>0$. In fact $q_1$ is orthogonal to $\mathcal U$: the local image excludes its coordinate, the first two current contacts have no $XIY,YIX$ coefficient, and every later current monomial has weight at least three. The source $q_2$ has nonzero current-channel components, but is not exhausted by them.

These are static Hilbert-space statements. They neither provide a spectral gap for either source nor imply that its Abel response diverges.

## Infinite energy-pair primitive

The same coefficient argument rules out a natural Hilbert inverse ansatz. Let

$$
\mathcal P f=\sum_{r\ge4}f_rP_r,
\qquad P_r=e_0e_r,
\qquad f\in\ell^2.
$$

The pair Gram multiplier lies between $1$ and $\chi^2$, so $\mathcal P$ is bounded and bounded below. The continuity identity and bounded packet maps extend the derivative to this whole range:

$$
\delta\mathcal P f
=-f_4\mathcal D_3
+\sum_{r\ge4}(f_r-f_{r+1})\mathcal D_r.
\tag{8}
$$

This proves $\mathcal Pf\in D(\delta)$ and retains the lower contact. If $\delta(a_{\rm loc}+\mathcal Pf)=q_i$, equation (6) implies that $f_r-f_{r+1}$ vanishes eventually. A square-summable sequence with a constant tail has zero tail, so $f$ is finite. The proposed inverse again becomes finite local, which is impossible.

Thus an energy-pair Hilbert completion plus a finite local correction does not invert $q_i$. A critical-corrector construction using a larger source space is not excluded by this argument.

## Scalar string recurrence with every boundary term

For $n\ge1$ introduce

$$
F_n=XZ^nX,
\quad Q_n=YZ^nX+XZ^nY,
$$

$$
R_n=YIZ^{n-1}X+XZ^{n-1}IY,
\quad U_n=ZYZ^nX+XZ^nYZ,
$$

$$
V_{n,j}=XZ^{j-1}YZ^{n-j}X,
\qquad 1\le j\le n.
$$

The two endpoint longitudinal fields, the interior transverse fields, the two inward bonds, and the two exterior bonds give respectively

$$
\boxed{
\delta F_n=-2hQ_n
+2g\sum_{j=1}^nV_{n,j}-2R_n-2U_n.}
\tag{9}
$$

The inward bonds are responsible for the identity letters in $R_n$; they cannot be replaced by a change in string length. At the first step,

$$
\boxed{
\delta XZX=-2hq_2+2gXYX-2q_1-2(ZYZX+XZYZ).}
\tag{10}
$$

Thus the third excluded local source $XYX$ is generated immediately, even though $CXYX=0$. Its absence from the endpoint vertex's range does not allow it to be dropped from an attempted inverse equation.

The words $V_{n,j}$ are orthonormal and occur in no $Q_m,R_m,U_m$ and no other interior insertion. Therefore for a finite scalar string sum $a_b=\sum_{n\ge1}b_nF_n$,

$$
\boxed{
\left\|\Pi_V\delta a_b\right\|^2
=4g^2\sum_{n\ge1}n|b_n|^2,}
\tag{11}
$$

where $\Pi_V$ projects onto these interior-$Y$ words. The four families in (9) are mutually orthogonal, including at different $n$, so the full norm is also explicit:

$$
\boxed{
\|\delta a_b\|^2
=4g^2\sum_{n\ge1}n|b_n|^2
+(8h^2+16)\sum_{n\ge1}|b_n|^2.}
\tag{12}
$$

It follows that the Hilbert string sum lies in the generator domain exactly when $\sum n|b_n|^2<\infty$. Geometrically decreasing coefficients do meet that domain condition, but they do not cancel the interior insertion source in (11).

## Residual floor for the scalar ansatz

Allow any additional primitive whose derivative belongs to $\mathcal F_{10}$. Projection onto the three mutually orthogonal excluded coordinates $(q_1,q_2,XYX)$ sees only $b_1$:

$$
\Pi_{\rm exc}\delta a_b
=b_1(-2q_1-2hq_2+2gXYX).
$$

The known local-image correction has zero projection there. Using $\|q_1\|^2=\|q_2\|^2=2$, $\|XYX\|^2=1$, and minimizing over the scalar $b_1$ gives

$$
\boxed{
\|q_1-\delta a\|^2
\ge\frac{2(g^2+2h^2)}{g^2+2+2h^2}
=\frac{14384962}{11192481}
\simeq1.28523443551,}
$$

$$
\boxed{
\|q_2-\delta a\|^2
\ge\frac{2(g^2+2)}{g^2+2+2h^2}
=\frac{1760000}{1243609}
\simeq1.41523581769.}
\tag{13}
$$

These estimates hold for every finite sum and every graph-domain infinite scalar sum in this ansatz. Thus neither source has a critical-corrector family of that form. They are not lower bounds on the unrestricted optimal residual.

Even adding the entire completed relative-current source space does not close this scalar ansatz. Every vector in $\mathcal U$ is orthogonal to the insertion space $\operatorname{ran}\Pi_V$: a current-energy monomial cannot have $X$ at both occupied endpoints, and $\mathcal F_{10}$ excludes these words as well. Equation (11) implies that convergence of $u_k+\delta a_{b_k}$, with $u_k\in\mathcal U$, makes $b_k$ Cauchy in $\ell^2(n)$. Equation (12) then makes $\delta a_{b_k}$ converge, and closedness of $\mathcal U$ shows that $\mathcal U+\operatorname{ran}(\delta|_{\rm scalar\ strings})$ is closed. If $q_i$ lay in that sum, its zero insertion projection would force $b=0$, contradicting $q_i\notin\mathcal U$. Hence each source also has a positive static distance from this combined ansatz. No explicit sharp distance for that larger class is claimed.

## Closure condition left open

A successful string construction must introduce additional primitive families whose derivatives cancel the entire set $V_{n,j}$, not just the endpoint recurrence. The first of those new sources is the independently excluded coordinate $XYX$. A successful relative-coordinate construction must likewise add a channel beyond the completed energy-pair and relative-current ranges; their unique exterior marker already forces any exact local output to terminate.

The reduced four-site sources $T_1,T_2$ in (1) are concrete alternatives for such an enlarged calculation. The present identities do not provide a bounded or contractive inverse on the resulting coupled system. In particular they do not exclude a Hilbert or quasilocal inverse outside the tested spaces, and do not determine the invariant projections or Abel responses of $q_1,q_2$.

## Exact check

[check_short_source_recurrence.py](check_short_source_recurrence.py) checks the two local reductions, the complete string recurrence at $n=1,2,3$, and the corresponding interior-insertion norm. All eight exact rational checks pass. [The saved output](short-source-recurrence-check.json) contains the finite primitives, their complete derivatives, norms, and the rational bounds (13). The all-$n$ identity follows from the four explicitly listed types of commutator action in (9), rather than extrapolation from the check.

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_short_source_recurrence.py --output research/ising-energy-diffusion/work/short-source-recurrence-check.json
```

No higher-weight dual, larger finite-source inverse search, or spectral numerics was run in this route.
