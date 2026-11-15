# Exact local inverse of the three-Y source

Date: 2026-11-15. Status: a symbolic span-four primitive for $YYY$, a proof that smaller span is impossible, and an unconditional source-specific spectral bound. No transport or finite-ring spectral assumption is used.

## Result

In the zero-momentum anchored Pauli-word space, let $\delta=i[H,\cdot]$, with Ising bond coefficient one. For every $g,h\ne0$ there is an explicit reflection-even, even-$Y$ vector $a_{YYY}$ of span four such that

$$
\boxed{\delta a_{YYY}=YYY.}
\tag{1}
$$

Let $a_v,a_z$ be the previously established primitives of $v=XY+YX$ and $z=ZYZ$ in [the local source note](local-source-inverse.md). Define

$$
c=g^2+h^2-1,\qquad d=g^2+2h^2-2,
$$

$$
A=ZXXZ-gYXY+h(XXZ+ZXX)+2h(YYZ+ZYY)+2hZZZ.
$$

One compact formula is

$$
\boxed{
a_{YYY}=
\frac{A-c(YY+ZZ)+h^2XX+4gh\,a_z+2hd\,a_v}{10gh}.}
\tag{2}
$$

At the specified parameters $g=7/5$, $h=1809/2000$, its squared fluctuation norm is

$$
\boxed{
N_{YYY}:=\|a_{YYY}\|^2
=\frac{4965942536542745337375133369}
{39424421598105600000000000000}
\simeq0.125961075274.}
\tag{3}
$$

The support qualification is sharp: no primitive of span at most three has source $YYY$. This is a source-specific statement; it does not assert invertibility of arbitrary finite local words.

## Symbolic cancellation

The proof uses a short set of local identities. Introduce

$$
p=XXY+YXX,\quad t_1=XYZ+ZYX,\quad t_2=ZXY+YXZ,
$$

$$
\ell=YXXZ+ZXXY,\quad n=ZYXZ+ZXYZ,\quad u=YZZ+ZZY.
$$

Direct Pauli commutation gives, with every exterior bond retained,

$$
\begin{aligned}
\delta ZXXZ&=2g\ell-2hn-2t_2,\\
\delta YXY&=2\ell+2h(p-YYY)-2gt_2,\\
\delta(XXZ+ZXX)&=-2n-2h(t_1+t_2)+2gp-2v,\\
\delta(YYZ+ZYY)&=2n+2h(t_1+t_2)+4gYYY-4gz-2gu+2v,\\
\delta ZZZ&=2g(u+z).
\end{aligned}
\tag{4}
$$

In the combination defining $A$, all terms in $\ell,n,p,u$ cancel. The remainder is

$$
\delta A=10ghYYY-4ghz+2ct_2+2h^2t_1+2hv.
$$

The two elementary identities

$$
\delta(YY+ZZ)=2hv+2t_2,
\qquad \delta XX=-2hv-2t_1
$$

therefore give

$$
\boxed{
\delta A=10ghYYY-4ghz
+c\delta(YY+ZZ)-h^2\delta XX-2hdv.}
\tag{5}
$$

Substituting $\delta a_z=z$ and $\delta a_v=v$ proves (1)–(2). The factor $10gh$ and all lower-source subtractions are retained exactly.

## Expanded reusable vector

The primitive has fourteen nonzero anchored coefficients. To make its parameter dependence explicit, put $r=2h^2-g^2-2$. A coefficient in a row containing a sum applies separately to every word in that sum.

| Pauli word or symmetric pair | Coefficient in $a_{YYY}$ |
| --- | --- |
| $ZXXZ$ | $1/(10gh)$ |
| $YXY$ | $-1/(10h)$ |
| $XXZ+ZXX$ | $1/(10g)$ |
| $YYZ+ZYY$ | $1/(5g)$ |
| $ZZZ$ | $1/(5g)$ |
| $XX$ | $h/(10g)$ |
| $YY$ | $c/(30gh)$ |
| $ZXZ$ | $-2c/(15g^2h)$ |
| $XZ+ZX$ | $r/(30g^2)$ |
| $Z$ | $r/(15g^3)$ |
| $ZZ$ | $(g^4-5g^2+2h^4-6h^2+4)/(30g^3h)$ |

Squaring these coefficients and counting both members of each symmetric pair gives (3). The primitive has no $X$ coefficient; no minimum-norm claim is attached to this choice. Its complete rational vector at the actual parameters is saved in [yyy-inverse-check.json](yyy-inverse-check.json).

## Minimal span

Suppose a primitive of span at most three existed. Projection onto even linear $Y$ parity and even reflection preserves the source equation and cannot enlarge span, so it suffices to consider that sector.

The source has no span-four output. A top-span word whose two endpoints are both different from $Z$ has a unique left-exterior output: its new first endpoint is $Z$ and its last endpoint is not. No right-exterior output can coincide with it, because a right extension ends in $Z$. Such coefficients must vanish. In the even-$Y$, even-reflection sector this removes

