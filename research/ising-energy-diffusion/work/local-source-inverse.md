# Exact inverse for the balanced local contact

Date: 2026-11-15. Status: exact finite-local identities and unconditional spectral bounds for the actual Ising generator. This resolves the local source question left in [the relative-current contact note](relative-current-contact.md). It does not bound the nonlocal remainder of a balanced descendant or settle diffusion.

## Result

Let $\delta=i[H,\cdot]$ act in the zero-momentum anchored Pauli-word space, with $g=7/5$ and $h=1809/2000$. Both previously unresolved local sources have exact primitives of span three:

$$
\boxed{\delta a_v=v:=XY+YX,}
$$

$$
\boxed{
a_v=\frac{Z}{3g^2}+\frac{XZ+ZX}{6g}+\frac{YY}{3h}
+\frac{2g^2+h^2-2}{6g^2h}ZZ-\frac{ZXZ}{3gh},}
\tag{1}
$$

and

$$
\boxed{\delta a_z=z:=ZYZ,}
$$

$$
\boxed{
a_z=-\frac{Z}{3g}-\frac{XZ+ZX}{6}+\frac{gYY}{6h}
+\frac{g^2-h^2-1}{6gh}ZZ-\frac{ZXZ}{6h}.}
\tag{2}
$$

The identities hold algebraically whenever $g,h\ne0$, with Ising bond coefficient one. Their coefficients are real, and both primitives are reflection even and even in linear $Y$ parity. In particular,

$$
P_0^{\rm inv}v=P_0^{\rm inv}z=0,
\qquad
m_v(\rho)\le\rho\|a_v\|^2,
\qquad
m_z(\rho)\le\rho\|a_z\|^2.
\tag{3}
$$

These source bounds are independent of the energy-current response. The span-three inverse also covers every reflection-even, odd-$Y$ source of span at most two and one additional three-site source. That finite-dimensional statement gives a bounded operator which removes the corresponding contact block of a descendant.

## Local cancellation

Direct Pauli algebra, including all exterior bonds, gives

$$
\delta Z=2gY,\qquad
\delta ZZ=2g(YZ+ZY),
$$

$$
\delta(XZ+ZX)
=-2h(YZ+ZY)+2gv-4Y-4ZYZ,
$$

$$
\delta YY=2hv-2g(YZ+ZY)+2(ZXY+YXZ),
$$

$$
\delta ZXZ=-2hZYZ+2g(YXZ+ZXY)-2(YZ+ZY).
\tag{4}
$$

Set

$$
A=ZXZ-gYY-\frac h2(XZ+ZX)
+\frac{2-2g^2-h^2}{2g}ZZ-\frac hgZ.
$$

The $YXZ+ZXY$ terms from the first two summands cancel. The $ZYZ$ terms from the first and third cancel. The remaining $YZ+ZY$ and $Y$ terms are canceled by the last two summands. The two surviving contributions to $v$ are $-2ghv$ and $-ghv$, so

$$
\delta A=-3ghv.
\tag{5}
$$

Equation (1) is $a_v=-A/(3gh)$. The earlier contact identity was

$$
\delta B_v=v-\frac2g z,
\qquad
B_v=\frac Z{g^2}+\frac{XZ+ZX}{2g}+\frac{hZZ}{2g^2}.
$$

Therefore $a_z=(g/2)(a_v-B_v)$ proves (2). The apparent three-site remainder in the previous contact analysis is itself an exact local coboundary.

The inverse genuinely needs span three. If a primitive for either $v$ or $z$ had span at most two, projection onto even $Y$ parity and even reflection would preserve its source equation. Such a primitive is a linear combination of

$$
X,\quad Z,\quad XX,\quad YY,\quad ZZ,\quad XZ+ZX.
$$

In addition to (4),

$$
\delta XX=-2hv-2(XYZ+ZYX),\qquad
\delta X=-2(YZ+ZY+hY).
$$

The independent output pairs $XYZ+ZYX$ and $ZXY+YXZ$ force the $XX$ and $YY$ coefficients to vanish. For source $v$, the $ZYZ$ row then forces the $XZ+ZX$ coefficient to vanish, leaving no $v$ output. For source $z$, the $v$ row forces that coefficient to vanish, leaving no $ZYZ$ output. Thus no primitive of span at most two exists for either source. This argument is a six-word elimination, not an extrapolation from a finite-rank search.

## Exact norm and spectral consequence

Anchored Pauli orthogonality gives

$$
\|a_v\|^2
=\frac1{9g^4}+\frac1{18g^2}+\frac1{9h^2}
+\frac{(2g^2+h^2-2)^2}{36g^4h^2}
+\frac1{9g^2h^2},
$$

