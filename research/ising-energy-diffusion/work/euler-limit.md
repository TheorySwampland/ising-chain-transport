# Exact Euler-scale reduction

The common momentum Hilbert space gives an unconditional Euler-scale limit for the specified chain. Its energy profile is the spectral measure of a bounded operator acting on the full invariant subspace. The variance of that velocity measure is exactly the invariant-current norm divided by susceptibility. This identifies the ballistic contribution without classifying conserved vectors, but the effective operator remains unknown because the full invariant subspace is unknown.

## General bounded-perturbation statement

Let $L_0$ be self-adjoint, let $P_0=\mathbf1_{\{0\}}(L_0)$, and suppose

$$
L_k=L_0+kV_k,\qquad V_k=V_k^*,\qquad V_k\longrightarrow V
\quad\text{in operator norm}.
$$

Define the bounded self-adjoint operator

$$
A=P_0VP_0\big|_{P_0\mathcal H}.
$$

Then for every $p\in P_0\mathcal H$,

$$
\boxed{
e^{isL_k/k}p\longrightarrow e^{isA}p
\quad(k\to0),
}
\tag{1}
$$

strongly, uniformly for $s$ in compact intervals. No isolation or spectral gap at the zero eigenvalue of $L_0$ is required. The statement concerns initial vectors in $P_0\mathcal H$; it does not assert convergence of the unitary group on the whole Hilbert space.

### Resolvent proof

For real $z>0$, spectral dominated convergence gives

$$
R_k^{(0)}(z):=(z-iL_0/k)^{-1}
\longrightarrow z^{-1}P_0
\quad\text{strongly},
\qquad \|R_k^{(0)}(z)\|\le z^{-1}.
$$

Fix $B>\sup_{|k|<k_0}\|V_k\|$. When $z>B$, the uniformly convergent Neumann expansion implies

$$
\begin{aligned}
(z-iL_k/k)^{-1}
&=\sum_{n\ge0}(iR_k^{(0)}(z)V_k)^nR_k^{(0)}(z)\\
&\longrightarrow
P_0(z-iA)^{-1}P_0
\quad\text{strongly}.
\end{aligned}
\tag{2}
$$

For a unit $p\in P_0\mathcal H$, let $\mu_k$ be its spectral measure for $L_k/k$. Since $(L_k/k)p=V_kp$,

$$
\int v^2\,d\mu_k(v)=\|V_kp\|^2\le B^2.
\tag{3}
$$

The measures are uniformly tight. Every weak subsequential limit has, by (2), the same Cauchy transform as the spectral measure of $A$ in $p$ for every real $z>B$. Both transforms are analytic on $\operatorname{Re}z>0$; the identity theorem and uniqueness of the Cauchy transform identify the limit. Thus $\mu_k$ converges weakly to that probability measure.

This argument applies to every vector in $P_0\mathcal H$. Polarization gives convergence of the compressed unitary matrix elements. For fixed $s$, take the test vector $e^{isA}p\in P_0\mathcal H$. Equality of norms then gives strong convergence in (1). Finally,

$$
\|e^{isL_k/k}p-e^{itL_k/k}p\|
\le |s-t|\,\|V_kp\|
$$

provides uniform equicontinuity, yielding compact-uniform convergence. This completes the proof without a mixing hypothesis.

## Application to the Ising energy vector

Use the [common anchored-word generators](memory-kernel.md) and

$$
p=\frac q{\sqrt\chi},\qquad
q=ZZ+gX+hZ,\qquad L_0q=0.
$$

Their exact momentum dependence gives

$$
\|L_k-L_0\|=4|\sin(k/2)|,
\qquad V=\partial_kL_k|_{k=0},\qquad \|V\|=2.
$$

Consequently $\|A\|\le2$. Let $\nu$ be the spectral measure of $A$ in $p$. It is a probability measure supported on $[-2,2]$. The prescribed symmetric density and $q$ differ in their correlation by a uniform $O(k^2)$ gauge term, so (1) proves

$$
\boxed{
\lim_{\varepsilon\downarrow0}
\frac{S(\varepsilon\kappa,t/\varepsilon)}\chi
=\int_{-2}^{2}e^{i\kappa tv}\,d\nu(v)
}
\tag{4}
$$

for every fixed real $\kappa,t$. Conservation gives the case $\kappa=0$. Reality and time-evenness of the energy correlation imply that $\nu$ is symmetric.

The exact source identity $L_kq=2ig(e^{-ik}-1)u$, $u=|ZY\rangle$, gives

