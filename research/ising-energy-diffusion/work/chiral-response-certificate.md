# Chiral response matrix certificate

Date: 2026-11-15. Status: exact stationary matrix identities and finite-rank response-difference enclosures. They apply to both physical baths in the local-vertex comparison, retaining the moving energy projection and every exterior residual. No small-momentum estimate follows from a finite-point certificate.

## Chiral finite-source response

Let $\delta^\dagger=-\delta$ on the bath Hilbert space, let $\eta>0$, and let $S=S^\dagger=S^{-1}$ satisfy $S\delta S=-\delta$. In the Ising application $S$ is linear $Y$ parity. The physical energy vector has even $Y$ parity, so its momentum-dependent projection commutes with $S$ and preserves this relation.

Put $D=\eta-\delta$ and $R=D^{-1}$. Then

$$
D^\dagger=SDS,\qquad R^\dagger=SRS,\qquad
(SR)^\dagger=SR,\qquad \|SR\|\le\eta^{-1}.
\tag{1}
$$

Let the columns of $F:\mathbb C^d\to\mathcal H$ be finite source vectors of definite $Y$ parity, with

$$
SF=FJ_F,\qquad J_F=\operatorname{diag}(\sigma_1,\ldots,\sigma_d),
\quad \sigma_i\in\{+1,-1\}.
$$

The sources need not be normalized or orthogonal. The finite response matrix $G=F^\dagger RF$ has the signed Hermitian form

$$
\boxed{H:=J_FG=F^\dagger SRF=H^\dagger.}
\tag{2}
$$

The signs cannot be discarded: $H$ need not be positive. Same-parity blocks of $G$ are positive Abel matrices, while opposite-parity blocks have the skew-adjoint relation inherited from (2).

## Stationary enclosure from one trial per column

Choose any trial map $X$ whose columns belong to $D(\delta)$, and compute the full residual map

$$
E=F-DX.
$$

Define the finite Hermitian matrix

$$
\widehat H
=J_FF^\dagger X+X^\dagger FJ_F-X^\dagger SDX.
\tag{3}
$$

There is an exact quadratic error identity:

$$
\boxed{H-\widehat H=E^\dagger SRE.}
\tag{4}
$$

Indeed, expanding $(F-DX)^\dagger SR(F-DX)$ and using $RD=DR=I$ and $D^\dagger S=SD$ gives (4). Thus

$$
\boxed{
-\frac{E^\dagger E}{\eta}
\ \le H-\widehat H\le\
\frac{E^\dagger E}{\eta}.}
\tag{5}
$$

This is a correlated Loewner enclosure of the entire signed response matrix. All entries on the right and in (3) are finite source, trial, and full-residual contractions. For finite Pauli trials they can be evaluated with exact rational or Gaussian-rational coefficients. No derivative of a nonlocal exact solution is needed.

The corresponding response estimate is $\widehat G=J_F\widehat H$. Entrywise,

$$
\widehat G_{ij}
=\langle F_i,X_j\rangle
+\sigma_i\langle X_i,SE_j\rangle,
\qquad
|G_{ij}-\widehat G_{ij}|
\le\frac{\|E_i\|\|E_j\|}{\eta}.
\tag{6}
$$

The second term makes this stationary: the error is a product of residuals rather than a single residual divided by $\eta$. The chiral relation supplies the adjoint trial $\sigma_iSX_i$ from the same source solve. A separate adjoint solve is unnecessary.

In particular, enlarging one local test trial improves a current-to-local form factor even if the current trial and its independent scalar response interval are unchanged. The assertion is only the error identity (6), not a claim that a chosen finite trial is optimal.

## Paired response difference

Suppose two projected bath generators satisfy

$$
\delta_+-\delta_-=WBW^\dagger,
\qquad B^\dagger=-B,
\qquad SW=WJ_b,\qquad J_bB=-BJ_b.
\tag{7}
$$

The two generators use the same energy projection and satisfy (1). Let $j$ have odd $Y$ parity, and define

$$
R_\pm=(\eta-\delta_\pm)^{-1},\qquad
a_\pm=W^\dagger R_\pm j,\qquad
m_\pm=\langle j,R_\pm j\rangle.
$$

The scalars are real, and the resolvent identity gives

$$
\boxed{m_+-m_-=-a_+^\dagger J_bB\,a_-.}
\tag{8}
$$

To see the sign, use $j^\dagger R_+W=-a_+^\dagger J_b$ from (1). Since $J_bB$ is Hermitian, (8) is consistent with the real scalar response, although arbitrary approximations to its two vectors need not make the expression exactly real.

Using $F=(j,W)$ in each bath, (3)–(6) certify $a_+$ and $a_-$ without subtracting two broad scalar response intervals. Suppose the entrywise estimates are $\widehat a_\pm$ with radii $\epsilon_{\pm,i}$. With $K_b=J_bB$,

$$
\widehat\Delta=-\operatorname{Re}
(\widehat a_+^\dagger K_b\widehat a_-),
$$

