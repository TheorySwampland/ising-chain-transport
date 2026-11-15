# Corrector ansatz and diagonal resonance

Date: 2026-11-15. Status: exact obstruction to two simple all-support constructions, with an explicit resonant block for a more careful recursion. No obstruction to arbitrary full-Hamiltonian correctors is proved. The saved support-ten primitive in [the corrector note](local-current-corrector.md) remains a finite certificate; the present argument does not extrapolate its improvement.

## Result

Two natural ansätze cannot supply the missing convergence theorem.

* Allowing every reflection-odd two-spin primitive at every separation gives exactly the support-two optimum, $7840000/11112481$, for the normalized residual. Increasing separation does not improve it.
* Splitting off the diagonal Ising Hamiltonian and recursively inverting its commutator encounters a nonzero resonant source at the first step. For the fixed longitudinal field, no formal Taylor corrector in the transverse coupling, with finite local coefficients and no negative powers, solves the normalized-current equation. Even the inverse on the nonresonant sector produces an unbounded recursion operator at large support.

The exact resonant block below identifies what a different construction must retain. It does not show that the full fixed model has a persistent current.

## Convention

All displayed Pauli words denote their formal translation sums, represented once in the zero-momentum fluctuation Hilbert space. Distinct anchored words are orthonormal. Set

$$
j=YZ-ZY,\qquad J=gj,\qquad \|j\|^2=2,
$$

and split

$$
\delta=i[H,\cdot]=\delta_d+g\delta_X,
\qquad
\delta_d=i\left[\sum_x(Z_xZ_{x+1}+hZ_x),\cdot\right],
\quad
\delta_X=i\left[\sum_xX_x,\cdot\right].
$$

Let $P_d$ project onto $\ker\delta_d$ and $Q_d=1-P_d$. These projections concern the diagonal reference dynamics, not the invariant subspace of the full Hamiltonian.

## All-distance two-spin family

After imposing reflection oddness and even $Y$ parity, every primitive with at most two nonidentity Pauli factors is a linear combination of

$$
A_r=X_0Z_r-Z_0X_r,\qquad r\ge1.
$$

The symmetry restriction loses no useful component for the residual against $j$. A one-spin translation sum is reflection even. For two spins, reflection oddness requires an antisymmetric endpoint pair; among such pairs, even $Y$ parity leaves only $XZ-ZX$.

Define also

$$
C_r=Y_0Z_r-Z_0Y_r,\qquad
B_r=X_0Y_r-Y_0X_r.
$$

For $r\ge2$, direct Pauli algebra gives

$$
\begin{aligned}
\delta A_r={}&-2hC_r+2gB_r\\
&+2\bigl(Z_0Z_{r-1}Y_r+Z_0Y_rZ_{r+1}
-Z_0Y_1Z_{r+1}-Y_0Z_1Z_r\bigr).
\end{aligned}
\tag{1}
$$

At $r=1$, the interaction terms cancel after translation summation, leaving

$$
\delta A_1=-2hj+2gB_1.
\tag{2}
$$

The two-spin field outputs and the three-spin interaction outputs are orthogonal. For distinct $r$, all commutator images are mutually orthogonal: their nonidentity letters and the relative position of their unique $Y$ identify the source separation. The four three-spin strings in (1) are distinct for every $r\ge2$. Consequently

$$
\langle\delta A_r,\delta A_s\rangle=0\quad(r\ne s),
\qquad
\|\delta A_r\|^2=
\begin{cases}
8(g^2+h^2),&r=1,\\
8(g^2+h^2)+16,&r\ge2,
\end{cases}
\tag{3}
$$

and $\langle j,\delta A_r\rangle=-4h\delta_{r1}$.

Put $\Omega^2=g^2+h^2$. For any square-summable coefficient sequence $a_r$, orthogonality gives the completed square

$$
\begin{aligned}
\left\|j-\delta\sum_{r\ge1}a_rA_r\right\|^2
={}&\frac{2g^2}{\Omega^2}
+8\Omega^2\left|a_1+\frac{h}{2\Omega^2}\right|^2\\
&+(8\Omega^2+16)\sum_{r\ge2}|a_r|^2.
\end{aligned}
\tag{4}
$$

The commutator is bounded on this particular coefficient space by (3), so (4) also applies to its infinite-support Hilbert completion; there is no missing convergence assumption. Its exact optimum is

$$
\boxed{
\inf_a\frac12\|j-\delta a\|^2
=\frac{g^2}{g^2+h^2}
=\frac{7840000}{11112481},
}
\tag{5}
$$

where the infimum is restricted to the entire two-spin family. Thus a long-separation bilinear tail cannot reproduce the improvement of the full local-corrector calculation.

## First resonant block

Use the following short names:

