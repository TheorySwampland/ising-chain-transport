# Sharp critical source-transfer scale

Date: 2026-11-15. Status: explicit bounded analytic operator-family example. Gaussian source decay and a finite positive zero-momentum Abel limit do not extend a general freezing estimate beyond times $o(|k|^{-3/2})$. This is not the Ising Hamiltonian and is not a counterexample to its diffusion proposition.

## Result

The family below has a simple conserved vector at $k=0$, a source with Gaussian correlation and no zero-frequency atom, and a bounded perturbation analytic in $k$. Along $k_n=2^{-n}$, its normalized energy resolvent satisfies

$$
\boxed{
k_n^{3/2}\langle q,(k_n^{3/2}z-iL_{k_n})^{-1}q\rangle
\longrightarrow\frac{z}{z^2+c_0},
\qquad c_0=\frac2{\sqrt\pi},\quad z>0.
}
\tag{1}
$$

Its energy correlation consequently obeys

$$
\boxed{
\langle q,e^{itL_{k_n}/k_n^{3/2}}q\rangle
\longrightarrow\cos(\sqrt{c_0}\,t).
}
\tag{2}
$$

The proof also gives a direct spectral-weight estimate and an $O(k_n)$ error on compact scaled-time intervals. No mass-escape assumption or Laplace-inversion regularity is needed.

## Operator family

Let

$$
d\mu(x)=\rho(x)\,dx,
\qquad \rho(x)=\pi^{-1/2}e^{-x^2},
\qquad \rho_0=\rho(0)=\pi^{-1/2},
$$

and take

$$
\mathcal H=\mathbb Cq\oplus L^2(\mathbb R,\mu),
\qquad \|q\|=1,\qquad u(x)=1,\qquad\|u\|=1.
$$

Put $\lambda_j=2^{-j}$ for $j\ge1$. Define the fixed odd bounded function

$$
b(x)=
\begin{cases}
-x/\lambda_j,&\lambda_j\le |x|<2\lambda_j,\quad j\ge1,\\
0,&|x|\ge1\text{ or }x=0.
\end{cases}
$$

Its values at the interval endpoints have no spectral significance. In particular $\|b\|_\infty\le2$. Define

$$
K_k=M_x+kM_b,
\qquad
L_k=
\begin{pmatrix}
0&k\langle u,\cdot\rangle\\
ku&K_k
\end{pmatrix}.
\tag{3}
$$

Every $L_k$ is self-adjoint on the common domain $\mathbb Cq\oplus D(M_x)$, and $L_k-L_0=kV$ with bounded self-adjoint $V$ and $\|V\|\le3$. Thus the family is analytic in operator norm relative to $L_0$. The discontinuities of $b$ as a function of $x$ do not compromise analyticity in $k$.

The kernel of $L_0$ is exactly $\mathbb Cq$. The source $u$ lies in the nonatomic multiplication spectrum, so its zero-frequency atom is zero. Also $L_kq=ku$, with no omitted normalization factor. If $\mathscr Rf(x)=f(-x)$, the involution $\Gamma=1\oplus(-\mathscr R)$ fixes $q$ and anticommutes with $L_k$. Hence its energy spectral measure is symmetric and its energy correlation is real and even in time.

## Source at zero momentum

The source correlation is

$$
\langle u,e^{itK_0}u\rangle
=\int e^{itx}\,d\mu(x)=e^{-t^2/4}.
$$

Its Abel response is

$$
m_0(\eta)=\langle u,(\eta-iK_0)^{-1}u\rangle
=\sqrt\pi e^{\eta^2}\operatorname{erfc}(\eta)
\longrightarrow\sqrt\pi>0.
\tag{4}
$$

The time-integral representation gives $m_0(\eta)\le\sqrt\pi$ for every $\eta>0$. The critical correctors are explicit. With $\delta_0=iM_x$, set

$$
a_\eta(x)=-\frac{ix}{\eta^2+x^2},
\qquad
r_\eta(x)=\frac{\eta^2}{\eta^2+x^2}.
$$

Then $u=\delta_0a_\eta+r_\eta$ and

$$
\eta\|a_\eta\|^2+\eta^{-1}\|r_\eta\|^2=m_0(\eta)\le\sqrt\pi.
\tag{5}
$$

Thus the primitive and residual have precisely the critical bounds $\|a_\eta\|\le\pi^{1/4}\eta^{-1/2}$ and $\|r_\eta\|\le\pi^{1/4}\eta^{1/2}$. The failure below is not caused by a singular or nondecaying zero-momentum source.

