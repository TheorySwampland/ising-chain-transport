# Odd invariant weight and the fixed algebra

Date: 2026-11-15. This note separates two notions of invariance and gives a quantitative bridge between them for the actual output sources. Reality, reflection, the product trace, and locality do not by themselves remove the odd invariant sector. Two explicit real spin Hamiltonians demonstrate the obstruction. A source-specific rate for ordinary local time averages would suffice, but that rate is not established for the fixed mixed-field chain.

## Result

For the actual sources

$$
q_1=X_0Y_2+Y_0X_2,\qquad
q_2=X_0Z_1Y_2+Y_0Z_1X_2,
\qquad Ve_i=q_i/\sqrt2,
$$

let $F_{\rm loc}(T)$ be the ordinary tracial Gram matrix of their local time averages and let $F_\chi(T)$ be the susceptibility Gram matrix of the same averages. Product trace and finite-range dynamics imply that, for every $N>0$, there is a constant $C_N$ such that

$$
\boxed{
F_\chi(T)\preceq C_NT F_{\rm loc}(T)+C_NT^{-N}I_2,
\qquad T\ge1.}
\tag{1}
$$

Consequently,

$$
T\|F_{\rm loc}(T)\|\longrightarrow0
\quad\Longrightarrow\quad P_{0,\chi}V=0.
\tag{2}
$$

More quantitatively, $F_{\rm loc}(T)=O(T^{-1-\gamma})$ gives the full susceptibility spectral-window bound

$$
V^\dagger\mathbf1_{[-r,r]}(L_\chi)V=O(r^\gamma).
\tag{3}
$$

The implication uses a quantitative local rate. Ordinary local mean ergodicity $F_{\rm loc}(T)\to0$ alone is insufficient, even in the reflection-even, odd-$Y$ sector of a real nearest-neighbor spin Hamiltonian.

The same actual words $q_1,q_2$ have

$$
V^\dagger P_{0,\chi}V=\tfrac14 I_2
$$

for the real classical Ising Hamiltonian $H_{\rm cl}=\sum_xZ_xZ_{x+1}$ at the product trace. This is a countermodel to a conclusion based only on those static and algebraic assumptions, not a claim about the specified nonzero fields.

## Two different Hilbert spaces

Write $\omega$ for the infinite product trace. The ordinary tracial GNS norm is

$$
\|A\|_{\rm loc}^2=\omega(A^\dagger A).
$$

For centered local operators, the susceptibility norm is

$$
\|[A]\|_\chi^2
=\sum_{x\in\mathbb Z}\omega(A^\dagger\tau_x A).
\tag{4}
$$

The latter identifies translations and spatial differences. Its completion describes densities of extensive pseudolocal charges, rather than bounded elements of the thermodynamic observable algebra. This interpretation is precise in Doyon's Theorem 5.7, which identifies susceptibility-Hilbert vectors with pseudolocal charge functionals under clustering. It is not an identification with bounded invariant observables in the ordinary GNS representation. [Doyon, *Thermalization and pseudolocality in extended quantum systems*, Theorem 5.7](https://arxiv.org/html/1512.03713v3#S5.SS2).

There is no continuous passage from the first completion to the second. For any unit vector $z\in\mathbb C^2$, put $a=Vz$ and

$$
a_M=\frac1{2M+1}\sum_{x=-M}^{M}\tau_xa.
$$

Different translates of these source words are orthogonal in the ordinary product trace. Hence

$$
\|a_M\|_{\rm loc}^2=\frac1{2M+1}\longrightarrow0,
\qquad [a_M]=[a],\qquad \|[a_M]\|_\chi^2=1.
\tag{5}
$$

Thus even on the orbit of the two specified odd sources, the natural identification is not closable from the local norm to the susceptibility norm. Also, the actual energy density has $L_\chi[e]=0$ by continuity, although $L_{\rm loc}e_0$ is a nonzero current difference. The two kernels are different objects.

## What asymptotic commutativity proves

There is a useful conditional fixed-algebra statement, with a definite boundary. Suppose ordinary dynamics satisfies

$$
\|[\alpha_t(A),B]\|_{\rm loc}\longrightarrow0
\tag{6}
$$

for every pair of local bounded operators $A,B$. Then the invariant subspace in the ordinary tracial GNS Hilbert space consists only of scalar multiples of the identity.

