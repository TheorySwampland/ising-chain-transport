# Finite-degree energy-product obstruction

Date: 2026-11-15. The first higher-degree energy-product route escapes the earlier triple and Pauli-weight witnesses, but is still insufficient: a new twelve-term dual gives an all-separation residual floor for the entire oriented energy-degree-at-most-four ansatz. A general contact-reduction lemma makes this a finite exact calculation, rather than a finite-separation extrapolation.

## Result

Let $\mathcal E_{-,\le4}$ be the Hilbert closure of the reflection-odd parts of all fully symmetrized products of at most four symmetric energy densities $e_x$, allowing repeated sites and arbitrary separations. At zero momentum, put

$$
j_0=YZ-ZY,\qquad J=gj_0,\qquad \delta=i[H,\cdot].
$$

For every $a\in\mathcal E_{-,\le4}\cap D(\delta)$,

$$
\boxed{
\frac{\|j_0-\delta a\|^2}{2}
\geq
\frac{g^4}{g^4+8g^2h^4+g^2h^2+4h^6+8h^4+h^2}.}
\tag{1}
$$

At the target parameters this is

$$
\boxed{
\frac{\|j_0-\delta a\|^2}{2}
\geq\frac{61465600000000000000}{388849448976211340641}
\simeq0.15807043101599016.}
\tag{2}
$$

The same normalized bound applies to physical-current primitives after multiplication by $g$. No sharpness is claimed. This is a restriction on the energy-product ansatz, not a Drude-weight lower bound and not a counterexample to diffusion.

## Why degree four was a genuine candidate

For a Hermitian tuple, let $\operatorname{Sym}$ average all orderings with equal weight. Define

$$
P^{(4)}_{r,s,t}=
\operatorname{Sym}(e_0,e_r,e_{r+s},e_{r+s+t})
-\operatorname{Sym}(e_0,e_t,e_{t+s},e_{r+s+t}).
$$

The smallest asymmetric quartic corner is exactly

$$
\boxed{
P^{(4)}_{0,0,1}
=\frac{g^3}{4}(XYY-YYX)
-\frac{g^2h}{4}(YYZ-ZYY).}
\tag{3}
$$

For the earlier triple-energy witness $w_3=j_0+(h/g)(XY-YX)$,

$$
\langle w_3,\delta P^{(4)}_{0,0,1}\rangle=gh^2.
$$

Thus the triple obstruction does not apply to degree four. The first corner still has Pauli weight three, but larger quartic contacts also escape the separate weight-four restriction. For the actual rational witness $w_{\rm wt4}$ in [weight-four-current-obstruction.md](weight-four-current-obstruction.md),

$$
\left\langle\delta w_{\rm wt4},P^{(4)}_{0,1,2}\right\rangle
=-\frac{10829593168267111}{31925637598341000}\ne0.
\tag{4}
$$

The new ansatz therefore reaches part of the explicitly forced high-weight source. The obstruction below is a new cancellation, not a reapplication of either old witness.

## Twelve-term dual

For real $g\ne0$ and real $h$, define

$$
\begin{aligned}
w={}&j_0+\frac hg(XY-YX)
\\
&+\frac{h(1+2h^2)}{g^2}(XXY-YXX)\\
&+\frac{2h^2}{g}(XYZ-ZYX-XZY+YZX)\\
&+\frac{2h^2}{g^2}(ZXYX-XYXZ).
\end{aligned}
\tag{5}
$$

The vector is Hermitian, reflection odd, and odd in $Y$ parity. It has span four and twelve nonzero Pauli coefficients. Its current overlap and norm are

$$
\langle w,j_0\rangle=2,
$$

$$
\boxed{
\|w\|^2=
\frac{2\left(g^4+8g^2h^4+g^2h^2+4h^6+8h^4+h^2\right)}{g^4}.}
\tag{6}
$$

Its full force $F=\delta w$ has eighteen terms and span five. If $\mathscr R$ reverses an anchored word, it can be written compactly as

$$
\begin{aligned}
F=(1-\mathscr R)\bigg[&
-\frac{2h^2(2h^2-1)}{g^2}XYY
-\frac{2h(2h^2-1)}gYYZ
+\frac{2h}{g^2}XXXZ\\
&-\frac{4h^2}gXYXY
+\frac{4h^3}{g^2}XYYZ
+\frac{2h(2h^2+1)}{g^2}YXYZ\\
&+\frac{4h^3}{g^2}YYXZ
-\frac{4h^2}gYZYZ
-\frac{4h^2}{g^2}ZXYYZ\bigg].
\end{aligned}
\tag{7}
$$

The exact property needed is

$$
\langle F,P^{(3)}_{r,s}\rangle=0,
\qquad
\langle F,P^{(4)}_{r,s,t}\rangle=0
\quad\text{at every nonnegative gap tuple}.
\tag{8}
$$

Here $P^{(3)}$ is the fully symmetrized oriented triple used in [the preceding obstruction](three-energy-current-obstruction.md). Degrees one and two have zero reflection-odd part in the translation quotient.

## Finite-contact reduction

The following observation explains why (8) can be proved with finitely many exact contacts.

Let $F$ be any reflection-odd local vector of span at most $L$. Assume it is orthogonal to every fully symmetrized energy product of degree at most $d-2$. Then orthogonality to degree-$d$ products at all separations follows from checking the oriented contacts with total gap

