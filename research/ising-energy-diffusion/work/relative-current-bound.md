# Uniform Abel bound for a relative energy current

Date: 2026-11-15. Status: unconditional source-specific spectral bound and explicit local correctors. This does not establish the balanced descendant estimate or diffusion. No numerical calculation is used.

## Result

Use the specified symmetric density and its physical local current,

\[
e_x=Z_xZ_{x+1}+\frac g2(X_x+X_{x+1})+\frac h2(Z_x+Z_{x+1}),
\]

\[
j_x=g(Y_xZ_{x+1}-Z_{x-1}Y_x),
\qquad \delta_0e_x=j_x-j_{x+1}.
\]

For separation \(r\ge4\), define the Hermitian local vectors

\[
P_r=e_0e_r,\qquad
\mathcal D_r=j_0e_r-e_0j_{r+1}.
\]

The products are separated, so their factors commute. In the zero-momentum fluctuation Hilbert space,

\[
\delta_0P_r=\mathcal D_r-\mathcal D_{r-1}.
\tag{1}
\]

For \(m_w(\rho)=\langle w,\rho(\rho^2+L_0^2)^{-1}w\rangle\), the new bound is

\[
\boxed{
\sup_{\rho>0}m_{\mathcal D_r}(\rho)
\le C_{\mathrm{rel}}:=2|g|\chi^{3/2},
\qquad r\ge4.}
\tag{2}
\]

It follows from exact static Gram matrices and a discrete trace inequality. It assumes neither diffusion nor bounded Abel response of the original current. Each individual relative-current source has zero invariant weight and linearly bounded spectral mass near zero.

The subsequent [contact primitive](relative-current-contact.md) gives a stronger fixed-separation result: $\mathcal D_r=\delta_0B_r$ with an explicit finite-local $B_r$, including all overlapping contacts. Thus its Abel response is actually $O(\rho)$ and its integrated evolution is uniformly bounded in time at fixed $r$. The theorem here remains useful because its constant is independent of separation; the contact primitive norm grows with $r$.

## Exact Gram matrix

Let

\[
c(n)=\tau(e_ne_0),\qquad
\widehat c(p)=1+(g^2+h^2)\cos^2(p/2)=s_e(p).
\]

The only nonzero values are \(c(0)=1+(g^2+h^2)/2\) and \(c(\pm1)=(g^2+h^2)/4\). Also

\[
\sum_xe^{-ipx}\tau(j_xj_0)=2g^2,
\qquad \tau(j_xe_y)=0.
\tag{3}
\]

For \(r,s\ge4\), direct product-trace factorization gives

\[
\boxed{
\langle P_r,P_s\rangle_0
=\sum_xc(x)c(r-s-x),
\qquad
\langle\mathcal D_r,\mathcal D_s\rangle_0
=4g^2c(r-s).}
\tag{4}
\]

Here is why no connected or crossed contribution is omitted. Each individual Pauli monomial in either \(e_x\) or \(j_x\) occupies at most one bond, even though the two terms of \(j_x\) together span three sites. In each four-factor trace, the nearest support sites of the two initially separated factors are at least three lattice spacings apart. The other two single-bond factors cannot bridge that distance and make the entire overlap graph connected. A singleton component has zero trace. Thus only two-pair factorizations survive. A current-energy pair has zero trace by Pauli orthogonality. The reversed energy-pair matching would require positive separations \(r,s\) to have \(r+s\le2\), which is impossible.

More explicitly, put \(A_r=j_0e_r\) and \(B_r=e_0j_{r+1}\). Their two families are mutually orthogonal, and each family has Gram matrix \(2g^2c(r-s)\). The current-current contraction fixes their relative translation, because (3) has support only at zero. Adding the two families proves the second identity in (4).

For finitely supported coefficient sequences on \(r\ge4\), write

\[
\mathcal P f=\sum_r f_rP_r,\qquad
\mathcal D f=\sum_r f_r\mathcal D_r.
\]

The Fourier multipliers of their Gram matrices are \(s_e(p)^2\) and \(4g^2s_e(p)\). Since \(1\le s_e(p)\le\chi\),

\[
\boxed{\|\mathcal P f\|\le\chi\|f\|_2,
\qquad
2|g|\|f\|_2\le\|\mathcal D f\|
\le2|g|\sqrt\chi\|f\|_2.}
\tag{5}
\]

These extend to the corresponding bounded packet maps on \(\ell^2\). No time-dependent clustering estimate enters (4)–(5).