$$
\boxed{
|m_+-m_--\widehat\Delta|
\le\sum_{i,j}|(K_b)_{ij}|
\left[
\epsilon_{+,i}|\widehat a_{-,j}|
+|\widehat a_{+,i}|\epsilon_{-,j}
+\epsilon_{+,i}\epsilon_{-,j}
\right].}
\tag{9}
$$

A simpler norm bound replaces the sum by
$\|K_b\|(\epsilon_+\|\widehat a_-\|+
\|\widehat a_+\|\epsilon_-+\epsilon_+\epsilon_-)$, with
$\epsilon_\pm^2=\sum_i\epsilon_{\pm,i}^2$.
The entrywise form can exploit the sparse coupling matrix. The full residual Gram matrices in (5) retain more correlation information if a sharper finite-dimensional bound is needed.

For the physical symmetric-density memory, divide (8)–(9) by the common density norm $s_e(k)=\|E_k\|^2$. This normalization differs from the fixed-$q$ memory at nonzero momentum. The two sources and energy projections must agree before applying (8).

## Hermitian feedback matrix

There is also a one-bath finite-matrix formula. If $B$ is invertible, set

$$
G_b=W^\dagger R_-W,\quad H_b=J_bG_b,\quad
T=J_bB^{-1}-H_b,\quad h=J_bW^\dagger R_-j.
$$

Both $T$ and $H_b$ are Hermitian. The finite-rank inverse formula yields

$$
\boxed{m_+-m_-=-h^\dagger T^{-1}h.}
\tag{10}
$$

Invertibility follows from the resolvent identity because both full generators are skew-adjoint and $\eta>0$. It does not provide a uniform lower bound for the eigenvalues of $T$ as $\eta,k\to0$. The positive two-by-two Schur forms in [the physical vertex note](physical-two-source-resolvent.md) expose more of that structure.

For a rigorous finite-point enclosure, let $T_0=J_bB^{-1}-\widehat H_b$, let $\|T_0^{-1}\|\le t$, and let $\|H_b-\widehat H_b\|\le\varepsilon$. If $t\varepsilon<1$, then

$$
\|T^{-1}\|\le q:=\frac{t}{1-t\varepsilon},
\qquad
\|T^{-1}-T_0^{-1}\|\le q\varepsilon t.
$$

If $\|h-\widehat h\|\le e$, the error in
$-\widehat h^\dagger T_0^{-1}\widehat h$ is at most

$$
q(2\|\widehat h\|e+e^2)
+\|\widehat h\|^2q\varepsilon t.
\tag{11}
$$

All matrices here have the finite source dimension. Exact inverse arithmetic or validated norm bounds can certify $t$. When this perturbative inverse test is too broad, the two-bath identity (8) remains available without that test.

## Rational physical gauge

At the selected momentum, write $w=e^{ik}$ and undo the balanced gauge. The same physical density projector and current source can be represented by

$$
e_k=ZZ+\frac{1+w}{2}(gX+hZ),\qquad
j_k=g(wYZ-ZY).
$$

Their norms and coefficients are Gaussian rational when $w$ is. For the two local pairs, let
$A_1=XIZ$, $A_2=XZZ$, $B_1=ZIX$, $B_2=ZZX$, and

$$
r_i=(w-1)A_i+(\bar w-1)B_i,\qquad
q_1=XIY+YIX,\quad q_2=XZY+YZX.
$$

The removed skew-generator component is exactly

$$
D_b=\frac g2\sum_i
\left(|r_i\rangle\langle q_i|-|q_i\rangle\langle r_i|\right)
=WBW^\dagger,
$$

$$
W=(r_1,r_2,q_1,q_2),\qquad
B=\frac g2\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},
\qquad J_b=\operatorname{diag}(1,1,-1,-1).
\tag{12}
$$

It annihilates $e_k$, so the full and modified baths retain the same moving projection and current source. This is the gauge transform of the balanced $i\,2\sin(k/2)C_b$; the full raw momentum generator retains the cosine contribution automatically. The gauge changes no target observable.

Equations (5), (9), and (10) can therefore be evaluated without introducing a square-root coefficient field at $w=(3+4i)/5$. Their validity depends on retaining the full projected generator action and exterior rows, not on the choice of arithmetic representation.

## Scope

These identities certify dressed finite-source matrix elements at a specified momentum and frequency. They do not replace those elements by zero-momentum values, infer their small-momentum limit from one point, or make the feedback correction sign definite. The actual asymptotic task remains to prove the selected dressed estimates in the physical vertex note. The certificate supplies a concrete way to measure or bound those quantities while preserving the full chain operator and normalization.

The [implemented comparison](dressed-local-vertex-computation.md) uses these identities at $\tan(k/2)=1/2$, $\eta=4/5$, with common support eight. It retains all five-source residual Grams and uses their correlations to improve the paired difference bound. Exact action and contractions are in [balanced_memory_certificate.py](balanced_memory_certificate.py); the existing independent fixed-$q$ memory certificates remain unchanged.
