# Sharpness of the second vertex condition

Date: 2026-11-15. Status: analytic counterexample to an abstract strengthening. The full two-parameter descendant condition in [the vertex-corrector theorem](vertex-corrector-transfer.md) does not force freezing at every pre-diffusive time, or tightness on the diffusive spectral scale. The $7/4$ exponent is sharp under those hypotheses. This family is not the fixed Ising chain.

## Result

The construction has a unit conservation vector $q$, a Gaussian zero-momentum source, and

$$
L_k=L_0+kV,\qquad V=V^*,\qquad\|V\|\le3/2,\qquad L_kq=ku.
$$

For the canonical source corrector $a_\eta$, it satisfies, uniformly for every $\eta,\rho>0$,

$$
\eta\|a_\eta\|^2+\eta^{-1}\|u-iL_0a_\eta\|^2\le\sqrt\pi,
\qquad
\boxed{\eta\,m_{Va_\eta}(\rho)\le\sqrt\pi/2.}
\tag{1}
$$

Nevertheless, along $k_n=2^{-n}$,

$$
\boxed{
\langle q,e^{itL_{k_n}/k_n^{7/4}}q\rangle
\longrightarrow\cos(\sqrt{c_*}\,t),
\quad
c_*:=\frac2{\sqrt\pi}\left(\arctan2-\frac\pi4\right)>0.
}
\tag{2}
$$

A doubled version below is exactly even in momentum and has the same conclusion with $c_*$ replaced by $c_*/2$. In either version, all energy spectral mass escapes every fixed window on the $k^2$ scale. Thus the second-source condition itself, rather than only its proof by two integrations, permits a genuine $k^{-7/4}$ onset.

## Operator family

Let $d\mu(x)=\rho(x)dx=\pi^{-1/2}e^{-x^2}dx$, and put $\rho_0=\pi^{-1/2}$. For $n\ge2$, define

$$
y_n=2^{-n},\qquad x_n=y_n^{3/2},\qquad
I_n=[x_n,2x_n),\qquad A=\bigcup_{n\ge2}(I_n\cup-I_n).
$$

These annuli are disjoint because $x_n/x_{n+1}=2^{3/2}>2$. Use a source bath $\mathcal H_s=L^2(\mathbb R,\mu)$ and a target bath $\mathcal H_t=L^2(A,\mu)$. On $x\in\pm I_n$, write $r=|x|$, $\sigma=\operatorname{sgn}(x)$, and $y=y_n$, and define

$$
(Yf)(x)=\sigma y f(x),\qquad
(Jf)(x)=\sigma\sqrt y\,f(x),\qquad
(Df)(x)=\sigma\left(-1+\frac{y^2}{r}\right)f(x).
$$

Here $J:\mathcal H_s\to\mathcal H_t$ restricts the source function to $A$; $J^*$ extends the corresponding multiplier by zero. Since $y\le1/4$ and $r\in[y^{3/2},2y^{3/2}]$,

$$
\|J\|\le1/2,\qquad \|D\|\le1.
$$

On $\mathbb Cq\oplus\mathcal H_s\oplus\mathcal H_t$, take $u=1$ in the source bath and set

$$
L_0=
\begin{pmatrix}0&0&0\\0&M_x&0\\0&0&Y\end{pmatrix},
\qquad
V=
\begin{pmatrix}0&\langle u,\cdot\rangle&0\\u&0&J^*\\0&J&D\end{pmatrix}.
\tag{3}
$$

For a vector $(\alpha,f,g)$, the absolute perturbation quadratic form is at most

$$
2|\alpha|\|f\|+\|f\|\|g\|+\|g\|^2
\le|\alpha|^2+\tfrac32\|f\|^2+\tfrac32\|g\|^2.
$$

Thus $\|V\|\le3/2$. The family $L_k=L_0+kV$ is self-adjoint on the fixed domain $\mathbb Cq\oplus D(M_x)\oplus\mathcal H_t$ and is analytic with bounded derivative. Its unperturbed kernel is precisely $\mathbb Cq$: none of the target frequencies $\pm y_n$ is zero, despite their accumulation at zero.

After removing $q$, the positive-$x$ bath fiber on $I_n$ is

$$
M_k(r,y)=
\begin{pmatrix}
r&k\sqrt y\\
k\sqrt y&y-k+ky^2/r
\end{pmatrix}.
\tag{4}
$$

The negative-$x$ fiber is exactly $-M_k(r,y)$. Outside $A$, the source bath is still multiplication by $x$. Spectral reflection on both baths, with a minus sign on each bath and with $q$ fixed, anticommutes with $L_k$. The energy spectral measure is therefore symmetric and normalized to mass one.

## Both corrector hypotheses hold

The zero-momentum source sees only $M_x$, so

$$
\langle u,e^{itL_0}u\rangle=e^{-t^2/4},
\qquad m_u(\eta)\le\sqrt\pi,
\qquad m_u(\eta)\to\sqrt\pi.
$$