$$
\begin{aligned}
A&=XZ-ZX,\qquad C=XY-YX,\\
R&=XXZ+YYZ-ZXX-ZYY,\\
W&=ZXYZ-ZYXZ,\\
T&=XXY-YXX-YZZ+ZZY.
\end{aligned}
$$

Their relevant exact commutators are

$$
\delta_dA=-2hj,\qquad \delta_XA=2C,
\tag{6}
$$

$$
\boxed{
\delta_dC=2R,\qquad
\delta_dR=4(W-C),\qquad
\delta_dW=-2R,
}
\tag{7}
$$

and $\delta_XR=2T$. In (7), the longitudinal-field contribution vanishes separately for $C,R,W$.

The diagonal commutator therefore has a closed three-dimensional cyclic block. With $U=C+W$ and $V=C-W$,

$$
\delta_dU=0,\qquad \delta_dV=4R,\qquad \delta_dR=-4V.
$$

The vectors $U,V,R$ are mutually orthogonal and each has squared norm four. Hence

$$
e^{t\delta_d}C
=\frac U2+\frac{\cos4t}{2}V+\frac{\sin4t}{2}R,
\qquad
\boxed{P_dC=\frac{C+W}{2}.}
\tag{8}
$$

The reference primitive $a_*=-A/(2h)$ solves $\delta_da_*=j$ exactly, but under the full dynamics

$$
j-\delta a_* = \frac ghC.
\tag{9}
$$

Its residual has a nonzero diagonal-invariant component $g(C+W)/(2h)$. In particular, for every further primitive $b$ in the domain of $\delta_d$,

$$
\boxed{
\left\|\frac ghC-\delta_db\right\|^2
\ge\frac{g^2}{h^2}.
}
\tag{10}
$$

This lower bound has no support cutoff. One cannot remove this residual by repeated inversion of $\delta_d$ alone.

The first pseudoinverse correction is explicit: $\delta_d(-R/8)=Q_dC$. Adding $-gR/(8h)$ to $a_*$ gives the full residual

$$
j-\delta\left(-\frac{A}{2h}-\frac{gR}{8h}\right)
=\frac{g}{2h}(C+W)+\frac{g^2}{4h}T.
\tag{11}
$$

Its squared norm is $g^2/h^2+g^4/(4h^2)$. This unoptimized expression is recorded to expose the channels, not to improve the numerical certificate. Although $W$ has larger support than $C$, (7) shows that it returns to the same short resonant block. Replacing $C$ by $W$ is not an escape of residual norm to infinity.

The resonance is not conserved by the full Hamiltonian. If

$$
U_4=YXYZ-ZYXY+ZXYY-YYXZ+ZZXZ-ZXZZ,
$$

then

$$
\delta(C+W)=2g(U_4-A)\ne0.
\tag{12}
$$

A successful recursion must therefore resolve coupled resonant and nonresonant channels, rather than treat $C+W$ as a new invariant of the target model.

## No regular transverse-coupling series

There is a stronger solvability obstruction for the particular diagonal split. A single spin flip in a classical Ising configuration changes its diagonal energy, up to sign, by one of

$$
2(h-2),\qquad2h,\qquad2(h+2).
$$

For the target field these are $-2191/1000$, $1809/1000$, and $5809/1000$, all nonzero. In the $Z$-basis matrix-unit representation, $P_d$ retains transitions between equal-energy configurations. Commutation with $\sum X_x$ flips one spin on either side of such a transition, so none of its outputs remains at zero diagonal frequency. Therefore

$$
\boxed{P_d\delta_XP_d=0}
\tag{13}
$$

on local operators and local translated charges. This statement holds whenever $h\notin\{0,\pm2\}$. It can first be checked on any sufficiently large periodic ring and then applied to the local commutator equations. The large degeneracy of the diagonal Hamiltonian does not change the single-flip argument.

Suppose a formal series with local coefficients and no negative powers,

$$
a(g)=a_0+ga_1+g^2a_2+\cdots,
$$

satisfied $(\delta_d+g\delta_X)a(g)=j$ order by order. At order zero, $a_0=a_*+b_0$ with $P_db_0=b_0$. The order-one equation would require

$$
0=P_d\delta_Xa_0
=P_d\delta_Xa_*
=-\frac{C+W}{2h},
$$

where (13) removes the arbitrary invariant addition $b_0$. This is impossible. Thus no regular local Taylor corrector for the normalized target $j$ exists around $g=0$.

This is not a no-go theorem for a corrector at the fixed value $g=7/5$. Singular dependence on $g$, a degenerate-channel resummation, or a construction unrelated to this split is outside the argument. It also does not rule out approximate correctors whose residuals vanish without an exact order-by-order identity.

## Local inverse and growing multiplicity

