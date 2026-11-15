# Residual floor for a vanishing boundary descendant

Requiring the momentum descendant to vanish is obstructed in both the bounded boundary gauge and the [balanced physical-current gauge](balanced-descendant.md). In the latter, with $C=(\mathsf T_L-\mathsf T_R)/2$ and $j=g(YZ-ZY)$, every $a\in D(\delta_0)$ satisfies

$$
Ca=0\quad\Longrightarrow\quad
\|j-\delta_0a\|^2\ge\|j\|^2=2g^2.
$$

Thus a primitive in the minimal vertex's kernel cannot improve even the initial current residual. The proof and a quantitative descendant-norm bound are given below. These statements concern norms, not the low-frequency distribution of the descendant.

The [bounded boundary gauge](boundary-descendant.md) instead uses $\mathsf T=\mathsf T_L$, which exchanges first letters $Y,Z$ and annihilates first letter $X$. Its source is $u=ZY$. For this convention, an all-support bound is

$$
\boxed{
\mathsf Ta=0\quad\Longrightarrow\quad
\|u-\delta_0a\|^2\ge
\epsilon_h:=\frac{h^4-h^2+2}{h^4+4}
=\frac{29619207895361}{74709131895361}
\simeq0.396460340844,
\qquad u=ZY.
}
\tag{1}
$$

The bound is independent of the primitive norm and of support. A second local witness shows that any family whose first residual tends to zero must retain a descendant of norm at least approximately $0.438616$. Neither assertion forces a large low-frequency Abel cost: the descendant can have nonzero norm at high frequencies.

## First-letter decomposition

Let $P_X$ select words beginning with $X$. Since $g\ne0$,

$$
\ker\mathsf T=P_X\mathcal H,
\qquad \|\mathsf Ta\|=2g\|(1-P_X)a\|.
$$

Identify $P_X\mathcal H$ with $X\otimes\mathcal K$, where $\mathcal K$ is the tracial operator Hilbert space of the right half-chain, including its identity vector $e$. Let $\delta_R$ be the right-half-chain derivation, and let

$$
Cf=\tfrac12\{Z_1,f\}.
$$

Here $Z_1$ acts at the first tail site. The bounded self-adjoint operator $C$ has spectrum in $\{-1,0,1\}$; on the tail basis it exchanges $I$ and $Z$ and annihilates $X,Y$ at that site. Write $A=h+C$.

The full anchored commutator is exactly

$$
\boxed{
\delta_0(X\otimes f)
=X\otimes\delta_Rf-2Y\otimes Af-2ZY\otimes f.
}
\tag{2}
$$

The last term is the left-boundary extension. The middle term combines the longitudinal field with the bond from the first letter into the tail. The first term retains all right-half-chain evolution, including its exterior boundary. Its three output components have distinct first letters and are orthogonal.

Consequently, for $a=X\otimes f$,

$$
\|u-\delta_0a\|^2
=\|\delta_Rf\|^2+4\|Af\|^2+\|e+2f\|^2.
\tag{3}
$$

Dropping only the nonnegative first term and minimizing over the entire tail Hilbert space gives

$$
f_*=-\tfrac12(1+A^2)^{-1}e,
\qquad
\inf_f\bigl(4\|Af\|^2+\|e+2f\|^2\bigr)
=\langle e,A^2(1+A^2)^{-1}e\rangle.
$$

The spectral weights of $C$ in $e$ are one half at each of $\pm1$. Therefore the last expression is

$$
\frac12\left[
\frac{(h+1)^2}{1+(h+1)^2}
+\frac{(h-1)^2}{1+(h-1)^2}
\right]=\epsilon_h,
$$

which proves (1). The full restricted optimum may be larger, since $\delta_Rf_*$ was not set to zero. In fact $\epsilon_h\ge(3-\sqrt2)/4$ for every real $h$: minimizing over $h^2\ge0$ gives $h^2=2\sqrt2-2$.

These identities extend beyond local trials. The commutator $[P_X,\delta_0]$ is bounded because only the first onsite field and the two boundary-bond actions can change first-letter membership. Thus $P_X$ preserves the generator domain, and the orthogonal decomposition (2) extends by closure. No assumption on a finite support cutoff enters (1).

## A local dual witness for arbitrary correctors

Let $S f=ZY\otimes f$, and define the local vector

$$
w=S A^2(1+A^2)^{-1}e-Y\otimes A(1+A^2)^{-1}e.
\tag{4}
$$

Only tail letters $I,Z$ occur, so $w$ is supported on $Y,YZ,ZY,ZYZ$. The construction gives