$$
XIX,\ XXX,\ XZX,\ XYY+YYX,\ YIY,\ YXY,\ YZY.
$$

Among the one-$Z$ endpoint types, the exterior rows also eliminate $XIZ+ZIX$ and $XZZ+ZZX$. For example, the left extension of $XIZ$ gives $ZYIZ$, whose last two letters $IZ$ cannot arise from a right extension; the analogous output of $XZZ$ is $ZYZZ$. The remaining span-four rows give

$$
\delta(XXZ+ZXX)|_{\mathrm{span},4}=-2(ZYXZ+ZXYZ),
$$

$$
\delta(YYZ+ZYY)|_{\mathrm{span},4}=2(ZYXZ+ZXYZ).
$$

Their coefficients must agree. Therefore the possible top shell is contained in the span of

$$
ZIZ,\quad ZXZ,\quad ZZZ,\quad
S=XXZ+ZXX+YYZ+ZYY.
\tag{6}
$$

The first three words, and every even-$Y$, even-reflection word of span at most two, produce neither $YYY$ nor $XXY+YXX$. In contrast, (4) implies

$$
\boxed{
\delta S=2g\big[(XXY+YXX)+2YYY-2ZYZ-(YZZ+ZZY)\big].}
\tag{7}
$$

Thus the zero $XXY+YXX$ source coefficient forces the coefficient of $S$ to vanish, since $g\ne0$. It follows that the $YYY$ coefficient also vanishes, a contradiction. This proves the minimal support statement without assuming a theorem about inhomogeneous charge elimination.

## Spectral and vertex consequence

Since (1) is an exact local derivative, the same functional-calculus estimate used for the earlier local block gives

$$
\boxed{
m_{YYY}(\rho)\le\rho N_{YYY},
\qquad
\|\mathbf1_{[-\epsilon,\epsilon]}(L_0)YYY\|^2
\le\epsilon^2N_{YYY},
\qquad P_0^{\rm inv}YYY=0.}
\tag{8}
$$

Also

$$
\left\|\int_0^T e^{t\delta}YYY\,dt\right\|
\le2\sqrt{N_{YYY}},
\qquad
\sup_{\rho>0}m_{YYY}(\rho)\le\frac12\sqrt{N_{YYY}}.
\tag{9}
$$

The actual balanced vertex obeys

$$
C(YYZ-ZYY)=2g(YYY-ZYZ)
=\delta\big[2g(a_{YYY}-a_z)\big].
\tag{10}
$$

This entire local vertex image is therefore a finite coboundary. Its primitive and exact squared norm are included in the same archive.

The controlled local source block can be enlarged from

$$
\mathcal F=\operatorname{span}\{Y,(YZ+ZY)/\sqrt2,v/\sqrt2,ZYZ\}
$$

to the orthogonal direct sum $\mathcal F_5=\mathcal F\oplus\operatorname{span}\{YYY\}$. Extend the earlier right inverse $R$ by $R_5YYY=a_{YYY}$. Then

$$
\delta R_5=P_{\mathcal F_5},
\qquad
\|R_5\|^2\le\kappa_{\mathcal F}^2+N_{YYY}
=\frac{27388169726883551977375133369}
{39424421598105600000000000000}
\simeq0.694700609842.
\tag{11}
$$

The range of $R_5$ has span at most four and remains even in $Y$. For any first-corrector family with $\eta\|a_\eta\|^2\le C_1$,

$$
\boxed{
\eta m_{P_{\mathcal F_5}Ca_\eta}(\rho)
\le4g^2C_1(\kappa_{\mathcal F}^2+N_{YYY})\rho.}
\tag{12}
$$

Thus this enlarged finite block can be removed by the same bounded finite-rank coboundary mechanism as the earlier four-dimensional block. This is not a bound for the complementary descendant, nor for the infinite family of low-weight words at arbitrarily large span.

## Exact check

A focused rational ansatz at spans three and four guided the cancellation; no span-five search or parameter grid was run. The final proof is the symbolic identity (5) and the exterior-row argument (6)–(7), rather than extrapolation from that ansatz.

[check_yyy_inverse.py](check_yyy_inverse.py) retains the expanded and compact formulas, uses the existing exact Pauli commutator with all exterior rows, and checks five identities: agreement of the two formulas, the exact source $YYY$, cancellation (5), the obstruction identity (7), and the primitive for the vertex image (10). All checks pass. [The output](yyy-inverse-check.json) records both reusable vectors and their exact norms.

Reproduce from the repository root:

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_yyy_inverse.py --output research/ising-energy-diffusion/work/yyy-inverse-check.json
```

The result controls one additional actual local source and its finite block. It assumes neither the initial current-criticality estimate nor diffusion; those assumptions enter only the conditional family consequence (12).