$$
\|a_z\|^2
=\frac1{9g^2}+\frac1{18}+\frac{g^2+1}{36h^2}
+\frac{(g^2-h^2-1)^2}{36g^2h^2}.
$$

At the specified parameters these are

$$
\boxed{
N_v:=\|a_v\|^2
=\frac{594931438135361}{1810305073382400}
\simeq0.328636011070,}
$$

$$
\boxed{
N_z:=\|a_z\|^2
=\frac{196819875895361}{923625037440000}
\simeq0.213094998422.}
\tag{6}
$$

For either $(f,a)=(v,a_v)$ or $(z,a_z)$, functional calculus gives

$$
m_f(\rho)
=\int\frac{\rho x^2}{\rho^2+x^2}\,d\mu_a(x)
\le\rho\|a\|^2,
$$

$$
\|\mathbf1_{[-\epsilon,\epsilon]}(L_0)f\|^2
\le\epsilon^2\|a\|^2,
\qquad
\left\|\int_0^T e^{t\delta}f\,dt\right\|
\le2\|a\|.
\tag{7}
$$

In particular the invariant weight vanishes and the Abel response tends to zero at least linearly. A uniform bound on the whole positive frequency axis follows as well:

$$
\sup_{\rho>0}m_v(\rho)\le\sqrt{N_v/2},
\qquad
\sup_{\rho>0}m_z(\rho)\le\frac12\sqrt{N_z}.
\tag{8}
$$

Here the general inequality $\sup_\rho m_{\delta a}(\rho)\le\|a\|\|\delta a\|/2$ has been used, with $\|v\|=\sqrt2$ and $\|z\|=1$. None of these statements requires absence of other invariant vectors.

## Bounded inverse for a finite contact block

Let $\mathcal F$ have the orthonormal basis

$$
u_1=Y,\qquad
u_2=(YZ+ZY)/\sqrt2,\qquad
u_3=v/\sqrt2,\qquad
u_4=z,
$$

and let $P_{\mathcal F}$ be its orthogonal projection. The first three vectors span the entire reflection-even, odd-$Y$ subspace of support at most two. Define a finite-rank operator $R$ by

$$
Ru_1=\frac Z{2g},\qquad
Ru_2=\frac{ZZ}{2g\sqrt2},\qquad
Ru_3=\frac{a_v}{\sqrt2},\qquad
Ru_4=a_z,
\qquad R=RP_{\mathcal F}.
$$

Its range has span at most three and is contained in $D(\delta)$. The exact bounded-operator identity is

$$
\boxed{\delta R=P_{\mathcal F}.}
\tag{9}
$$

A sufficient norm bound follows from the Hilbert–Schmidt norm:

$$
\|R\|^2\le\kappa_{\mathcal F}^2
:=\frac3{8g^2}+\frac{N_v}{2}+N_z
=\frac{5719955915903267}{10057250407680000}
\simeq0.568739534569.
\tag{10}
$$

This bound is explicit and need not be optimal. It implies, for every $f\in\mathcal H$,

$$
\boxed{m_{P_{\mathcal F}f}(\rho)\le\rho\kappa_{\mathcal F}^2\|P_{\mathcal F}f\|^2,
\qquad P_0^{\rm inv}P_{\mathcal F}=0.}
\tag{11}
$$

For the actual balanced vertex $C=\mathsf T_-$, with $\|C\|=2g$, define $A_{\mathcal F}=RC$. Then

$$
\boxed{P_{\mathcal F}C=\delta A_{\mathcal F},\qquad
\|A_{\mathcal F}\|\le2g\kappa_{\mathcal F}.}
\tag{12}
$$

Both $A_{\mathcal F}$ and $\delta A_{\mathcal F}$ are bounded and finite rank. Moreover $A_{\mathcal F}^\dagger j=0$: the range of $R$ is even in $Y$, while the physical current is odd. These facts supply a bounded finite-rank coboundary for the projected vertex. No assertion about the complementary vertex $(I-P_{\mathcal F})C$ is included.

## Parameter-dependent descendant

Let a selected first-corrector family obey $\eta\|a_\eta\|^2\le C_1$, and put $z_\eta=Ca_\eta$. The four contact coefficients may grow as $\eta^{-1/2}$; they need not be bounded individually. Nevertheless (11) gives

$$
\boxed{
\eta m_{P_{\mathcal F}z_\eta}(\rho)
\le4g^2C_1\kappa_{\mathcal F}^2\rho.}
\tag{13}
$$

