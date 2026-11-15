# Boundary forcing required by the finite current dual

Date: 2026-11-15. Status: exact consequences of the finite dual in [weight-four-current-obstruction.md](weight-four-current-obstruction.md). The witness and its commutator are reused from that note's rational certificate; no new solve or independent check is performed here.

## Source convention

Use the physical current \(j=g(YZ-ZY)\), so \(\|j\|^2=2g^2\). The certified Hermitian vector \(w\) is normalized by

\[
\langle YZ-ZY,w\rangle=2,
\qquad \langle w,j\rangle=2g.
\]

It is odd in reflection and linear \(Y\) parity, has span at most five, and obeys \(P_{\le4}\delta w=0\). Decompose

\[
w=u+y,
\quad u=P_{\le4}w,
\quad y=P_5w,
\quad t=\delta w.
\tag{1}
\]

The vector \(t\) has only weights five and six and span at most six. Write

\[
U=\|u\|,\quad Y=\|y\|,\quad F=\|Ju\|,
\quad T=\|t\|,\quad N=\|w\|,
\qquad J=J_{45}.
\]

All these constants are fixed, with their exact rational squares determined by [weight-four-dual-check.json](weight-four-dual-check.json). In particular \(N^2\simeq17.3088341766133\), \(T^2\simeq180.91101727123737\), and \(Ju\ne0\).

## Local boundary identity

At the weight-four cut, the exact block equations are

\[
\delta=
\begin{pmatrix}\delta_{\mathrm L}&-J^\dagger\\J&\delta_{\mathrm H}\end{pmatrix},
\qquad
\delta_{\mathrm L}u=J^\dagger y,
\qquad
t=Ju+\delta_{\mathrm H}y.
\tag{2}
\]

For an arbitrary first corrector \(a\in D(\delta)\), put \(r=j-\delta a\) and \(f=Ja_{\mathrm L}\). Pairing its low equation with \(u\), with inner product linear in the second argument, gives

\[
\boxed{
\langle y,f\rangle+\langle Ju,a_{\mathrm H}\rangle
=-2g+\langle u,r_{\mathrm L}\rangle.}
\tag{3}
\]

Both test vectors on the left have weight exactly five. Hence the second term sees only \(P_5a\), not an unrestricted high-weight tail. In particular,

\[
\boxed{
Y\|Ja_{\mathrm L}\|+F\|P_5a\|
\ge(2g-U\|r_{\mathrm L}\|)_+.}
\tag{4}
\]

Thus a vanishing-residual family must retain either an incoming interface component or a nonzero component in the first high-weight shell. It cannot avoid both by moving its primitive to arbitrarily large weight or arbitrarily distant support. The test vectors in (3) are fixed local vectors.

The distinction between the two terms is essential: \(Ju\) is nonzero, so (3) does not give a forcing-norm lower bound by itself. The [sharp interface norm](weight-interface-coercivity.md), \(\|J\|=2\sqrt{14}\), also yields

\[
\boxed{
56Y^2+F^2>0,\qquad
\|(I-\Gamma)a_{\mathrm L}\|^2+\|P_5a\|^2
\ge\frac{(2g-U\|r_{\mathrm L}\|)_+^2}{56Y^2+F^2}.}
\tag{5}
\]

This locates the necessary primitive component relative to the exact interface-kernel projection \(\Gamma\).

The simpler full-dual identity is

\[
\langle t,a_{\mathrm H}\rangle=-2g+\langle w,r\rangle,
\qquad
\|a_{\mathrm H}\|
\ge\frac{(2g-N\|r\|)_+}{T}.
\tag{6}
\]

The [dual note](weight-four-current-obstruction.md) already records this high-weight norm consequence. Equations (3)–(5) additionally identify its two boundary contributions. A fixed positive primitive norm is compatible with a critical cost \(\eta\|a_\eta\|^2+\eta^{-1}\|r_\eta\|^2=O(1)\); none of these inequalities forces divergence of that cost.

## Canonical propagated forcing

Let \(b_\eta=(\eta-\delta)^{-1}j\), let \(f_\eta^{\mathrm{res}}=Jb_{\eta,\mathrm L}\), and retain the exact bath propagation

\[
b_{\eta,\mathrm H}=(\eta-\delta_{\mathrm H})^{-1}f_\eta^{\mathrm{res}}.
\]

Pairing the low resolvent equation with \(u\) gives

\[
\boxed{
\langle y,f_\eta^{\mathrm{res}}\rangle
+\left\langle Ju,(\eta-\delta_{\mathrm H})^{-1}f_\eta^{\mathrm{res}}\right\rangle
=2g-\eta\langle u,b_{\eta,\mathrm L}\rangle.}
\tag{7}
\]

This is a required local matrix element of the actual propagated interface source. Using (2), its left side is also

\[
\langle t+\eta y,b_{\eta,\mathrm H}\rangle.
\]

The vectors \(t\) and \(y\) have opposite \(Y\) parity, so their inner product vanishes. Since \(\eta\|b_\eta\|^2=m_j(\eta)\), Cauchy–Schwarz proves the pointwise lower bound

\[
\boxed{
\|b_{\eta,\mathrm H}\|^2
\ge\frac{\bigl(2g-U\sqrt{\eta m_j(\eta)}\bigr)_+^2}
{T^2+\eta^2Y^2}.}
\tag{8}
\]

The positive Schur identity from [weight-interface-coercivity.md](weight-interface-coercivity.md) then gives

\[
\boxed{
m^{\mathrm H}_{f_\eta^{\mathrm{res}}}(\eta)
=\eta\|b_{\eta,\mathrm H}\|^2
\ge\eta\,
\frac{\bigl(2g-U\sqrt{\eta m_j(\eta)}\bigr)_+^2}
{T^2+\eta^2Y^2}.}
\tag{9}
\]

Under a bounded first current response, (7) tends to the nonzero value \(2g\), and

\[
\liminf_{\eta\downarrow0}\|b_{\eta,\mathrm H}\|^2
\ge\frac{4g^2}{T^2}.
\tag{10}
\]

The lower bound in (9) is only of order \(\eta\). It is therefore compatible with both bounded incoming-source response and the vanishing weighted response on the transfer curve. It supplies a necessary matrix element for an analysis of the selected high-weight forcing, rather than a low-frequency obstruction to that analysis.

## Boundary of a higher-weight continuation

The present dual does not extend to higher weight by simply appending a new top layer. Its certified weight-five commutator has the nonzero coefficient

\[
\langle ZXZZZ,P_5\delta w\rangle
=-\frac{2396960440000}{10641879199447}.
\tag{11}
\]

The word \(ZXZZZ\) lies in \(\ker J_{56}\): its only active \(X\) has both neighboring sites occupied by \(Z\), so no \(ZZ\)-bond term can add another occupied site. Consequently the component (11) is orthogonal to \(\operatorname{ran}J_{56}^\dagger\). A correction supported only at weight six changes the weight-five derivative by \(-J_{56}^\dagger\) of that correction; higher weights cannot affect weight five at all. They therefore cannot cancel (11).

This rules out continuing this particular witness while keeping all its weight-at-most-five coefficients fixed. A dual for weight five would require retuning existing layers, possibly including a weight-five correction whose contraction into weight four vanishes. No existence or impossibility statement for such a retuned dual, or for all fixed weight cutoffs, is established here.

The later [retuning construction](weight-five-retuning.md) succeeds by changing weights four through six while preserving every coefficient below weight four. It excludes all weight-at-most-five current primitives. The append-only obstruction above remains valid and explains why those lower-layer changes were needed.
