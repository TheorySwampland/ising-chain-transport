# Rapid current decay does not ensure diffusion under a bounded perturbation

This is an exactly soluble operator-family example, not the prescribed Ising chain. It establishes a limitation of a proposed proof route: even a simple conserved energy vector, Gaussian zero-momentum current decay, a positive finite Green–Kubo integral, and bounded analytic momentum dependence together do not imply the joint resolvent limit needed for diffusion. The perturbation can open a gap in the orthogonal bath on the scale $|k|$, larger than the diffusive frequency scale $k^2$.

## Operator family

Let

$$
\rho(x)=\pi^{-1/2}e^{-x^2},\qquad
\mathcal H=\mathbb C q\oplus L^2(\mathbb R,\rho(x)\,dx;\mathbb C^2),
\qquad \|q\|=1.
$$

In the bath let $j(x)=(1,0)^\mathsf T$, so $\|j\|=1$, and define

$$
K_k=x\sigma_z+k\sigma_x,\qquad
L_k=\begin{pmatrix}0&k\langle j,\cdot\rangle\\kj&K_k\end{pmatrix}.
\tag{1}
$$

The common domain is the multiplication-operator domain of $x$. The difference $L_k-L_0=kV$ is bounded, selfadjoint, and analytic, with

$$
V=\begin{pmatrix}0&\langle j,\cdot\rangle\\j&\sigma_x\end{pmatrix},\qquad \|V\|=\sqrt2.
$$

For the norm, restrict to the span of $q$, the constant first-component function $j$, and the constant second-component function. The matrix there is the three-vertex path adjacency matrix, with norm $\sqrt2$. On its orthogonal complement $V=\sigma_x$, with norm one. Thus selfadjointness of every $L_k$ follows from bounded perturbation of $L_0$.

The kernel of $L_0$ is precisely $\mathbb Cq$: multiplication by $x$ has no square-integrable zero eigenvector for this nonatomic measure. Moreover $L_kq=kj$, exactly the order-$k$ conservation-mode coupling entering a memory reduction.

Let $R_x$ reflect $x\mapsto-x$. The involution $\Gamma=(-1)\oplus(R_x\sigma_z)$ anticommutes with $L_k$. The involution $\mathcal R=(-1)\oplus\sigma_z$ conjugates $L_k$ to $L_{-k}$. Consequently the energy autocorrelation

$$
f_k(t)=\langle q,e^{itL_k}q\rangle
$$

is real and even in both time and momentum, and is the characteristic function of a symmetric probability measure. Thus the example preserves the spectral positivity and symmetry used in the [exact Ising reduction](memory-kernel.md).

## Zero momentum current

The projected current correlation at $k=0$ is

$$
c_0(t)=\langle j,e^{itK_0}j\rangle
=\int_{\mathbb R}\rho(x)e^{ixt}\,dx
=e^{-t^2/4}.
\tag{2}
$$

It has Gaussian decay, and every polynomially time-weighted absolute integral is finite. The Green–Kubo value in this normalization is

$$
D_{\mathrm{GK}}=\int_0^\infty c_0(t)\,dt=\sqrt\pi>0.
\tag{3}
$$

This is stronger temporal decay than any fixed polynomial mixing estimate at zero momentum. The current's zero-frequency spectral density is also smooth and strictly positive.

## Joint resolvent

For $z>0$, let $a=\sqrt{z^2+k^2}$. Since $K_k^2=(x^2+k^2)I$,

$$
\begin{aligned}
M(k,z)
&=\langle j,(z-iK_k)^{-1}j\rangle\\
&=\int_{\mathbb R}\rho(x)\frac{z+ix}{z^2+x^2+k^2}\,dx\\
&=\sqrt\pi\frac z a e^{a^2}\operatorname{erfc}(a).
\end{aligned}
\tag{4}
$$

The last integral can be derived without a transform formula: write $(x^2+a^2)^{-1}=\int_0^\infty e^{-u(x^2+a^2)}\,du$, integrate the Gaussian in $x$, then substitute $v=\sqrt{1+u}$. The odd numerator term vanishes.

The exact energy Schur complement is

$$
\int_0^\infty e^{-zt}f_k(t)\,dt
=\frac1{z+k^2M(k,z)}.
\tag{5}
$$