## Discrete trace bound

Fix \(r\ge4\), and let \(w\in D(\delta_0)\). Set

\[
F_n=\langle\mathcal D_{r+n},w\rangle_0,
\qquad n\ge0.
\]

Bessel's inequality for the second packet map in (5) gives

\[
\|F\|_2\le2|g|\sqrt\chi\|w\|.
\]

Equation (1) and skew-adjointness imply

\[
F_n-F_{n+1}
=\langle P_{r+n+1},\delta_0w\rangle_0,
\qquad
\|F-\operatorname{shift}F\|_2\le\chi\|\delta_0w\|.
\]

Only pairs of separation at least five occur in this step, so there is no lower-boundary contact term. Since \(F\in\ell^2\), it tends to zero. Telescoping and Cauchy–Schwarz therefore give

\[
\begin{aligned}
|F_0|^2
&=\sum_{n\ge0}\operatorname{Re}
\bigl[(F_n-F_{n+1})^*(F_n+F_{n+1})\bigr]\\
&\le2\|F\|_2\|F-\operatorname{shift}F\|_2.
\end{aligned}
\]

Consequently

\[
\boxed{
|\langle\mathcal D_r,w\rangle_0|^2
\le4|g|\chi^{3/2}\|w\|\|\delta_0w\|.}
\tag{6}
\]

For every \(\rho>0\), the right side is at most

\[
C_{\mathrm{rel}}
\left(\rho\|w\|^2+\rho^{-1}\|\delta_0w\|^2\right).
\]

Taking the dual norm of the positive operator \(\rho+L_0^2/\rho\) proves (2). This proof uses only finite local identities and bounded packet maps; the test vector may have infinite support.

## Spectral and time consequence

The Abel kernel is at least \(1/(2\rho)\) on \([-\rho,\rho]\). Hence

\[
\boxed{
\|\mathbf1_{[-\rho,\rho]}(L_0)\mathcal D_r\|^2
\le4|g|\chi^{3/2}\rho,
\qquad P_0\mathcal D_r=0.}
\tag{7}
\]

This is an actual unconditional exclusion of invariant weight for these sources, rather than the unproved exclusion for the original current.

It also excludes invariant weight from the entire closed relative-current channel. The map \(\mathcal D:\ell^2\to\mathcal H\) is bounded and bounded below by (5), so its range is closed. Since \(P_0\mathcal D_r=0\) for each basis coordinate, continuity gives \(P_0\mathcal D f=0\) for every \(f\in\ell^2\). This closure argument does not extend the uniform Abel bound to arbitrary \(\ell^2\) packets, nor does it give a uniform rate for parameter-dependent coefficients.

There is also a uniform integrated-propagation bound. The elementary estimate

\[
\frac{4\sin^2(x/2)}{x^2}\le\frac5{1+x^2}
\]

follows by using \(|\sin(x/2)|\le|x|/2\) for \(|x|\le2\) and \(|\sin(x/2)|\le1\) otherwise. Applying it to the spectral measure gives

\[
\boxed{
\left\|\int_0^T e^{t\delta_0}\mathcal D_r\,dt\right\|^2
\le5T\,m_{\mathcal D_r}(1/T)
\le5C_{\mathrm{rel}}T.}
\tag{8}
\]

Neither (2) nor (8) asserts a limit for the Abel response, a positive coefficient, or a heat kernel.

## Explicit local corrector

The bound also has a constructive spatial interpretation. For an integer \(L\ge1\), set

\[
b_{r,L}=-\sum_{n=1}^L\frac{L-n+1}{L}P_{r+n}.
\]

Continuity telescopes exactly:

\[
\mathcal D_r-\delta_0b_{r,L}
=\frac1L\sum_{n=1}^L\mathcal D_{r+n}.
\]

The Gram bounds give

\[
\|b_{r,L}\|^2\le
\chi^2\frac{(L+1)(2L+1)}{6L},
\qquad
\|\mathcal D_r-\delta_0b_{r,L}\|^2\le\frac{4g^2\chi}{L}.
\tag{9}
\]

Thus \(L\) of order \(1/\rho\) produces an explicit finite-local critical corrector family for every fixed relative-current source. This construction is weaker in its constant than (2), but proves the existence of the family directly, without a transport assumption or an inverse-generator ansatz.

## Packet cancellation

For every \(f\in\ell^1\), the triangle inequality in the positive Abel norm gives

