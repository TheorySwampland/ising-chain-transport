# The two remaining short-source coefficients

Date: 2026-11-15. Status: exact finite-local derivative classification and selected-corrector coefficient identities. The two remaining coefficients are not bounded here. No spectral regularity is inferred from absence of a finite primitive.

## Result

Let

\[
q_1=XIY+YIX,\qquad q_2=XZY+YZX,
\]

\[
p_1=XIZ-ZIX,\qquad p_2=XZZ-ZZX.
\]

For the balanced vertex, \(Cq_i=gp_i\). A finite primitive for \(p_i\) would therefore bound the corresponding coefficient in \(Ca_\eta\) directly from the first-corrector equation. This mechanism does not apply to either source or to any nonzero combination:

\[
\boxed{
\operatorname{span}\{p_1,p_2\}\cap
\delta(\text{finite local vectors})=\{0\}.}
\tag{1}
\]

The stronger classification is explicit. The even-\(Y\), reflection-odd source space through span three has the six orthogonal raw basis vectors

\[
f=XZ-ZX,\quad k_X=XXZ-ZXX,\quad k_Y=YYZ-ZYY,
\quad \ell=XYY-YYX,\quad p_1,\quad p_2.
\]

Its exact finite-local derivative range is

\[
\boxed{
\mathcal F_{\rm adj}
=\operatorname{span}\{f,k_X,k_Y,\ell-p_2\}.}
\tag{2}
\]

The finite-local quotient therefore has two coordinates, represented by \(p_1\) and \(\ell+p_2\). This is a quotient by exact finite-local derivatives, not by the closure of the generator range in the Hilbert space.

For every symmetry-projected physical-current corrector,

\[
r=j-\delta a,\qquad j=g(YZ-ZY),
\]

the entire span-at-most-three primitive component has the form

\[
\boxed{
P^{\rm span}_{\le3}a
=a_*+\alpha p_1+\beta(\ell+p_2)+e,
\qquad \|e\|\le\kappa_{\rm adj}\|r\|,}
\tag{3}
\]

where

\[
a_*=-\frac g{2h}f-\frac{g^2}{4h}(k_X+k_Y),
\quad
\alpha=\frac{\langle p_1,a\rangle}{2},
\quad
\beta=\frac{\langle\ell+p_2,a\rangle}{4},
\]

\[
\boxed{\kappa_{\rm adj}^2
=\frac18+\frac{g^2+3}{8h^2}+\frac1{4g^2}.}
\tag{4}
\]

Thus four local coefficient combinations are fixed up to the first residual; exactly two remain outside this finite-adjoint argument.

## Primitive support reduction

Suppose \(\delta b=z\), where \(z\) has span at most three, even \(Y\) parity, and odd reflection. Projecting \(b\) onto odd \(Y\) parity and odd reflection preserves the equation and does not increase support.

If the resulting primitive has maximal span \(L\ge4\), all its output rows of spans \(L,L+1\) vanish. The row-local proof of the [reflection-odd top-shell lemma](quasilocal-charge-tail.md) uses only these two output spans to eliminate its top shell. It first eliminates the neither-\(Z\) endpoint classes, rotates the one-\(Z\) classes to their boundary, and telescopes the exceptional \(ZX^{L-2}Y\) pair. Lower-shell input coefficients are retained until they cancel in paired span-\(L\) rows. The remaining \(Z\cdots Z\) rotation ends either at an eliminated boundary or at the palindrome \(ZX^{L-2}Z\), whose coefficient is zero by reflection oddness.

No selected output row can see the source when \(L\ge4\). The proof therefore eliminates the complete top shell and contradicts maximality. This applies the row mechanism, not the lemma's global residual bound: the actual low-span source is nonzero and must not be replaced by a zero residual norm. The inhomogeneous conclusion is

\[
\boxed{\delta b=z\text{ with finite }b
\quad\Longrightarrow\quad
\text{a symmetry-projected primitive of span at most three}.}
\tag{5}
\]

