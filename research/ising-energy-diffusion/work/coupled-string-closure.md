# Coupled-string closure for the two adjoint sources

Date: 2026-11-15. Status: exact obstruction for an eventual $X/Y$-interior tail, including arbitrary bulk $Y$ insertions. This does not exclude a general finite-bond MPS, Hilbert inverse, or quasilocal inverse.

## Result

Use the susceptibility Hilbert space of canonical translation-summed Pauli words and

$$
H=\sum_j(Z_jZ_{j+1}+gX_j+hZ_j),\qquad
\delta=i[H,\,\cdot\,],\qquad
g=\frac75,\quad h=\frac{1809}{2000}.
$$

The two proposed adjoint inputs are

$$
p_1=XIZ-ZIX,\qquad p_2=XZZ-ZZX.
$$

Consider the enlarged Jordan–Wigner string class

$$
\mathscr S_{XY}=\overline{\operatorname{span}}
\{a\,u_1\cdots u_{L-2}\,b:
L\ge2,\ a,b\in\{X,Y,Z\},\ u_j\in\{X,Y\}\}.
\tag{1}
$$

This allows every endpoint Pauli, arbitrary length-dependent coefficients, and every number and position of bulk $Y$ insertions. No product coefficient, fixed bond, geometric tail, or reflection constraint is imposed. It is substantially larger than the usual bilinear Jordan–Wigner string family.

**Theorem.** Suppose $b\in D(\delta)$ is a finite local vector plus an element of $\mathscr S_{XY}$. If $\delta b$ is finite local, then $b$ itself is finite local.

Consequently the established [finite-local range classification](adjoint-short-source-range.md) gives

$$
\boxed{
\delta b=\alpha p_1+\beta p_2,\quad
b\in D(\delta)\cap
\bigl(\text{finite local}+\mathscr S_{XY}\bigr)
\quad\Longrightarrow\quad \alpha=\beta=0.}
\tag{2}
$$

The conclusion applies jointly to the two-source input: neither separate primitives nor an invertible mixing of the inputs can be realized in this class. A successful coupled-string construction must permit bulk letters beyond $X/Y$ at arbitrarily large spans. The coefficient mechanism below identifies bulk $Z$ as the first missing term.

## Interior marker

Write $b=b_{\rm loc}+t$, where $b_{\rm loc}$ has span at most $R$ and $t\in\mathscr S_{XY}$. Let $z=\delta b$ have span at most $M$, and set

$$
K=\max\{R+1,M\}.
$$

Fix a word $w$ in (1) of length $L>K$ containing an interior $Y$. Replace any one chosen interior $Y$ at site $j$ by $Z$, producing the output marker $m_j(w)$. The only allowed-string preimage of this output under $\delta$ is $w$ itself, through the transverse field at $j$:

$$
\boxed{
\langle m_j(w),\delta t\rangle
=-2g\langle w,t\rangle.}
\tag{3}
$$

All possible terms in the full generator are accounted for:

* The onsite transverse action $i[gX,Y]=-2gZ$ creates the marked $Z$. No other onsite action can create a bulk $Z$ from $X/Y$.
* A $ZZ$ bond strictly inside the $X/Y$ bulk commutes with the input: both factors anticommute with $Z$.
* An endpoint bond can change or remove an endpoint, but cannot introduce an interior $Z$. If an inward bond removes a $Z$ endpoint, the adjacent $X/Y$ becomes the new endpoint.
* An exterior bond adds a $Z$ endpoint and rotates the old endpoint into $X/Y$. It again creates no interior $Z$.

The marker has zero coefficient in both $z$ and $\delta b_{\rm loc}$ because $L>K$. Since $g\ne0$, equation (3) forces every interior-$Y$ coefficient of $t$ at these lengths to vanish.

This is a coefficient identity for infinite domain vectors, not an exchange of conditionally convergent commutator sums. For a fixed local marker $m$, skew-adjointness gives $\langle m,\delta t\rangle=-\langle\delta m,t\rangle$, and $\delta m$ has finite support. Equivalently, only finitely many input words at lengths $L-1,L,L+1$ can contribute.