Indeed, let $X$ be an invariant GNS vector and approximate it by a local $A$ in the local norm. Since left and right multiplication by $B$ have norm at most $\|B\|_\infty$,

$$
\|[X,B]\|_{\rm loc}
\le2\|B\|_\infty\|X-A\|_{\rm loc}
+\|[\alpha_t(A),B]\|_{\rm loc}.
$$

First let $t\to\infty$, then improve the approximation. Thus $X$ commutes with every local Pauli matrix. Its coefficient along any nonidentity finite Pauli string is zero: conjugate by a one-site Pauli matrix anticommuting with that string. Completeness of finite Pauli strings in the tracial GNS space leaves only the identity.

Ordinary GNS mixing also makes its invariant subspace scalar. Neither statement identifies the susceptibility kernel, because the approximation step in this proof controls the local norm, not (4). Merely requiring $\omega([\alpha_t(A),B])\to0$ is weaker still: the trace makes this expectation exactly zero at every time.

For a real Hamiltonian, physical complex conjugation $\mathcal K$ reverses the time evolution. Its action therefore commutes with the zero-frequency projection, on either Hilbert space. Reflection does as well. Thus an odd source has an odd invariant projection:

$$
\mathcal K P_0q_i=P_0\mathcal Kq_i=-P_0q_i.
\tag{7}
$$

Equation (7) preserves the odd sector; it does not set it to zero. One would need to prove that the relevant invariant space has no such sector.

Commutativity of fluctuation observables is not a replacement. At the product trace, for fixed centered local $A,B$, the normalized sums $A_n=n^{-1/2}\sum_x\tau_xA$ and $B_n=n^{-1/2}\sum_x\tau_xB$ satisfy $\|[A_n,B_n]\|_{2,n}=O(n^{-1/2})$. The commutator is $n^{-1}$ times a translated sum of a fixed, trace-zero local density, whose variance is $O(n)$. Thus their commutators already disappear in this norm for static reasons, whether or not any fluctuation coordinate is conserved.

## Exact invariant projection for the actual source words

Consider

$$
H_{\rm cl}=\sum_x Z_xZ_{x+1}.
\tag{8}
$$

It is nonzero, finite range, translation invariant, reflection invariant, and real in the spin-$Z$ basis. The product trace is stationary. Define

$$
B=Z_{-1}+2Z_1+Z_3,
\qquad d=X_0X_2-Y_0Y_2,
\qquad \delta=i[H_{\rm cl},\cdot].
$$

Direct commutation gives

$$
\delta q_1=2Bd,\qquad
\delta d=-2Bq_1,\qquad
\delta B=0,
\qquad [B,q_1]=[B,d]=0.
\tag{9}
$$

Hence

$$
\alpha_t(q_1)=\cos(2Bt)q_1+\sin(2Bt)d.
$$

The condition $B=0$ is exactly that $Z_{-1}$ and $Z_3$ are both opposite to $Z_1$. Its projector is

$$
\Pi=\frac{(1-Z_{-1}Z_1)(1-Z_1Z_3)}4
=\frac{1-Z_{-1}Z_1-Z_1Z_3+Z_{-1}Z_3}{4}.
\tag{10}
$$

Since $q_2=Z_1q_1$ and $Z_1$ is invariant,

$$
\boxed{P_0q_1=\Pi q_1,\qquad P_0q_2=\Pi q_2.}
\tag{11}
$$

The time evolution here stays in a finite-dimensional local space, so the same projection formula holds in both Hilbert spaces. Each projected source contains eight distinct Pauli strings with coefficient of magnitude $1/4$, giving norm squared $1/2$. Their cross inner product is zero. Translated cross terms vanish unless the shift is zero, because the two sites carrying $X/Y$ must remain the set $\{0,2\}$. Therefore

$$
\boxed{V^\dagger P_{0,\chi}V=\tfrac14I_2.}
\tag{12}
$$

Both projected operators are reflection even and odd under physical complex conjugation. This exhibits the forbidden inference using the exact output words, the same local spin dimension, and a real nearest-neighbor Hamiltonian. The mechanism is a local resonant subspace. It does not persist by assumption when the prescribed transverse and longitudinal fields are restored.

## Pointwise mixing in the same odd sector

A separate model shows why ordinary source ergodicity does not settle the susceptibility question. Take

$$
H_Y=\sum_x(X_xX_{x+1}+Z_xZ_{x+1}).
\tag{13}
$$