Unlike the even-reflection source classification, this argument needs no output row of span \(L-1\), so its primitive cap is three rather than four.

## Nine primitive coordinates

The odd-\(Y\), reflection-odd primitive sector through span three has nine dimensions. Put

\[
A=YZ-ZY,\quad B=XY-YX,
\quad v=XYZ-ZYX,\quad w=YXZ-ZXY.
\]

The other five span-three coordinates are

\[
XIY-YIX,\quad XXY-YXX,\quad XZY-YZX,
\quad YIZ-ZIY,\quad YZZ-ZZY.
\]

Their coefficients are forced to zero by the respective exterior rows

\[
ZYIY,\quad ZYXY,\quad ZYZY,\quad ZXIZ,\quad ZXZZ.
\]

Each listed row has only its stated preimage in this primitive sector. For the first three, a right extension cannot produce the non-\(Z\) right endpoint. For the last two, the candidate opposite extension would require an identity or a \(Z\) at the site that an exterior Ising term must turn into \(X/Y\). No lower-span input reaches these span-four rows.

The exterior extensions of \(v,w\) cancel after translation and reflection; \(A,B\) have span two and produce no span-four output. Thus the exterior kernel is exactly \(\operatorname{span}\{A,B,v,w\}\). Its complete derivatives, including the exterior cancellation, are

\[
\boxed{
\begin{aligned}
\delta A&=2hf,\\
\delta B&=-2gf+2(k_X+k_Y),\\
\delta w&=2h(k_X-k_Y),\\
\delta v&=2h(k_X-k_Y)+2g(\ell-p_2).
\end{aligned}}
\tag{6}
\]

These four outputs are independent for \(g,h\ne0\). Equations (5)–(6) prove (1)–(2) for all finite supports. In particular \(p_1\) is absent, while every \(p_2\) coefficient is tied to the opposite \(\ell\) coefficient.

The following finite primitives fix the normalization used below:

\[
b_f=\frac A{2h},
\qquad
b_X=\frac14\left(B+\frac ghA+\frac1h w\right),
\qquad
b_Y=\frac14\left(B+\frac ghA-\frac1h w\right),
\]

\[
b_d=\frac{v-w}{2g},
\qquad
\delta b_f=f,\quad\delta b_X=k_X,\quad
\delta b_Y=k_Y,\quad\delta b_d=\ell-p_2.
\tag{7}
\]

## First-equation coefficient control

For any of the four pairs in (7), skew-adjointness gives

\[
\langle\delta b,a\rangle=-\langle b,j\rangle+\langle b,r\rangle.
\]

The fixed overlaps are

\[
\langle b_f,j\rangle=\frac gh,
\qquad
\langle b_X,j\rangle=\langle b_Y,j\rangle=\frac{g^2}{2h},
\qquad \langle b_d,j\rangle=0.
\tag{8}
\]

Each of \(f,k_X,k_Y,p_1\) has squared norm two, while \(\ell-p_2\) and \(\ell+p_2\) have squared norm four. They are mutually orthogonal in the displayed grouping. Their primitive norms are

\[
\|b_f\|^2=\frac1{2h^2},
\qquad
\|b_X\|^2=\|b_Y\|^2
=\frac18\left(1+\frac{g^2+1}{h^2}\right),
\qquad \|b_d\|^2=\frac1{g^2}.
\]

The finite-rank Hilbert–Schmidt estimate for the four residual coefficients proves (3)–(4). In particular these bounds do not depend on the support or norm of the original corrector.

One especially simple consequence is

\[
\boxed{
\langle p_2,a\rangle
=\langle\ell,a\rangle-rac{\langle v-w,r\rangle}{2g},
\qquad
\left|\langle p_2-\ell,a\rangle\right|\le\frac{\|r\|}{g}.}
\tag{9}
\]

This transfers the coefficient to another local direction; it does not bound the common coefficient.

## Descendant interpretation

The already controlled local images are