For the specified rational $h$, the diagonal dynamics is periodic with period $T_d=2000\pi$: the commuting bond and onsite conjugations each return to the identity. Thus its nonzero frequencies lie in $(1/1000)\mathbb Z$. The pseudoinverse $G_d=(\delta_d|_{Q_d})^{-1}Q_d$ is bounded, with $\|G_d\|\le1000$. An explicit local representation is

$$
P_db=\frac1{T_d}\int_0^{T_d}e^{t\delta_d}b\,dt,
\qquad
G_db=\frac1{T_d}\int_0^{T_d}(t-T_d/2)e^{t\delta_d}b\,dt.
\tag{14}
$$

Integration by parts gives $\delta_dG_db=Q_db$. Since all terms in the diagonal Hamiltonian commute, evolving a local operator under this reference dynamics enlarges its support by at most one site at each end, uniformly in time. Both maps in (14) are therefore local maps with a finite increase of support.

For a diagonal operator $f$ not involving site $i$, the inverse is particularly simple:

$$
G_d(Y_if)
=-\frac12X_i[h+Z_{i-1}+Z_{i+1}]^{-1}f.
\tag{15}
$$

The neighbor inverse is the finite polynomial

$$
[h+Z_{i-1}+Z_{i+1}]^{-1}
=\alpha+\beta(Z_{i-1}+Z_{i+1})+\gamma Z_{i-1}Z_{i+1},
$$

where

$$
\alpha=\frac{h^2-2}{h(h^2-4)},\qquad
\beta=-\frac1{h^2-4},\qquad
\gamma=\frac2{h(h^2-4)}.
\tag{16}
$$

Equations (15)–(16) exhibit a concrete source of multiple separated Pauli clusters: multiplying a neighbor $Z$ into a preexisting diagonal string removes that letter and creates an identity hole. Local inversion is not restricted to connected strings.

Boundedness of $G_d$ does not make the recursion $G_dQ_d\delta_X$ bounded. For $r\ge3$, consider normalized reflection-odd diagonal words

$$
b_r=\frac1{\sqrt2}\left(Z^rIZ-ZIZ^r\right).
$$

They satisfy $P_db_r=b_r$, have even $Y$ parity, and belong to the useful primitive symmetry sector. Flipping any of their $r+1$ nonidentity $Z$ factors produces a different anchored word; the two reflected families have distinct identity positions. Hence

$$
\|\delta_Xb_r\|=2\sqrt{r+1}.
$$

Every resulting matrix element is a single spin flip. Its diagonal frequency is nonzero and has magnitude at most $2(|h|+2)$. The spectral theorem therefore gives

$$
\boxed{
\|G_dQ_d\delta_Xb_r\|
\ge\frac{\sqrt{r+1}}{|h|+2}\longrightarrow\infty.
}
\tag{17}
$$

Thus a uniform bounded-operator Neumann contraction based on $gG_dQ_d\delta_X$ is impossible for every nonzero $g$, even after removing resonances and keeping the correct reflection and reality symmetries. This statement does not exclude a different norm, a target-specific recursion, or a cancellation proved for a particular constructed sequence.

## Resonant equation to retain

A singular ansatz makes the missing equation explicit. Suppose formally

$$
a(g)=g^{-1}b+a_0+ga_1+\cdots,
\qquad P_db=b.
$$

The order-zero equation can be solved as

$$
a_0=G_d(j-\delta_Xb)+b_0,
\qquad P_db_0=b_0.
$$

Applying $P_d$ to the next order yields the necessary resonant equation

$$
\boxed{
P_d\delta_XG_d\delta_XP_db
=P_d\delta_XG_dj
=-\frac{C+W}{2h}.
}
\tag{18}
$$

The maps in (18) act locally on each local input, so this is a manageable second-order resonant operator rather than an unspecified inverse of the full dynamics. The subsequent [effective-model calculation](resonant-effective.md) derives its constrained exchange Hamiltonian and proves that (18) has no finite-local exact solution. It further excludes every finite-pole Laurent corrector with finite-local coefficients. Approximation in the susceptibility Hilbert norm remains unresolved, and no small-$g$ argument has been extended to $g=7/5$.

The useful outcome is therefore a precise replacement for the naive recursion: retain the resonant source (8), account for the branching in (16), and confront the multiplicity growth (17). Merely moving to larger support or observing a decreasing finite residual does not resolve any of these requirements.

## Exact check

[check_corrector_recurrence.py](check_corrector_recurrence.py) reuses the exact translation-quotient Pauli routine from the obstruction calculation. It checks the displayed short commutators, resonant residual, neighbor inverse, and the two-spin and diagonal-word norm identities at representative separations. Its [retained output](corrector-recurrence-check.json) reports every check as true. The all-support assertions are the orthogonality, spectral, and solvability arguments above; they do not extrapolate from the finite check.

Run from the repository root:

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_corrector_recurrence.py --output research/ising-energy-diffusion/work/corrector-recurrence-check.json
```