$$
\boxed{R\leq L+d-2.}
\tag{9}
$$

To prove this, partition the ordered energy factors into overlap-connected clusters: consecutive centers belong to one cluster when their gap is at most one. Distinct clusters have disjoint supports and commute, so full symmetrization factorizes across them. Split each cluster product into its scalar trace and its centered part.

Any nonzero scalar contraction removes at least two energy factors, since $\tau(e_x)=0$. The surviving product has degree at most $d-2$ and contributes zero to its pairing with $F$ by hypothesis. The products of centered clusters retain nonempty outer clusters. If these contain $k_L$ and $k_R$ energy factors, their occupied endpoints give minimum Pauli span at least

$$
R-(k_L+k_R)+2\geq R-d+2.
$$

For $R>L+d-2$, this exceeds the span of $F$. If every factor lies in one connected cluster, then already $R\leq d-1\leq L+d-2$, so it belongs to the finite contact set. This proves (9).

For degree four there is an even stronger direct statement: every scalar contraction leaves at most two energy factors, whose translation-quotient vector is reflection even. Hence these terms cancel from the oriented primitive itself, giving the unconditional bound

$$
\text{minimum span of }P^{(4)}_{r,s,t}\geq r+s+t-2.
$$

For the force (7), $L=5$. The cubic contact cutoff is therefore $R\leq6$, and the quartic cutoff is $R\leq7$. Reflection antisymmetry leaves twelve cubic and fifty quartic contacts. Exact symbolic evaluation of all 62 gives (8), with every remaining coefficient of the force retained. The full force and every contact pairing are recorded in [the archive](four-energy-obstruction-check.json).

## Residual consequence

Since $F$ is a fixed local vector, (8) extends by Hilbert-space continuity to all of $\mathcal E_{-,\le4}$. For $a$ also in $D(\delta)$,

$$
\langle w,\delta a\rangle=-\langle F,a\rangle=0.
$$

Cauchy–Schwarz now gives

$$
\|j_0-\delta a\|^2\geq
\frac{|\langle w,j_0-\delta a\rangle|^2}{\|w\|^2}
=\frac4{\|w\|^2},
$$

which is precisely (1). This argument allows arbitrary primitive norms, arbitrary separations, complex coefficients, and infinite Hilbert-space combinations in the generator domain. No graph-density assumption for the energy-product ansatz is needed.

In particular, a three-dimensional relative-coordinate averaging scheme based only on quartic energies cannot make the current residual vanish. Any proposed current-isolating boundary formula $\delta a=j_0+B$ must retain $\langle w,B\rangle=-2$, so its boundary remainder cannot tend to zero in norm. Static Green-function or coefficient-norm estimates cannot remove this exact contact constraint.

The corresponding restricted regularized primal cost obeys

$$
\eta\|a\|^2+\eta^{-1}\|j_0-\delta a\|^2
\geq\frac4{\eta\|w\|^2}.
$$

Again, the restriction to this trial class is essential. This inequality must not be applied to the unrestricted current response. At $h=0$, (5) reduces to the conserved current $j_0$ and (1) becomes the normalized floor one, so the transverse-field obstruction is respected.

## Source-pencil test and next degree

The finite-contact problem has a compact generating form. For a finite real profile $\beta$, put

$$
B_\beta=\sum_x\beta_xe_x.
$$

The coefficients of the homogeneous polynomial $\langle F,B_\beta^d\rangle$ are exactly the fully symmetrized degree-$d$ contact pairings. Polarization makes this formulation equivalent to the individual monomial test. The contact cutoff (9) therefore gives a finite linear construction problem for a proposed local dual at any fixed degree, provided the required lower-degree cancellations hold. It does not assert that a dual exists at every degree.

The present witness already fails at degree five. At the target couplings, take

$$
B=e_0+2e_1+4e_2+7e_3.
$$

The exact local-power calculation gives

$$
\boxed{
\langle F,B^5-\mathscr R B^5\rangle
=\frac{1122521798142225243}{5000000000000}\ne0.}
\tag{10}
$$

Thus degree five is a concrete escape from this witness. It is not yet a current corrector or a propagation mechanism. A next construction must either control this new contact channel with its full boundary complex, or establish a different dual obstruction; increasing the span within degree at most four is now excluded.

Fully symmetrized monomials of the original energies should not automatically be identified with the Jordan algebra generated by them. Iterated Jordan products can introduce nested-commutator contributions absent from a fixed symmetrized-degree class. No claim of completeness of the union over energy degrees is used here.

## Exact check

[check_four_energy_obstruction.py](check_four_energy_obstruction.py) computes the force for symbolic real $g\ne0,h$, verifies all 62 required contacts, checks the quartic escapes from the two old witnesses, and verifies (10) at the specified rational parameters. All 69 checks pass. The [data archive](four-energy-obstruction-check.json) retains the witness, its complete force, exact norm and residual floor, all contact pairings, and the escape calculations.

Reproduce with:

```sh
uv run --no-project research/ising-energy-diffusion/work/check_four_energy_obstruction.py
```

This result closes the entire cubic-plus-quartic energy-product ansatz while providing an exact finite-contact procedure for a changed source family. It leaves the unrestricted first-current criticality and the joint diffusion limit unresolved.