The marker also supplies a quantitative bound. Choose, for each word containing an interior $Y$, its leftmost interior $Y$ as the marked site. Different input words have different resulting markers, because each marker contains exactly one interior $Z$. Thus

$$
4g^2\sum_{\substack{L>K\\w\text{ has interior }Y}}
|\langle w,t\rangle|^2
\le \|P_{\rm marker}\delta b\|^2.
\tag{4}
$$

For a finite target this right side is zero. For an approximate construction it measures an unavoidable residual unless the primitive includes the missing bulk-$Z$ preimages.

## Deep insertion

Only all-$X$ interiors remain at lengths above $K$. Take

$$
w=aX^{L-2}b,\qquad L\ge5,\quad L>K+1.
$$

Replace the second interior $X$, which is not adjacent to either endpoint, by $Y$ to obtain $v(w)$. After the preceding elimination, its unique surviving preimage is $w$, through the longitudinal field:

$$
\boxed{
\langle v(w),\delta t\rangle
=-2h\langle w,t\rangle.}
\tag{5}
$$

The reason for choosing a deep site is exact. Exterior extensions can rotate only the old endpoint, which becomes the first or last interior site. Inward endpoint bonds can only rotate the new endpoint. All same-length inputs retaining a bulk $Y$ and all adjacent-length inputs retaining such a $Y$ have already vanished, because $L-1>K$. Strictly interior $ZZ$ bonds again commute with an all-$X$ bulk. Thus none of them contributes to (5).

The left side is zero at these lengths. Since $h\ne0$, the all-$X$ coefficient vanishes. Therefore

$$
\boxed{\operatorname{span}(b)\le\max\{K+1,4\}.}
\tag{6}
$$

This proves the theorem with an explicit finite support bound. Applying the existing all-finite-support source-range theorem proves (2). The argument did not use a top-shell maximum for the original infinite vector and did not assume exponential decay.

## Finite-bond consequence

Any finite-bond MPS/MPO whose eventual canonical coefficients are supported on (1) is covered by the theorem, even if its auxiliary matrices do not commute and it allows all bulk $Y$ patterns. Its transfer-matrix norm can be finite or exponentially convergent without resolving the independent closure obstruction (3).

A separate [local-divergence calculation](product-bulk-divergence-obstruction.md) addresses a different natural repair: replace the fixed bulk letter by a general local product $T=tI+xX+yY+zZ$, retaining every insertion in its expansion. For the standard exact local divergence identity, the full onsite-plus-bond algebra forces $T=tI$ at the actual couplings. More generally, commuting auxiliary bulk tensors satisfying that identity have zero joint nonidentity eigenvalues and can generate at most $D-1$ nonidentity letters at bond $D$. Hence an arbitrary-weight tail within that local divergence mechanism needs noncommuting auxiliary propagation.

These restrictions leave a concrete next target: a noncommuting auxiliary tensor carrying bulk $Z$ (and any resulting identity holes), with exact boundary source matching. They do not show that such a tensor exists or that every finite-bond representation must satisfy a local divergence identity.

## Exact motif check

The proof is analytic. A single fixed-length rational check in [coupled_string_closure.py](coupled_string_closure.py) retains all allowed inputs at lengths five, six, and seven, the only spans that can contribute to a span-six output. It checks:

* 504 allowed input words;
* 135 distinct transverse-field markers, each with its unique coefficient $-2g=-14/5$;
* nine deep longitudinal markers after the interior-$Y$ elimination, each with its unique coefficient $-2h=-1809/1000$.

The result is recorded in [coupled-string-closure.json](coupled-string-closure.json). There is no support sweep, parameter grid, or finite-charge search.

```sh
uv run research/ising-energy-diffusion/work/coupled_string_closure.py
```

## Scope

No finite-Hilbert-norm primitive of either input has been constructed. No statement about the actual input spectral density, the output invariant weight, the physical two-source memory correction, or diffusion follows from these restricted-ansatz obstructions. The useful conclusion is that retaining arbitrary bulk $Y$ insertions alone does not close the Jordan–Wigner route: the transverse field forces a genuinely larger bulk alphabet, and the simplest commuting-product divergence repairs cannot support an arbitrary-weight tail.