\[
Cf=g(XY+YX),\qquad
Ck_X=g(XXY+YXX),
\qquad Ck_Y=2g(YYY-ZYZ),
\]

\[
C\ell=g(XYZ+ZYX),\qquad Cp_1=gq_1,
\qquad Cp_2=gq_2.
\tag{10}
\]

Since \(C\) preserves span, (3) implies

\[
\boxed{
P^{\rm span}_{\le3}Ca
=Ca_*+g\alpha q_1
+g\beta\bigl(q_2+XYZ+ZYX\bigr)+Ce,
\qquad \|Ce\|\le2g\kappa_{\rm adj}\|r\|.}
\tag{11}
\]

All fixed terms in \(Ca_*\), and \(XYZ+ZYX\), belong to the attained local block in [local-source-range.md](local-source-range.md). After removing that block by its finite right inverse, the short descendant is governed by the two coefficients \(\alpha,\beta\), up to a residual-controlled error.

If these coefficients were bounded, the elementary bound \(m_z(\rho)\le\|z\|^2/\rho\) would make their weighted local contribution vanish as \(O(\eta/\rho)\), without any Abel regularity assumption for \(q_1,q_2\). The first critical norm alone gives only

\[
2|\alpha|^2+4|\beta|^2\le\|a\|^2=O(\eta^{-1}).
\]

The finite derivative classification supplies no improvement of those two rates. It also does not prove that either coefficient actually diverges. A finite-norm or suitably controlled approximate adjoint inverse could still yield additional bounds; such inverses are not excluded by (1).

## Next explicit relation

The next separated coefficient appears immediately if the span-three primitive \(t=YIZ-ZIY\) is allowed to leave its exterior term. Let \(u_4=ZXIZ-ZIXZ\). Full local algebra gives

\[
\boxed{\delta t=2hp_1+2p_2+2u_4.}
\tag{12}
\]

Since \(t\perp j\), the first equation yields

\[
\boxed{
h\langle p_1,a\rangle+\langle p_2,a\rangle
+\langle u_4,a\rangle
=\tfrac12\langle t,r\rangle.}
\tag{13}
\]

The exterior term is essential. Dropping it would incorrectly claim a finite primitive for a combination excluded by (1). Equations (9) and (13) identify the precise next coefficient relations, but leave a local quotient direction and a span-four separated coefficient to be controlled dynamically or by an infinite-support adjoint argument.

## Exact finite certificate

[opposite_source_range.py](opposite_source_range.py) constructs one rational block at the specified fields, with all exterior outputs retained. Its dimensions are nine primitive columns, 37 output rows through span four, and six short source coordinates. The exterior kernel and attained source image both have dimension four, and the intersection with \(\operatorname{span}\{p_1,p_2\}\) has dimension zero.

[opposite-source-range.json](opposite-source-range.json) retains four explicit image columns, two local cokernel witnesses, and the action of \(C\) on the six short primitive coordinates modulo the attained descendant block. All saved columns and witnesses passed exact readback. This verifies the finite calculation; the separate row-local argument above supplies the all-finite-support conclusion. No primitive-span sweep is used.

Reproduce from the repository root:

```sh
uv run research/ising-energy-diffusion/work/opposite_source_range.py
uv run research/ising-energy-diffusion/work/opposite_source_range.py --verify research/ising-energy-diffusion/work/opposite-source-range.json
```

## Scope

The proposed finite-adjoint route for bounding the two excluded local descendant coefficients is closed: neither a single coefficient nor a nonzero combination can be handled by an exact finite local primitive. The positive information is the complete four-dimensional attained range and the universal bounded part (3) of every selected short corrector.

This conclusion concerns exact finite-local derivatives. It is not an invariant-vector statement, a residual floor for unrestricted primitives, a proof of coefficient growth, or a failure of the weighted descendant estimate. The remaining selected-source question is now precisely the behavior of \(\alpha_\eta,\beta_\eta\), or equivalent infinite-support adjoint control.