$$
Vp=\frac{2g}{\sqrt\chi}u.
$$

Write $J=g(YZ-ZY)$ for the symmetric physical current and let

$$
w_0=\frac{\|P_0J\|^2}{2g^2},\qquad
W_0=\frac{\|P_0J\|^2}{\chi}.
$$

The current-gauge identity $-2gu-J=\delta_0(gX+hZ)/2$ implies $2gP_0u=-P_0J$. Therefore

$$
\boxed{
\int v\,d\nu(v)=0,\qquad
\int v^2\,d\nu(v)=\|Ap\|^2
=W_0=\frac{2g^2}{\chi}w_0.
}
\tag{5}
$$

In particular,

$$
\boxed{\nu=\delta_0\quad\Longleftrightarrow\quad w_0=0.}
\tag{6}
$$

The prelimit second moments in (3) need not converge under weak convergence; small masses at large rescaled frequencies can retain a second-moment contribution. Equation (5) is computed from the effective operator $A$, not by interchanging that unbounded moment with the limit.

Thus zero invariant-current weight is equivalent to a trivial energy Euler profile. It is not equivalent to diffusion: slower scales still need separate analysis. The [projected tensor corrector](tensor-current-atom-symmetry.md) gives $\int v^2d\nu(v)<0.275332343967$, but does not force this variance to vanish.

## Quantitative mass escaping the diffusive scale

Since $|v|\le2$, (5) gives

$$
\nu(\mathbb R\setminus\{0\})
\ge\frac{W_0}{4}=\frac{g^2w_0}{2\chi}.
\tag{7}
$$

Let $\widetilde\mu_k$ be the energy spectral measure rescaled by $d(k)=4\sin^2(k/2)$, rather than by $k$. For every fixed finite cutoff $R$ and every $a>0$, the event $|\omega|>a|k|$ is contained in $|\omega|>Rd(k)$ at sufficiently small $k$. Euler weak convergence and the open-set inequality therefore imply

$$
\liminf_{k\to0}\widetilde\mu_k(|v|>R)
\ge\nu(|v|>a).
$$

Letting $a\downarrow0$ shows that every vague diffusive-scale limit has total mass at most $\nu(\{0\})$, hence at most $1-g^2w_0/(2\chi)$. A nonzero current atom forces a definite amount of energy spectral mass out of the diffusive window. The requested Cauchy scaling law has total mass one, so this also proves its necessary zero-atom condition.

### Finite-parameter memory bound

There is a directly usable inequality before taking any limit. Let $M=M_q(k,\eta)$ be the fixed-density memory, $d=4\sin^2(k/2)>0$, and

$$
\theta=\frac{g^2w_0}{2\chi}.
$$

Set $v=P_0u$, so $\|v\|^2=w_0/2$. The momentum perturbation has norm $2\sqrt d$, and its energy projection must be retained:

$$
\begin{aligned}
\|QL_kv\|^2
&=\|(L_k-L_0)v\|^2
-\chi^{-1}|\langle q,(L_k-L_0)v\rangle|^2\\
&\le4d\,\|v\|^2(1-\theta).
\end{aligned}
\tag{8}
$$

The subtracted term is exactly $4g^2d\|v\|^4/\chi$, using $L_kq=2ig(e^{-ik}-1)u$. Optimizing the memory dual functional on the one-dimensional trial space spanned by $v$ yields

$$
\boxed{
M_q(k,\eta)\ge
\frac{4\theta\eta}{\eta^2+4d(1-\theta)}.
}
\tag{9}
$$

Equivalently, any certified upper bound $M_q(k,\eta)\le U$ gives

$$
\boxed{
w_0\le\frac\chi{2g^2}
\frac{U(\eta^2+4d)}{\eta+dU}.
}
\tag{10}
$$

The right side is increasing in $U$. At $\eta=dz$, the same statement is

$$
w_0\le\frac\chi{2g^2}
\frac{U(dz^2+4)}{z+U}.
$$

If the target common memory limit $M_q(k,dz)\to D$ held, taking $k\to0$ and then $z\to\infty$ would force $w_0=0$. This is a shorter variational proof of necessity than the earlier weak-evolution argument, and it adds a finite-parameter inequality. The present small-$z$ memory intervals do not improve the existing direct zero-momentum atom bound.

More generally, bounded memory along any intermediate-frequency path with $\eta\to0$ and $d/\eta\to0$ suffices for zero atom by (10). Such an all-scale boundedness estimate is not established here. Neither (4) nor (10) identifies a finite positive diffusion coefficient.