## Dyadic zero band and complement estimate

Fix $k=k_n=\lambda_n$, and write

$$
A_n=\{x:k\le|x|<2k\},\qquad
w_n=\mu(A_n),\qquad a_n(x)=x+kb(x).
$$

On $A_n$, the multiplier $a_n$ is exactly zero. On the complementary smaller dyadic bands, $|a_n(x)|\ge k/2$. On the larger bands, $|a_n(x)|\ge|x|/2\ge k$; outside $[-1,1]$, it equals $x$. Therefore

$$
|a_n(x)|\ge k/2\qquad\text{for almost every }x\notin A_n.
$$

The gap alone would only give a bound of order $k^{-2}$. The essential stronger fact uses the small measure of the inner region:

$$
\boxed{
I_n:=\int_{A_n^c}\frac{d\mu(x)}{a_n(x)^2}
\le\frac{12\rho_0}{k}.
}
\tag{6}
$$

Indeed, the region $|x|<k$ has measure at most $2\rho_0k$ and contributes at most $8\rho_0/k$. On $|x|\ge2k$, use $|a_n(x)|\ge|x|/2$ and $\rho(x)\le\rho_0$ to obtain

$$
\int_{|x|\ge2k}\frac{d\mu(x)}{a_n(x)^2}
\le8\rho_0\int_{2k}^\infty x^{-2}\,dx
=\frac{4\rho_0}{k}.
$$

The zero-band mass has the explicit normalization

$$
w_n=2\rho_0\int_k^{2k}e^{-x^2}\,dx,
\qquad
0\le c_0-\frac{w_n}{k}
\le\frac{14\rho_0}{3}k^2,
\quad c_0=2\rho_0.
\tag{7}
$$

The error follows from $1-e^{-x^2}\le x^2$. In particular the resonant source weight is of order $k$, not order one.

## Resolvent limit and remainder

Oddness of $a_n$ and evenness of $\mu$ make the bath resolvent real for positive $\eta$. Equations (6)–(7) give

$$
m_k(\eta)=\langle u,(\eta-iK_k)^{-1}u\rangle
=\frac{w_n}{\eta}+r_n(\eta),
\qquad
0\le r_n(\eta)\le\frac{12\rho_0\eta}{k}.
\tag{8}
$$

The exact Schur complement is

$$
R_q(k,\eta):=\langle q,(\eta-iL_k)^{-1}q\rangle
=\frac1{\eta+k^2m_k(\eta)}.
$$

Put $s_n=k_n^{3/2}$ and $\eta=s_nz$. Then

$$
\boxed{
s_nR_q(k_n,s_nz)
=\frac1{z+(w_n/k_n)/z+\theta_n(z)},
\qquad 0\le\theta_n(z)\le12\rho_0k_nz.
}
\tag{9}
$$

Both denominators in the comparison with $z/(z^2+c_0)$ are at least $z$, so

$$
\left|s_nR_q(k_n,s_nz)-\frac{z}{z^2+c_0}\right|
\le\frac{12\rho_0k_n}{z}
+\frac{14\rho_0k_n^2}{3z^3}.
\tag{10}
$$

This proves (1), uniformly for $z$ in every compact positive interval. A gap-only estimate $I_n=O(k_n^{-2})$ would leave an order-one term in (9) and would not prove the limit.

## Spectral weight and time limit

Here the normalization can also be checked directly in the spectrum. The zero-band bright vector is $e_n=\mathbf1_{A_n}/\sqrt{w_n}$; the orthogonal zero-band vectors are dark and have no $q$ component. The bright coupling to $q$ is $k_n\sqrt{w_n}$, of order $k_n^{3/2}$.

Let $K_c$ be multiplication by $a_n$ on $A_n^c$ and let $u_c=\mathbf1_{A_n^c}$. For all sufficiently large $n$, $k_n\le1/32$ and $k_n\sqrt{w_n}\le k_n/4$. There is a unique positive eigenvalue $\omega_n$ in $(0,k_n\sqrt{w_n}]$, determined by

$$
\omega_n^2[1+k_n^2I_c(\omega_n)]=k_n^2w_n,
\qquad
I_c(\omega)=\int_{A_n^c}\frac{d\mu(x)}{a_n(x)^2-\omega^2}.
\tag{11}
$$

The left side is continuous and strictly increasing in this interval, starts at zero, and reaches at least $k_n^2w_n$ at its upper endpoint. The complement gap makes the corresponding eigenvector normalizable. Symmetry supplies $-\omega_n$.

