# Local source range through span three

Date: 2026-11-15. Status: exact finite-range certificate and a separate inhomogeneous support-reduction corollary at the specified $g=7/5$, $h=1809/2000$. This is a local inverse classification, not a statement about a current atom or diffusion.

## Result

Let $\mathcal S_3$ be the complete span-at-most-three source space with odd linear $Y$ parity and even reflection. Its dimension is thirteen. Exactly ten dimensions have a finite-local primitive under $\delta=i[H,\cdot]$; every such source already has a primitive of span at most four.

The attained space is the orthogonal direct sum

$$
\begin{aligned}
\mathcal F_{10}=\operatorname{span}\{&Y,\ XY+YX,\ YZ+ZY,\ ZYZ,\ YYY,\\
&XXY+YXX,\ XYZ+ZYX,\ YIZ+ZIY,\ YXZ+ZXY,\ YZZ+ZZY\}.
\end{aligned}
\tag{1}
$$

The three excluded source coordinates are

$$
\boxed{XIY+YIX,\qquad XYX,\qquad XZY+YZX.}
\tag{2}
$$

More precisely, a source in $\mathcal S_3$ has a finite-local primitive if and only if all three coefficients in (2) vanish. This conclusion combines two distinct ingredients: the complete cap-four matrix certificate below, and the row-local support-reduction argument that excludes a larger finite primitive. The finite matrix alone would establish only the cap-four claim.

## Complete finite certificate

Symmetry projection reduces any primitive to even $Y$ parity and even reflection without changing its source or increasing its support. Use rational reflection-pair basis vectors $w+\operatorname{rev}(w)$, and one copy of each palindrome, with no square-root normalization.

[local_source_range.py](local_source_range.py) builds one exact commutator block:

| Space | Dimension |
| --- | ---: |
| Sources in $\mathcal S_3$ | 13 |
| Primitive sector through span four | 63 |
| Full output sector through span five | 196 |
| Kernel of the exterior-output block | 11 |
| Image inside $\mathcal S_3$ | 10 |
| Source cokernel | 3 |

Every output row of span four or five is constrained to vanish; none is dropped from the generator. If $A$ is the full integer matrix for $2000\delta$, $A_{\rm ext}$ its exterior block, and $N$ a basis of $\ker A_{\rm ext}$, the calculation takes the range of $A_{\rm in}N$. Its exact cokernel consists of the three coordinate functionals in (2).

[The archive](local-source-range.json) retains ten rational right-inverse columns and three rational local witnesses. Their readback verifies

$$
\delta a_i=s_i\quad(s_i\text{ in the basis of }\mathcal F_{10}),
$$

and, for the excluded sources $t_i$, with $P^{\rm span}_{\le4}$ denoting the projection onto span at most four,

$$
P^{\rm span}_{\le4}\delta\ell_i=0,\qquad
\langle\ell_i,t_j\rangle=\delta_{ij},\qquad
\langle\ell_i,\mathcal F_{10}\rangle=0.
\tag{3}
$$

The witnesses have span five. Their full derivatives are nonzero and supported above span four, so they are **not conserved charges**. Equation (3) is the explicit local cokernel certificate: it rules out a cap-four primitive and gives $\|t_i-\delta a\|\ge1/\|\ell_i\|$ at that cap. It is not an all-support residual floor.

## Explicit enlargement of the known block

The previously proved $a_v,a_z,a_{YYY}$, satisfying $\delta a_v=XY+YX$, $\delta a_z=ZYZ$, and $\delta a_{YYY}=YYY$, are reused from [the local source note](local-source-inverse.md) and [the three-$Y$ note](yyy-source-inverse.md). Their formulas were not separately searched or rechecked here.

Write $S=XXZ+ZXX+YYZ+ZYY$. The five additional source directions have the following compact primitives:

| New source | Primitive |
| --- | --- |
| $XXY+YXX$ | $(S+ZZZ)/(2g)-2a_{YYY}+a_z$ |
| $XYZ+ZYX$ | $-XX/2-ha_v$ |
| $YIZ+ZIY$ | $ZIZ/(2g)$ |
| $YXZ+ZXY$ | $(YY+ZZ)/2-ha_v$ |
| $YZZ+ZZY$ | $ZZZ/(2g)-a_z$ |

These follow directly from the local commutator identities already displayed in the two cited notes, together with $\delta ZIZ=2g(YIZ+ZIY)$. The largest primitive span is four. Thus the earlier five sources are part of a larger exact local block, although the whole thirteen-dimensional source sector is not invertible by finite local vectors.

## Support reduction for an inhomogeneous source

Suppose $\delta a=z\in\mathcal S_3$ and $a$ is finite local. After the symmetry projection above, let its maximum span be $L\ge5$. All output coefficients of spans $L+1,L,L-1$ vanish, because these spans exceed three.

The endpoint and rotation eliminations in [the pinned Chiba proof, §IV](https://arxiv.org/html/2307.16703v3#S4) use output rows of spans $L+1,L$ to eliminate all top coefficients except

$$
c=c_{ZX^{L-2}Z}.
$$

In this primitive sector the other exceptional strings $ZX^{L-2}Y$ and $YX^{L-2}Z$ are absent by even $Y$ parity. The cancellation of non-palindromic $Z\cdots Z$ words keeps lower-shell coefficients until paired rows eliminate them. This is the same row mechanism retained explicitly in [the coefficient-tail note](quasilocal-charge-tail.md); its final reflection-odd step is replaced here by the following palindrome argument.

Set $y=c_{YX^{L-3}Y}$, a span-$L-1$ coefficient. The published equation (167), an output row of span $L$, gives

$$
gc+y=0.
\tag{4}
$$

For clarity, the lower-shell combination in equations (231)–(233), after setting the bond coupling to one, is

$$
\begin{aligned}
\mathcal S={}&-c_{X^{L-2}Z}-c_{ZX^{L-2}}\\
&+\sum_{k=0}^{L-4}\left(
c_{YX^kYX^{L-4-k}Z}+c_{ZX^kYX^{L-4-k}Y}
\right).
\end{aligned}
$$

All coefficients in this expression have span $L-1$. The telescoped span-$L$ rows yield equation (232), while the span-$L-1$ rows (222), (223), and (230) yield equation (233):

$$
\mathcal S=(L-2)hc,\qquad g\mathcal S=(L-1)hy.
\tag{5}
$$

In particular, the latter rows read $hy+g c_{X^{L-2}Z}=0$, $hy+g c_{ZX^{L-2}}=0$, and

$$
-hy+g c_{YX^kYX^{L-4-k}Z}
+g c_{ZX^kYX^{L-4-k}Y}=0.
$$

The lower-shell unknowns are retained in $\mathcal S$ and canceled by summation, rather than set to zero. Combining (4)–(5) gives the source's equation (235):

$$
\boxed{(2L-3)ghc=0.}
\tag{6}
$$

Since $g,h\ne0$, the last top coefficient vanishes, contradicting maximality. The inhomogeneous source does not alter any selected row: at the first relevant value $L=5$, the lowest used output span is four. At $L=4$ it would be three, where the source is allowed to be nonzero, so the argument correctly stops at the primitive cap four.

The finite-ring row identities may be applied in an arbitrarily large ring, for example $N>2L+2$, so no wraparound identification enters these local coefficients. The [pinned source record](source/arxiv-2307.16703v3/README.md) supplies the version and cache provenance. This is an inhomogeneous corollary of specific unchanged row identities, not an inference from absence of conserved charges. It proves that every finite primitive can be replaced by its symmetry-projected primitive of span at most four, completing the all-finite-support interpretation of (1)–(2).

## Bounded inverse on the attained block

Let $s_i$ be the ten mutually orthogonal raw source vectors in (1), with norm squared one for a palindrome and two for a pair. The archived columns are projected off the energy vector $q=ZZ+gX+hZ$. Define

$$
Rf=\sum_i\frac{\langle s_i,f\rangle}{\|s_i\|^2}a_i.
$$

Then $\delta R=P_{\mathcal F_{10}}$, and the exact Hilbert–Schmidt estimate is

$$
\boxed{
\|R\|^2\le\kappa_{10}^2
=\frac{20754877465326125020000626537184021}
{15633257728968643276800000000000000}
<1.327610522718.}
\tag{7}
$$

Consequently

$$
m_{P_{\mathcal F_{10}}f}(\rho)
\le\rho\kappa_{10}^2\|P_{\mathcal F_{10}}f\|^2.
$$

For $C=\mathsf T_-$ and a family satisfying $\eta\|a_\eta\|^2\le C_1$, this gives

$$
\eta m_{P_{\mathcal F_{10}}Ca_\eta}(\rho)
\le4g^2\kappa_{10}^2C_1\rho.
\tag{8}
$$

This is a finite-block control statement. It supplies no uniform right-inverse constant as the source span grows; [the independent span-cost bound](local-inverse-span-cost.md) rules out such a uniform inference.

## Relevance to the first corrector

The excluded single word $XYX$ cannot be produced by $C$, because both its endpoints are $X$ and $CXYX=0$. The other two excluded directions are actual local vertex images:

$$
\boxed{
C(XIZ-ZIX)=g(XIY+YIX),\qquad
C(XZZ-ZZX)=g(XZY+YZX).}
\tag{9}
$$

Both input vectors have the required even-$Y$, reflection-odd first-corrector symmetry. There is no symmetry justification for deleting them. Nor is deletion generally cost decreasing. Let $a_b=XIZ-ZIX$ and $a_g=YYZ-ZYY$. Exact local algebra gives

$$
\langle j,\delta a_b\rangle=0,\qquad
\langle\delta a_b,\delta a_g\rangle=8g,\qquad
\|a_b\|^2=2.
$$

For the first cost $P_{\eta,j}(a)=\eta\|a\|^2+\eta^{-1}\|j-\delta a\|^2$ and $t=-8g/(2\eta^2+\|\delta a_b\|^2)$, therefore,

$$
P_{\eta,j}(a_g+t a_b)
=P_{\eta,j}(a_g)
-\frac{(8g)^2}{\eta(2\eta^2+\|\delta a_b\|^2)}
<P_{\eta,j}(a_g).
\tag{10}
$$

Projecting out $a_b$ increases this first-corrector cost. This does not prove that every useful family must use the excluded inputs; it shows that removing them requires an additional approximation or optimization argument.

Finally, $D_0$ is already in the attained block:

$$
D_0=gh(Y-ZYZ)-\frac{g^2}{2}(XYZ+ZYX).
$$

Any future combined relative-current/$\mathcal F_{10}$ projection must therefore retain the Gram cross terms and exact linear dependence. No new response calculation is performed here.

## Reproduction and limit

The single block calculation and saved finite certificate are reproduced by

```sh
uv run research/ising-energy-diffusion/work/local_source_range.py
uv run research/ising-energy-diffusion/work/local_source_range.py --verify research/ising-energy-diffusion/work/local-source-range.json
```

The first run completed in about six seconds and the saved ten columns and three witnesses passed exact readback. No span-five primitive search or per-word grid was run. The computational readback checks the finite-range certificate; the separate row-local argument supplies the larger-support exclusion.

Failure of an exact finite-local inverse does not imply a nonzero invariant component, an unbounded Abel response, or failure of approximate correctors. These remain spectral questions. The result enlarges the controlled local block and identifies two actual balanced-vertex directions that cannot be removed by any exact finite-local primitive.

The later [adjoint classification](adjoint-short-source-range.md) isolates the two unconstrained short first-corrector coefficients, while [the selected spectral criterion](excluded-source-spectral-criterion.md) gives a sufficient canonical estimate and a finite-ring bridge. The [known-channel response comparison](known-local-source-isolation.md) uses this full ten-dimensional image and retains the exact dependence with $D_0$ for both saved curve-point first trials.