Thus the entire finite contact block satisfies the weighted descendant condition uniformly near zero frequency, and its contribution vanishes as $\rho\downarrow0$. The positive Abel-norm triangle inequality also gives

$$
\left|\sqrt{\eta m_{z_\eta}(\rho)}
-\sqrt{\eta m_{(I-P_{\mathcal F})z_\eta}(\rho)}\right|
\le2g\kappa_{\mathcal F}\sqrt{C_1\rho}.
\tag{14}
$$

On the [single transfer curve](joint-transfer-curve.md), $\rho=\eta^{2/3}$, this error is $O(\eta^{1/3})$. The bound removes only a finite source block, not the unresolved complement.

For the particular forced component $\beta_\eta v$ whose coefficient stays bounded by the first-corrector residual identity, the estimate is stronger:

$$
\eta m_{\beta_\eta v}(\rho)
\le|\beta_\eta|^2N_v\eta\rho
=O(\eta^{5/3})
\quad\text{on }\rho=\eta^{2/3}.
\tag{15}
$$

Unlike the earlier norm-only estimate of order $\eta/\rho$, this uses the exact inverse. It does not require a conclusion about the original current's transport or invariant weight.

## Compression of the remaining vertex

The finite block can also be removed from the self-adjoint remaining vertex \(W\) in [the source normal form](stress-channel-reduction.md). That vertex changes linear \(Y\) parity, while every vector in \(\mathcal F\) is odd. Therefore \(P_{\mathcal F}WP_{\mathcal F}=0\). Put

\[
\widetilde W=(I-P_{\mathcal F})W(I-P_{\mathcal F}),
\qquad Q_{\mathcal F}=RW.
\]

Using \(\delta R=P_{\mathcal F}\) and its adjoint gives

\[
\boxed{W-\widetilde W
=P_{\mathcal F}W+WP_{\mathcal F}
=\delta Q_{\mathcal F}-Q_{\mathcal F}^\dagger\delta.}
\tag{16}
\]

Both \(Q_{\mathcal F}\) and \(\delta Q_{\mathcal F}\) are bounded, and \(Q_{\mathcal F}^\dagger j=0\) because \(R^\dagger j=0\). Thus the global identity \(C=W+\delta Q-Q^\dagger\delta\) remains valid after replacing \(W\) by \(\widetilde W\) and \(Q\) by \(Q+Q_{\mathcal F}\). For a first-critical family, this further compression changes the weighted source square root by at most

\[
\sqrt{C_1}\,\|Q_{\mathcal F}\|
\left(\sqrt\rho+\frac\eta{\sqrt\rho}\right).
\tag{17}
\]

It is therefore another equivalent selected-source condition on the transfer curve. The compression removes this entire finite local block on both sides and preserves self-adjointness. It does not estimate the response of the complementary source or imply a gap there. Since the correction acts only below Pauli weight five, the [high-weight bath obstruction](remainder-weight-obstruction.md) still applies.

## Exact check and scope

[check_local_source_inverse.py](check_local_source_inverse.py) reuses the rational Pauli implementation already used for [the contact check](check_relative_contact.py). It verifies (1), (2), their relation to the earlier $B_v$, and the two elementary one- and two-site inverses used in (9). All five checks pass, with every exterior commutator term retained. [The output archive](local-source-inverse-check.json) records every coefficient, the exact squared norms, and the bound (10).

Reproduce from the repository root:

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_local_source_inverse.py --output research/ising-energy-diffusion/work/local-source-inverse-check.json
```

The proof is the displayed local cancellation, valid symbolically for nonzero $g,h$; the rational check verifies its implementation at the requested Hamiltonian. No conserved-charge classification, large finite-rank search, finite-ring spectral assumption, or hypothesis about the current response enters. What remains is the larger descendant source outside the controlled local and relative-current channels.

The subsequent [three-$Y$ inverse](yyy-source-inverse.md) extends this block by $YYY$, using an exact span-four primitive. It gives a five-dimensional right inverse of squared norm at most $0.694700609843$; the derivative and compression arguments above apply to the extended block. The [joint relative-current/local projection](local-remainder-response.md) retains contact overlaps and evaluates the resulting remainder response for the two saved first trials. The four-dimensional results here remain valid unchanged.

The later [complete short-source classification](local-source-range.md) identifies a ten-dimensional finite-local inverse image inside the thirteen-dimensional source space through span three. Three directions have no finite-local primitive at any span, including two actual balanced-vertex images. Its enlarged right inverse is separate from the five-source response archives and supplies no uniform inverse constant as source span grows.