$$
\langle u,w\rangle=\|w\|^2=\epsilon_h,
\qquad P_X\delta_0w=0.
\tag{5}
$$

For the second equality, pair (2) with (4). The $X$ term vanishes by first-letter orthogonality; the two remaining terms cancel because $A$ commutes with $(1+A^2)^{-1}$. Skew-adjointness of $\delta_0$ then gives $P_X\delta_0w=0$.

For any $a\in D(\delta_0)$, with $r=u-\delta_0a$, use (5) to obtain

$$
\epsilon_h
\le\sqrt{\epsilon_h}\,\|r\|
+\|(1-P_X)a\|\,\|\delta_0w\|.
$$

Hence

$$
\boxed{
\|\mathsf Ta\|
\ge\kappa\left(1-\frac{\|r\|}{\sqrt{\epsilon_h}}\right)_+,
\qquad
\kappa=\frac{2g\epsilon_h}{\|\delta_0w\|}
\simeq0.438616029083.
}
\tag{6}
$$

The positive part notation accounts for large residuals. All source and norm quantities use the common anchored Hilbert space; no current normalization is substituted for $u$.

The [exact local contraction](vertex_kernel_obstruction.py) evaluates $w$ and its full commutator using rational arithmetic. The [saved result](vertex-kernel-obstruction.json) contains every coefficient, verifies both equalities in (5), and retains the exact square

$$
\kappa^2=
\frac{6878012214573144729142511316640000}
{35751473432942579212541568718666401}.
$$

The displayed decimals are approximate; the rational expressions define the bounds. Reproduce the contraction with:

```sh
uv run research/ising-energy-diffusion/work/vertex_kernel_obstruction.py
```

## Consequence and scope

A critical first family has $\|r_\eta\|^2=O(\eta)$. It cannot lie in $\ker\mathsf T$, since (1) would give a positive residual floor. More generally (6) implies $\liminf_{\eta\downarrow0}\|\mathsf Ta_\eta\|\ge\kappa$. Increasing support cannot remove this conclusion.

This does not refute the weighted descendant estimate $\eta m_{\mathsf Ta_\eta}(\rho)\le C$. A fixed positive norm can coexist with small low-frequency mass. It also does not obstruct a different momentum gauge, control of the actual descendant, or the diffusion proposition. The result closes the specific strategy of eliminating the first-letter vertex by constraining every primitive to its kernel.

## Balanced vertex obstruction

The same shortcut is even more directly excluded for the balanced vertex. Use the physical symmetric current $j=g(YZ-ZY)$ and the local companion $v=XY+YX$. Exact Pauli algebra gives

$$
\delta_0j=2gh(XZ-ZX),\qquad
Cv=g(XZ-ZX),\qquad
\boxed{\delta_0j=2hCv.}
\tag{7}
$$

The full operator $C$ is self-adjoint and bounded. Hence, for every generator-domain primitive,

$$
\langle j,\delta_0a\rangle
=-2h\langle v,Ca\rangle.
$$

If $Ca=0$, the current is orthogonal to its proposed commutator, so

$$
\boxed{\|j-\delta_0a\|^2
=2g^2+\|\delta_0a\|^2\ge2g^2.}
\tag{8}
$$

This conclusion does not require any reflection or $Y$-parity restriction on $a$ and includes infinite-support vectors. More generally, put $r=j-\delta_0a$. Since $\|v\|=\sqrt2$ and $\|j\|=\sqrt2g$,

$$
\boxed{
\|Ca\|\ge\frac{g^2}{\sqrt2h}
\left(1-\frac{\|r\|}{\sqrt2g}\right)_+.
}
\tag{9}
$$

Thus a family with vanishing physical-current residual must have $\liminf\|Ca\|\ge g^2/(\sqrt2h)$, approximately $1.53226$. The exact squared constant and both sides of (7) are included in the same rational contraction record. Formula (9) uses the physical current, whereas (6) uses the unit source $ZY$; the numerical constants must not be interchanged.

Even the minimal centered descendant therefore needs dynamical spectral control. Its nonzero norm cannot by itself violate the weighted Abel estimate: mass away from zero costs little at small frequency. The obstruction closes the vertex-kernel shortcut in the physical gauge without claiming that the descendant condition itself fails.

The [exact local inverse](local-source-inverse.md) makes the distinction concrete: the test source $v=XY+YX$ in (7) is itself a finite-local derivative with Abel response $O(\rho)$. Its forced form factor in $Ca$ is not an obstruction to the weighted descendant bound.