This Hamiltonian is also real and reflection invariant. Its conserved total $Y$ spin has density $Y_0$, which is reflection even and odd under complex conjugation. Rotation by $\pi/2$ about $X$ maps it to the density $Z_0$ of the standard $XX+YY$ chain.

In this Pauli normalization the Jordan–Wigner one-particle hopping has amplitude two, dispersion $4\cos p$, and propagator of magnitude $|J_x(4t)|$. Wick's rule in the product trace gives

$$
\omega(Y_x(t)Y_0)=|J_x(4t)|^2\longrightarrow0
\quad\text{for every fixed }x,
$$

$$
\sum_x\omega(Y_x(t)Y_0)=1
\quad\text{for every }t.
\tag{14}
$$

The last equality is one-particle unitarity. For normalization, the fermionic identity used here is $4\,\omega[(n_x(t)-1/2)(n_0-1/2)]=|U_{x0}(t)|^2$. These are the longitudinal XY correlation functions obtained by free-fermion diagonalization. [Niemeijer, *Some exact calculations on a chain of spins*, §C](https://doi.org/10.1016/0031-8914(67)90235-2).

The first limit implies that the ordinary GNS time-average norm of $Y_0$ tends to zero, so $P_{0,\rm loc}Y_0=0$. The spatial sum instead says $P_{0,\chi}[Y_0]=[Y_0]$. This is an explicit source-level distinction; no mixing claim for the entire spin GNS algebra is needed. Decay at every fixed separation does not justify exchanging a large-time limit with the infinite spatial sum.

The distinction survives integrable local time correlations. In the same real Hamiltonian (13), define the reflection-even, odd-$Y$ density

$$
a_x=-\frac18\left(
Y_{x-1}+Y_{x+1}
+X_{x-1}Y_xX_{x+1}+Z_{x-1}Y_xZ_{x+1}
\right).
$$

After the same rotation, let $c_x$ be the standard Jordan–Wigner fermion with $n_x=(1-Z_x)/2$, and put $d_x=(c_{x+1}-c_{x-1})/2$. The density is exactly $d_x^\dagger d_x-1/4$. Its total charge has Fourier occupation weight $\sin^2p$ and therefore commutes with the hopping Hamiltonian. Its susceptibility norm is

$$
\|[a]\|_\chi^2
=\frac14\int_{-\pi}^{\pi}\frac{dp}{2\pi}\sin^4p
=\frac3{32}.
$$

Wick's rule gives the local correlation

$$
C_a(t)=\omega(a_0(t)a_0)
=\frac14\left[\frac{J_1(4t)}{4t}\right]^2
=O(t^{-3}).
$$

The bracket is the Fourier transform of $w(E)=\sqrt{16-E^2}/(16\pi)$ on $[-4,4]$. Parseval gives $\int_0^\infty C_a(t)\,dt=1/(12\pi)$. Since its first time moment is also integrable,

$$
\left\|\frac1T\int_0^T\alpha_t(a_0)\,dt\right\|_{\rm loc}^2
=\frac1{6\pi T}+O(T^{-2}),
\qquad
\left\|\left[\frac1T\int_0^T\alpha_t(a_0)\,dt\right]\right\|_\chi^2
=\frac3{32}.
$$

Thus even an integrable local autocorrelation and an $O(T^{-1})$ local time-average Gram bound allow an odd invariant fluctuation. The little-$o(T^{-1})$ requirement in (2) cannot be weakened to $O(T^{-1})$ in a universal implication based only on locality and the product trace. This is a sharpness statement for that implication, not a necessary condition for the particular Ising sources.

## A quantitative bridge for the fixed chain

Return to the prescribed mixed-field chain and let

$$
b_{i,T}=\frac1T\int_0^T\alpha_t(q_i/\sqrt2)\,dt,
\qquad
F_{\rm loc}(T)_{ij}=\omega(b_{i,T}^\dagger b_{j,T}),
$$

$$
F_\chi(T)_{ij}=\sum_x\omega(b_{i,T}^\dagger\tau_x b_{j,T}).
\tag{15}
$$

The second matrix is the Fejér mean-ergodic matrix used in [output-window-criterion.md](output-window-criterion.md). Both definitions retain the two-source matrix and every linear combination of its columns.

For a centered operator $A$ supported on an interval of length $\ell$, the product trace gives the elementary bound

$$
\boxed{\|[A]\|_\chi^2\le(2\ell-1)\|A\|_{\rm loc}^2.}
\tag{16}
$$

Only overlapping translates contribute, and Cauchy–Schwarz bounds each contribution by $\|A\|_{\rm loc}^2$.

Let $\mathbb E_R$ be product-trace conditional expectation onto $[-R,R+2]$. Finite-range Lieb–Robinson locality supplies constants $C,\mu,v>0$ such that, for a source combination $a=Vz$,

$$
\|\alpha_t(a)-\mathbb E_R\alpha_t(a)\|_\infty
\le C\|z\|e^{-\mu(R-v|t|)}
\qquad(R\ge v|t|).
\tag{17}
$$

Such local approximations follow from the commutator bound by averaging unitaries outside the interval; finite range satisfies the required decay hypotheses. [Nachtergaele–Ogata–Sims, *Propagation of correlations in quantum lattice systems*](https://arxiv.org/abs/math-ph/0603064).

Put $b_T=T^{-1}\int_0^T\alpha_t(a)\,dt$ and $b_{T,R}=\mathbb E_Rb_T$. Conditional expectation is contractive in the local norm. The increments $b_{T,r+1}-b_{T,r}$ have interval length $2r+5$ and norm at most $2C\|z\|e^{-\mu(r-vT)}$. Apply (16) to these increments and sum their susceptibility norms. This gives

$$
\|[b_T-b_{T,R}]\|_\chi
\le C'\|z\|\sqrt{R+1}\,e^{-\mu(R-vT)}.
$$

Using (16) once more on $b_{T,R}$,

$$
\|[b_T]\|_\chi
\le\sqrt{4R+5}\,\|b_T\|_{\rm loc}
+C'\|z\|\sqrt{R+1}\,e^{-\mu(R-vT)}.
\tag{18}
$$

Choose $R=vT+O_N(\log T)$ so that the second term is smaller than any desired power of $T$. Squaring and applying the bound to every $z$ proves (1).

Since $F_\chi(T)\to V^\dagger P_{0,\chi}V$, (2) follows. On $|\lambda|\le T^{-1}$, the Fejér filter is at least $c_1=[2\sin(1/2)]^2$, so

$$
V^\dagger\mathbf1_{[-T^{-1},T^{-1}]}(L_\chi)V
\preceq c_1^{-1}F_\chi(T).
$$

Together with (1), this proves (3). For example, a uniformly square-integrable inverse of the ordinary local GNS generator on these two sources would give $F_{\rm loc}(T)=O(T^{-2})$, hence a susceptibility window bound $O(r)$. No such inverse bound is established here. This criterion is sufficient, not necessary; its factor $T$ comes from bounding every overlap inside the locality cone by the same local norm.

Condition (2) is stronger than ordinary spectral continuity at zero. In a scalar direction with a continuous local spectral density $\rho_{\rm loc}(0)>0$, the Fejér approximate identity gives $F_{\rm loc}(T)\sim2\pi\rho_{\rm loc}(0)/T$. Such a source has no ordinary GNS atom, but does not satisfy (2). The rate condition therefore asks for additional suppression of local zero-frequency weight, or one must replace the uniform overlap estimate (16) with a more selective spatial-correlation argument.

## Scope of the available ergodicity theorem

The applicable general result is almost-everywhere ray ergodicity. Ampelogiannis–Doyon's Theorem 2.5 assumes short-range quantum lattice dynamics and a spacetime-stationary, spatially mixing state; the product trace satisfies the state assumptions. It gives mean-square ray ergodicity for almost every velocity, with stronger GNS statements in a KMS state. It does not select the zero-velocity ray or bound the susceptibility-space invariant sector. The paper explicitly separates localized GNS conserved vectors from extensive conserved densities. [Ampelogiannis–Doyon, *Long-time dynamics in quantum spin lattices*, §2.3 and Theorem 2.5](https://link.springer.com/article/10.1007/s00023-023-01304-2).

The missing dynamical input can therefore be stated concretely: prove (2), prove a rate as in (3) through (1), or control the spatial sum of time-averaged source correlations more efficiently than the locality-volume bound. Antiunitary reality does not provide that rate. Static product-state clustering controls equal-time separated supports; locality controls how far those supports can grow. Neither controls the amount of odd invariant spectral weight left inside that region.