For $\omega\le k_n/4$, equation (6) implies

$$
I_c(\omega)\le\frac{16\rho_0}{k_n},
\qquad
J_c(\omega):=\int_{A_n^c}\frac{d\mu(x)}{(a_n(x)-\omega)^2}
\le\frac{48\rho_0}{k_n}.
$$

An eigenvector with $q$ coefficient one is

$$
q+\frac{k_n\sqrt{w_n}}{\omega_n}e_n
-k_n(K_c-\omega_n)^{-1}u_c.
$$

Its squared norm is $2+k_n^2[I_c(\omega_n)+J_c(\omega_n)]$. The two eigenvalues have equal $q$ weights, whose total is therefore

$$
\boxed{
W_n=\frac1{1+\frac{k_n^2}{2}[I_c(\omega_n)+J_c(\omega_n)]}
\ge\frac1{1+32\rho_0k_n}.
}
\tag{12}
$$

The $q$ spectral measure is a probability measure, so all remaining spectral weight is at most $32\rho_0k_n$. The dark zero eigenspace has exactly zero $q$ weight. These facts rule out hidden normalization or escaped mass in the limiting cosine.

Equations (7) and (11) also give

$$
0\le\sqrt{c_0}-\frac{\omega_n}{s_n}
\le\sqrt{c_0}\left(8\rho_0k_n+\frac73k_n^2\right).
$$

Writing $F_k(T)=\langle q,e^{iTL_k}q\rangle$, spectral positivity and (12) imply the uniform physical-time estimate

$$
\sup_{T\in\mathbb R}|F_{k_n}(T)-\cos(\omega_nT)|
\le64\rho_0k_n.
$$

Consequently

$$
\left|F_{k_n}(t/s_n)-\cos(\sqrt{c_0}t)\right|
\le64\rho_0k_n
+|t|\sqrt{c_0}\left(8\rho_0k_n+\frac73k_n^2\right),
\tag{13}
$$

which proves (2) uniformly on compact scaled-time intervals.

## Even momentum variant

The same obstruction can preserve evenness in momentum as well as in time. Take two bath copies and define

$$
\widetilde K_k=
\begin{pmatrix}M_x+kM_b&0\\0&M_x-kM_b\end{pmatrix},
\qquad
\widetilde u=\frac1{\sqrt2}(u,u),
\qquad
\widetilde L_k=
\begin{pmatrix}
0&k\langle\widetilde u,\cdot\rangle\\
k\widetilde u&\widetilde K_k
\end{pmatrix}.
\tag{14}
$$

The source still has norm one, the zero-momentum correlation remains $e^{-t^2/4}$, and its Abel limit remains $\sqrt\pi$. If $\mathscr S$ swaps the two bath copies, the unitary $1\oplus(-\mathscr S)$ fixes $q$ and conjugates $\widetilde L_k$ to $\widetilde L_{-k}$. The energy correlation is therefore exactly even in momentum. Time symmetry follows from the same spectral reflection as before, acting in both copies.

At $k=k_n>0$, only the plus copy has a flat band. Its source weight is $w_n/2$. The minus multiplier satisfies $|x-k_nb(x)|\ge k_n$ almost everywhere on $|x|<k_n$ and $|x-k_nb(x)|\ge|x|$ everywhere. The point $x=0$ has zero measure. Hence

$$
\int\frac{d\mu(x)}{[x-k_nb(x)]^2}\le\frac{4\rho_0}{k_n}.
$$

Together with (6), the source-weighted inverse-square integral over the combined nonzero bath is at most $8\rho_0/k_n$. The bath response is the average of the two copies, so

$$
\widetilde m_{k_n}(\eta)=\frac{w_n}{2\eta}+\widetilde r_n(\eta),
\qquad
0\le\widetilde r_n(\eta)\le\frac{8\rho_0\eta}{k_n}.
$$

The unchanged Schur-complement calculation gives

$$
\left|s_n\widetilde R_q(k_n,s_nz)-\frac{z}{z^2+\rho_0}\right|
\le\frac{8\rho_0k_n}{z}+\frac{7\rho_0k_n^2}{3z^3}.
\tag{15}
$$

The direct doublet argument likewise applies with flat weight $w_n/2$: its combined $q$ weight is at least $[1+(64/3)\rho_0k_n]^{-1}$, and its scaled positive frequency tends to $\sqrt{\rho_0}$. Thus, uniformly on compact scaled-time intervals,

$$
\boxed{
\langle q,e^{it\widetilde L_{k_n}/k_n^{3/2}}q\rangle
\longrightarrow\cos(\pi^{-1/4}t).
}
\tag{16}
$$