The canonical first corrector has only a source component,

$$
a_\eta=(0,-ix/(\eta^2+x^2),0).
$$

Its first-level objective equals $m_u(\eta)$, as in the preceding Gaussian example. Oddness gives $\langle u,a_\eta\rangle=0$. Consequently the full descendant is

$$
Va_\eta=(0,0,Ja_\eta),
$$

with no hidden energy component. Its Abel cost is exactly

$$
m_{Va_\eta}(\rho)
=\sum_n\int_{\pm I_n}
\frac{\rho y_n}{\rho^2+y_n^2}|a_\eta(x)|^2\,d\mu(x)
\le\frac12\|a_\eta\|^2.
$$

Multiplication by $\eta$ proves (1), for every pair of positive parameters. Equivalently, the weighted spectral-window estimate is immediate:

$$
\eta\|\mathbf1_{[-\rho,\rho]}(L_0)Va_\eta\|^2
\le\eta\rho\|a_\eta\|^2\le\sqrt\pi\rho.
\tag{5}
$$

The canonical second corrector $-iL_0(\rho^2+L_0^2)^{-1}Va_\eta$ therefore realizes the required objective bound. For $s=|k|$, the full normalized perturbation is $W_k=\operatorname{sgn}(k)V$, so the same estimate also holds for every full descendant $W_ka_\eta$, uniformly in $k$. The initial source has no zero-frequency atom.

## Resonant band

A useful exact identity for (4) is

$$
\det M_k(r,y)=(y-k)(r+ky).
\tag{6}
$$

At $k=k_n=y_n$, write $r=tk_n^{3/2}$ with $1\le t<2$. The resonant fiber becomes

$$
M_{k_n}=k_n^{3/2}
\begin{pmatrix}t&1\\1&1/t\end{pmatrix}.
$$

It has a zero eigenvalue with source projection $1/(1+t^2)$ and a nonzero eigenvalue of magnitude $k_n^{3/2}(t+1/t)\ge2k_n^{3/2}$. The zero-band source mass is

$$
w_n=2\rho_0k_n^{3/2}\int_1^2
\frac{e^{-k_n^3t^2}}{1+t^2}\,dt,
$$

so

$$
\boxed{
0\le c_* -\frac{w_n}{k_n^{3/2}}
\le2\rho_0k_n^3.
}
\tag{7}
$$

The energy vector couples to this band with strength $k_n\sqrt{w_n}$, of order $k_n^{7/4}$. The response of the rest of the bath must still be bounded; the existence of this band alone would not prove (2).

## Complement estimate

Let $m_k(\eta)$ be the bath source response, with the energy vector removed. The mirror fibers make it real and nonnegative. For $k=k_n\le1/16$, we prove

$$
\boxed{
m_k(\eta)=\frac{w_n}{\eta}+r_n(\eta),
\quad
0\le r_n(\eta)
\le16\sqrt\pi+\frac{\rho_0}{2}\eta k^{-3/2}
+128\rho_0\eta k^{1/2}.
}
\tag{8}
$$

The bound includes every other annulus and the free Gaussian source outside $A$.

For a larger annulus, $y\ge2k$, the lower-right entry $D_k$ of (4) obeys $D_k\ge y/2$. Also $r\le y$ and

$$
\frac{k^2y}{rD_k}\le\frac{2k^2}{y^{3/2}}\le\frac14.
$$

The matrix is consequently at least one half its diagonal part, and hence $M_k\ge(r/4)I$. Its source Abel response is at most $16\eta/(\eta^2+r^2)$.

For a smaller annulus, $y\le k/2$, one has $-k\le D_k\le-k/4$. The two eigenvalues satisfy $\lambda_+\ge r$ and $\lambda_-\le-k/4$. The source weight of the negative eigenvalue is at most

$$
\frac{k^2y}{(r-\lambda_-)^2}\le16y.
$$

Its source response is therefore bounded by

$$
\frac\eta{\eta^2+r^2}+\frac{256y\eta}{k^2}.
$$

The first terms from these two cases, together with the free source outside $A$, are bounded by $16m_u(\eta)\le16\sqrt\pi$. For the extra smaller-annulus term,

$$
\sum_{j>n}y_j\mu(\pm I_j)
\le\frac{2\rho_0k^{5/2}}{2^{5/2}-1},
$$

giving at most $128\rho_0\eta k^{1/2}$. Finally, the nonzero eigenvalue on the resonant annulus contributes at most

$$
\frac\eta{4k^3}\mu(\pm I_n)
\le\frac{\rho_0}{2}\eta k^{-3/2}.
$$

This proves (8). There is no claimed gap on the entire complementary bath: the free source still has frequencies arbitrarily close to zero. Its bounded Abel response, rather than a false gap assumption, is used above.

## Scaled resolvent and spectral mass

Set $s_n=k_n^{7/4}$. The energy Schur complement gives