\[
\boxed{m_{\mathcal D f}(\rho)
\le C_{\mathrm{rel}}\|f\|_1^2,
\qquad \rho>0.}
\tag{10}
\]

For a finite packet with \(\sum_r f_r=0\), define its discrete primitive

\[
F_r=\sum_{s\ge r}f_s.
\]

Then \(F_4=0\), so the contact at separation three vanishes, and

\[
\mathcal D f=\delta_0\mathcal P F,
\qquad
\boxed{m_{\mathcal D f}(\rho)\le\rho\chi^2\|F\|_2^2.}
\tag{11}
\]

More generally, split off \(\sigma\mathcal D_{r_0}\), with \(\sigma=\sum_r f_r\) and any fixed \(r_0\ge4\). If \(F\) is the discrete primitive of \(f-\sigma\mathbf1_{r_0}\),

\[
\boxed{
m_{\mathcal D f}(\rho)
\le\left(\sqrt{C_{\mathrm{rel}}}|\sigma|
+\sqrt\rho\,\chi\|F\|_2\right)^2.}
\tag{12}
\]

This is an exact relative-gradient cancellation. It identifies the packet's constant-coefficient part and the part that is a time derivative. It does not assume that a current corrector's descendant has either part uniformly controlled.

After retaining the finite contact primitive, a zero-sum condition is unnecessary when the full cumulative coefficient sequence is square summable. The [Dirichlet Green comparison](relative-current-green.md) supplies that exact primitive and a massive coefficient quadratic form, with the boundary term included.

For example, a descendant component \(\mathcal D f_\eta\) with \(\eta\|f_\eta\|_1^2\) bounded automatically satisfies the desired weighted second-source bound at every frequency. The first corrector relation alone has not been shown to supply such coefficients or to place the entire descendant in this channel. An arbitrary \(\ell^2\) family is not covered by (10).

## The forced local contact

The limitation can be seen directly in the actual balanced source. Let \(C=\mathsf T_-\), let \(a_\eta\) be a first corrector for the physical current \(j=g(YZ-ZY)\), and put

\[
r_\eta=j-\delta_0a_\eta,
\qquad z_\eta=Ca_\eta,
\qquad v=XY+YX.
\]

The exact identity \(\delta_0j=2hCv\) from [vertex-kernel-obstruction.md](vertex-kernel-obstruction.md) implies

\[
\boxed{\langle v,z_\eta\rangle
=\frac{\langle j,r_\eta\rangle-2g^2}{2h}.}
\tag{13}
\]

The local vector \(v\) is orthogonal to every separated \(\mathcal D_r\), since its span is two. Therefore the entire balanced descendant cannot be treated as a separated relative-current packet: it contains a forced contact component \(\beta_\eta v\), where

\[
\beta_\eta=\frac{\langle j,r_\eta\rangle-2g^2}{4h}
\longrightarrow-\frac{g^2}{2h}
\]

whenever the first residual tends to zero.

This contact does not create a difficulty on frequency curves with \(\eta/\rho\to0\). A critical first residual keeps \(\beta_\eta\) bounded, and without any assumption on the spectral measure of \(v\),

\[
\boxed{\eta m_{\beta_\eta v}(\rho)
\le2|\beta_\eta|^2\eta/\rho.}
\tag{14}
\]

In particular it vanishes as \(O(\eta^{1/3})\) on the [transfer curve](joint-transfer-curve.md) \(\rho=\eta^{2/3}\). This observation concerns only the forced bounded contact. It does not bound the orthogonal remainder of \(z_\eta\).

The later [three-site inverse](local-source-inverse.md) proves \(v=\delta a_v\), sharpening this particular bounded-coefficient contribution to \(\eta m_{\beta_\eta v}(\rho)\le\eta\rho|\beta_\eta|^2\|a_v\|^2=O(\eta^{5/3})\) on the curve. It also controls a finite local block without assuming bounded coefficients. The broader source remains unresolved.

## Remaining issue

Each fixed actual relative-current source now has an unconditional bounded Abel response, explicit local critical correctors, and a spectral-window bound. Packet gradients and the forced bounded contact also have precise control.

The [endpoint stress reduction](stress-channel-reduction.md) now uses the first-corrector equation to remove residual and relative-gradient contributions, with the contact boundary retained. Its remaining stress coefficient estimate and the channel complement are still uncontrolled. Neither an \(\ell^1\) coefficient estimate nor an operator-norm bound on the entire even-reflection, odd-\(Y\) sector is claimed.