This variant leaves the original example's constants (1)–(13) unchanged. It shows that imposing exact evenness in momentum does not repair the abstract implication. Neither construction is asserted to be an Ising-chain generator.

## Periodic nilpotent variant

The obstruction can also retain a first-harmonic momentum dependence and a nilpotent boundary operator. On $\mathbb Cq\oplus L^2(\mu)_R\oplus L^2(\mu)_D$, let $L_0=0\oplus M_x\oplus M_x$ and choose $0<a\le\sqrt3$. Define

$$
B(\alpha q,f_R,f_D)
=\left(0,\ i\left[a\alpha u+\frac b2f_D\right],\ 0\right),
$$

$$
L_k=L_0+(e^{-ik}-1)B+(e^{ik}-1)B^\dagger.
\tag{17}
$$

Then $B^2=0$, $B^\dagger q=0$, and $\|B\|\le\sqrt{a^2+1}\le2$. Since $B$ maps the orthogonal input space $\mathbb Cq\oplus L^2_D$ into $L^2_R$,

$$
\|L_k-L_0\|=2|\sin(k/2)|\,\|B\|
\le4|\sin(k/2)|,
\qquad L_kq=ia(e^{-ik}-1)u_R.
$$

The bath after removing $q$ has two fiber eigenvalues $x\pm\sqrt{d(k)}\,b(x)/2$, and the source $u_R$ has weight one half in each. Its memory is therefore the average of the two multipliers in the even-momentum construction, with parameter $\lambda=\sqrt{d(k)}/2$. The energy coupling squared is $a^2d(k)$. Both the bath memory and the energy response are even and periodic in $k$; the source at zero momentum remains Gaussian.

Choose $k_n=2\arcsin\lambda_n$, so $\sqrt{d(k_n)}=2\lambda_n$. The flat-band source weight is $w_n/2$, the complementary inverse-square integral is at most $8\rho_0/\lambda_n$, and the bright coupling is $2a\lambda_n\sqrt{w_n/2}$. Thus its squared frequency is asymptotic to $4a^2\rho_0\lambda_n^3$, while its combined energy weight tends to one because $a^2d(k_n)O(\lambda_n^{-1})=O(\lambda_n)$. The same doublet argument proves

$$
\boxed{
\langle q,e^{itL_{k_n}/k_n^{3/2}}q\rangle
\longrightarrow
\cos\!\left(a\sqrt{\rho_0/2}\,t\right).
}
\tag{18}
$$

The choice $a=2g/\sqrt\chi$ is permitted at the target parameters. It even makes the source identity for $\sqrt\chi q$ equal to $L_k(\sqrt\chi q)=2ig(e^{-ik}-1)u_R$. This matches those kinematic identities, not the Ising generator: the construction does not realize its local Pauli commutator or its specific boundary partial isometry. First-harmonic dependence, source normalization, even momentum response, and nilpotency alone still do not establish diffusion.

## Sharpness and scope

The norm displacement satisfies

$$
\|e^{itL_{k_n}/s_n}q-q\|^2
\longrightarrow2[1-\cos(\sqrt{c_0}t)].
$$

It is nonzero for generic fixed $t$. Thus no theorem using only bounded analytic perturbation, a simple unperturbed conservation vector, and a finite positive zero-momentum source Abel response can guarantee freezing on a larger power-law time range than $o(|k|^{-3/2})$. For any exponent $p>3/2$, the nontrivial times above are already $o(k_n^{-p})$.

At the same time the unperturbed source has no invariant component, and the Euler-scale compression is zero: $P_0L'_0P_0=0$, with $P_0=|q\rangle\langle q|$. The direct spectral estimate also gives $F_{k_n}(t/k_n)\to1$ on bounded Euler-time intervals. A trivial Euler limit and zero current atom therefore coexist with nontrivial transfer on the intermediate $3/2$ scale.

The mechanism is the creation of a flat bath band of weight $O(k)$, producing a bright coupling $k\sqrt{O(k)}$. The complementary inverse-square integral is only $O(k^{-1})$, so its dressing changes the two dominant spectral weights and frequencies by $O(k)$. None of these features is asserted for the specified Ising chain. Additional Ising-specific bath structure may prevent this mechanism; the example proves sharpness only for the abstract hypotheses stated above. A linear reparameterization can change the fixed perturbation-norm constant without changing the exponent.

All estimates are analytic. No finite quadrature or transport fit is used to infer the limiting spectral mass or time dependence.