$$
s_n\langle q,(s_nz-iL_{k_n})^{-1}q\rangle
=\frac1{z+(w_n/k_n^{3/2})/z+\theta_n(z)},
$$

where (8) implies

$$
0\le\theta_n(z)
\le16\sqrt\pi k_n^{1/4}
+\frac{\rho_0}{2}k_n^{1/2}z
+128\rho_0k_n^{5/2}z.
\tag{9}
$$

Thus the scaled resolvent tends to $z/(z^2+c_*)$, uniformly on compact positive $z$ intervals. An explicit error bound is

$$
\frac{2\rho_0k_n^3}{z^3}
+\frac{16\sqrt\pi k_n^{1/4}}{z^2}
+\frac{\rho_0k_n^{1/2}}{2z}
+\frac{128\rho_0k_n^{5/2}}z.
\tag{10}
$$

Let $\nu_n$ be the probability spectral measure of $L_{k_n}/s_n$ in $q$, and let its positive resolvent be $G_n(z)$. Symmetry gives

$$
1-zG_n(z)=\int\frac{\omega^2}{z^2+\omega^2}\,d\nu_n(\omega),
$$

and hence, for $R\ge z$,

$$
\nu_n(|\omega|>R)
\le(1+z^2/R^2)[1-zG_n(z)].
$$

The limiting bracket is $c_* /(z^2+c_*)$, which tends to zero as $z\to\infty$. This proves tightness. Every weak subsequential limit has transform $z/(z^2+c_*)$, so uniqueness identifies it as

$$
\nu_\infty=\tfrac12\delta_{\sqrt{c_*}}+\tfrac12\delta_{-\sqrt{c_*}}.
$$

The characteristic functions converge uniformly on compact time intervals, proving (2) with full limiting mass one. No inference from a diverging rescaled second moment is used.

Since $\nu_\infty$ has no mass at zero and $k_n^2/s_n=k_n^{1/4}\to0$, the original energy spectral measure $\mu_n$ satisfies

$$
\boxed{\mu_n([-Rk_n^2,Rk_n^2])\longrightarrow0
\quad\text{for every fixed }R<\infty.}
\tag{11}
$$

Thus the second-source hypothesis does not even force diffusive-scale tightness.

## Even momentum variant

Take two copies of the constructed bath, with generators $K_k$ and $K_{-k}$, normalized source $(u,u)/\sqrt2$, and energy coupling $k$. The unitary that fixes $q$ and applies minus the bath swap conjugates the full generator at $k$ to that at $-k$. The energy response is exactly even in momentum. Both corrector bounds (1) remain unchanged, since the descendant costs average the two identical zero-momentum costs.

It remains to check that the minus copy does not add another leading response at positive $k_n$. On a positive annulus its lower-right entry is

$$
D_{-k}=y+k-ky^2/r\ge y+k/2.
$$

When $y\ge64k^2$, the squared off-diagonal/diagonal ratio is at most $2k/\sqrt y\le1/4$, so $M_{-k}\ge(r/2)I$. All remaining annuli have total source mass at most

$$
C_-k^3,\qquad
C_-:=\frac{1024\rho_0}{1-2^{-3/2}}.
$$

Using the resolvent bound $1/\eta$ on those annuli and the Gaussian bound on the rest yields

$$
m_{-k}(\eta)\le4\sqrt\pi+C_-k^3/\eta.
\tag{12}
$$

At $\eta=k^{7/4}z$, its contribution to the scaled energy denominator is $O(k^{1/4})+O(k^{3/2}/z)$ and vanishes. The plus zero-band source weight is halved by normalization. Therefore the doubled energy correlation tends to

$$
\boxed{\cos(\sqrt{c_*/2}\,t)
\quad\text{on the }k_n^{-7/4}\text{ time scale}.}
\tag{13}
$$

The tightness proof above applies with $c_*/2$, and the diffusive-scale mass escape persists. No momentum symmetry loophole is needed for the counterexample.

## Mechanism and scope

The first vertex maps the singular source corrector into higher target frequencies with amplitude $\sqrt y$. This is exactly enough to satisfy the full weighted spectral-window condition for that descendant. The same perturbation also acts diagonally inside the target channel, shifting its frequency by order $k$. That action is invisible to the first descendant's zero-momentum cost and creates the resonant band when $y=k$.

The constructed source scale $x=y^{3/2}$ then gives band weight $O(k^{3/2})$ and energy coupling $k\sqrt{O(k^{3/2})}=O(k^{7/4})$. The comparison estimates show that the rest of the bath cannot remove this leading transfer.

Consequently the $7/4$ theorem is sharp for its full two-parameter assumptions, not merely for the two-Duhamel proof technique. Stronger control must constrain the subsequent action inside the reached source channel, or use additional structure of the actual spin-chain generator. No statement here contradicts the fixed-model diffusion proposition, and no general hierarchy is invoked as a substitute for the explicit counterexample.

All estimates are analytic. No quadrature, finite-size fitting, or unproved independent-packet dynamics enters the conclusion.