At $k=0$, (4) gives $M(0,z)=\sqrt\pi e^{z^2}\operatorname{erfc}(z)\to\sqrt\pi$. On the diffusive path $z=k^2s$, for fixed $s>0$, it instead gives

$$
M(k,k^2s)
=\sqrt\pi\frac{|k|s}{\sqrt{1+k^2s^2}}
e^{k^2+k^4s^2}\operatorname{erfc}\!\left(|k|\sqrt{1+k^2s^2}\right)
\longrightarrow0.
\tag{6}
$$

Therefore $k^2\int_0^\infty e^{-k^2st}f_k(t)\,dt\to1/s$, corresponding to an unrelaxed scaling limit rather than diffusion with $D_{\mathrm{GK}}$.

## Persisting bound state

The failure is also visible directly in the spectrum, without relying on a Laplace-to-time argument. For $k\ne0$, $K_k$ is invertible and

$$
\psi_k=q-kK_k^{-1}j
$$

is a zero eigenvector of $L_k$, since $\langle j,K_k^{-1}j\rangle=\int x\rho(x)/(x^2+k^2)\,dx=0$. Its squared norm and energy spectral weight are

$$
\|\psi_k\|^2
=1+\sqrt\pi|k|e^{k^2}\operatorname{erfc}(|k|),
\qquad
w_k=\frac1{1+\sqrt\pi|k|e^{k^2}\operatorname{erfc}(|k|)}.
\tag{7}
$$

As $w_k\to1$, spectral positivity gives the uniform-in-time estimate

$$
\sup_{t\in\mathbb R}|f_k(t)-1|\le2(1-w_k)=O(|k|).
\tag{8}
$$

In particular $f_k(t/k^2)\to1$ at every time. The orthogonal bath spectrum has a gap $(-|k|,|k|)$ for $k\ne0$; the simple energy mode survives inside that gap. A bounded perturbation small in norm can therefore cause a singular change on the much smaller frequency window relevant to diffusion.

## Multitime failure

The same example isolates the missing mixing property more sharply. Let $U_0(t)=e^{itK_0}$ and $V_{\mathrm b}=\sigma_x$ be the bath perturbation. The first inserted correlation vanishes because $V_{\mathrm b}$ swaps components. The second is

$$
\begin{aligned}
&\langle j,U_0(t_0)V_{\mathrm b}U_0(t_1)V_{\mathrm b}U_0(t_2)j\rangle\\
&\hspace{2em}=\int\rho(x)e^{ix(t_0-t_1+t_2)}\,dx
=\exp\!\left[-\frac{(t_0-t_1+t_2)^2}{4}\right].
\end{aligned}
\tag{9}
$$

It is positive and remains one on the unbounded ridge $t_1=t_0+t_2$. Its integral over the positive time orthant diverges. In contrast, the uninserted current correlation has Gaussian decay in its sole time argument. A perturbation can therefore undo phase mixing without being large in operator norm.

Equivalently, the coefficient of $k^2$ in the bath resolvent expansion at fixed $z>0$ is

$$
-\langle j,R_0(z)V_{\mathrm b}R_0(z)V_{\mathrm b}R_0(z)j\rangle
=-z\int\frac{\rho(x)}{(z^2+x^2)^2}\,dx
\sim-\frac{\sqrt\pi}{2z^2},
\tag{10}
$$

where $R_0(z)=(z-iK_0)^{-1}$. The perturbative series is not uniform as frequency approaches zero. This provides an explicit reason to seek bounds on correlations with bath insertions, rather than improving only the scalar current autocorrelation. The [transport-criterion note](transport-criterion-literature.md) states such a sufficient multitime condition.

## Consequence for the Ising route

The construction disproves an abstract implication, not the Ising proposition. It is not asserted to be a quasilocal spin-chain derivation, and its perturbation does not have every algebraic feature of the Ising boundary operator. Its role is to show why a proof based solely on $k=0$ scalar current estimates and $\|L_k-L_0\|=O(|k|)$ would be invalid, even if the scalar decay estimate were Gaussian.

A successful Ising proof must also control how the orthogonal bath spectrum responds to the momentum perturbation. Uniform projected spectral estimates, an appropriate weak-coupling theorem with its bath hypotheses proved, or a multiscale treatment of slow composite-energy modes could do this. The [slow-sector construction](slow-sector.md) and [resonance analysis](resonance-criterion.md) investigate which such hypotheses are compatible with the actual chain.
