# Linear span cost for a local source inverse

Date: 2026-11-15. Status: a quantitative strengthening of the actual-chain slow-vector construction. There are normalized balanced-descendant test vectors of span at most $R$ with generator norm $O(R^{-1})$. Consequently a right inverse on the entire local descendant sector must have norm at least proportional to $R$. This does not estimate a selected current-corrector family.

## Result

Let $L=L_0$, $\delta=iL$, and let $C=\mathsf T_-$ be the balanced endpoint vertex. Write $\mathscr R$ for spatial reflection and $S=(-1)^{\#Y}$ for linear $Y$ parity. There are constants $K,R_0<\infty$, depending only on the fixed chain and the choices below, such that every integer $R\ge R_0$ admits a finite Hermitian vector $v_R$ with

$$
\boxed{\|v_R\|=1,\qquad
\operatorname{span}(v_R)\le R,\qquad
Sv_R=-v_R,\quad\mathscr Rv_R=v_R,\qquad
\|Lv_R\|\le\frac K R,\qquad
\|Cv_R\|\ge c_*,}
\tag{1}
$$

where $c_*^2=g^2(1+h^2)/\chi$. The family can be chosen to escape every fixed span, so $v_R\rightharpoonup0$.

The earlier [slow-vector note](odd-current-slow-sector.md) proved the same qualitative result without connecting packet span to its spectral error. The extra input here is the exact bounded coupling between adjacent span shells from [the support estimate](support-resolvent-bound.md). Compact-time spectral filtering then gives finite positive-frequency packets with span $O(T)$ and relative frequency error $O(T^{-1})$, directly in the anchored fluctuation Hilbert space. The existing isometric separated embedding preserves this rate.

Let $\mathcal S_R$ be the odd-$Y$, reflection-even subspace of words of span at most $R$. If a map $B_R:\mathcal S_R\to D(\delta)$ satisfies $\delta B_Rf=f$ on this whole subspace, then

$$
\boxed{\|B_R\|\ge R/K.}
\tag{2}
$$

The output primitive may have arbitrary span. A bounded linear right inverse need not exist; (2) is a necessary bound whenever it does. Similarly, a primitive map $A_R$ satisfying $\delta A_Ru=Cu$ on every even-$Y$, reflection-odd input of span at most $R$ must obey

$$
\boxed{\|A_R\|\ge c_*R/K.}
\tag{3}
$$

Thus fixed local inverses such as those of $XY+YX$, $ZYZ$, and $YYY$ cannot be extended to increasing complete local source spaces with uniformly bounded inverse constants.

The bounds also apply to approximate inverse maps, so they remain informative when exact local surjectivity fails. If $\|\delta B_R-I\|_{\mathcal S_R\to\mathcal H}\le\epsilon<1$, then $\|B_R\|\ge(1-\epsilon)R/K$. If $\|\delta A_R-C\|\le\epsilon<c_*$ on the stated input space, then $\|A_R\|\ge(c_*-\epsilon)R/K$.

## Propagation in span

Let $E_r$ project onto exact span $r$, and $P_R=\sum_{r\le R}E_r$. The block-tridiagonal decomposition is

$$
L=L_{\rm diag}+A+A^\dagger,
\qquad A=\sum_{r\ge1}E_{r+1}LE_r,
\qquad \|A\|=\beta=2\sqrt2.
\tag{4}
$$

The block-diagonal self-adjoint operator $L_{\rm diag}$ commutes with the span operator $N=\sum_r rE_r$. Its unbounded within-shell norm causes no growth in the weighted unitary estimate. Indeed,

$$
e^{\alpha N}Le^{-\alpha N}
=L+(e^\alpha-1)A+(e^{-\alpha}-1)A^\dagger,
$$

and the perturbation has norm at most $v_\alpha=2\beta\sinh\alpha$. Bounded-perturbation evolution, first in finite sections and then by their strong limit, gives

$$
\boxed{\|e^{\alpha N}e^{itL}x\|
\le e^{\alpha r_0+v_\alpha|t|}\|x\|,
\qquad x=P_{r_0}x.}
\tag{5}
$$

The finite-word core and the uniform bound justify the limit and the weighted-domain assertion. In particular the tail beyond span $R$ is bounded by the right side times $e^{-\alpha R}$. The boundary commutator $[L,P_R]$ has norm at most $\beta$ and acts only on shells $R,R+1$.

## Finite positive-frequency packet

Choose the normalized local vector $x=Z$. Let $\mathcal D$ denote coefficient conjugation. The antiunitary $\mathcal K=S\mathcal D$ fixes $x$ and commutes with $L$, as in the slow-vector note. The spectral measure $\mu$ of $x$ is symmetric and not concentrated at zero, since $\|LZ\|=2|g|>0$. Choose compact intervals $I_0\Subset I\Subset(0,\infty)$ with $\mu(I_0)=m>0$.

Fix a nonzero real even $f\in C_c^\infty(-1,1)$ and let $F(s)=\int f(t)e^{its}\,dt$. Put

$$
\phi_T(\omega)=F(T(L-\omega))x,
\qquad D_T(\omega)=\|\phi_T(\omega)\|^2,
\qquad N_T(\omega)=\|(L-\omega)\phi_T(\omega)\|^2.
$$

With $c_j=\int_{\mathbb R}s^j|F(s)|^2\,ds$ for $j=0,2$, spectral integration gives, for all sufficiently large $T$,

$$
\int_I D_T(\omega)\,d\omega\ge\frac{mc_0}{2T},
\qquad
\int_I N_T(\omega)\,d\omega\le\frac{c_2}{T^3}.
\tag{6}
$$

The first estimate follows from the positive distance between $I_0$ and the boundary of $I$; the second follows by extending the $\omega$ integral to the whole line. Set $d=mc_0/(8|I|)$ and $C_0=4c_2/(mc_0)$. The set where $N_T>C_0T^{-2}D_T$ carries at most $mc_0/(4T)$ of the $D_T$ integral. The set where $D_T<d/T$ carries at most $mc_0/(8T)$. Some $\omega_T\in I$ therefore satisfies

$$
D_T(\omega_T)\ge d/T,
\qquad N_T(\omega_T)/D_T(\omega_T)\le C_0/T^2.
\tag{7}
$$

The frequency can vary with $T$; only its fixed positive lower bound matters in the opposite-frequency construction.

Since the filter uses only times $|tT|\le T$, (5) implies

$$
\|e^{\alpha N}\phi_T(\omega_T)\|
\le\|f\|_1e^{\alpha+v_\alpha T}.
\tag{8}
$$

Choose a fixed $\nu>v_\alpha/\alpha$ and $\ell_T=\lceil\nu T\rceil$. After division by the lower norm $\sqrt{d/T}$ in (7), the truncation error outside $P_{\ell_T}$ is exponentially small in $T$, up to a factor $\sqrt T$. The same holds for $[L,P_{\ell_T}]\phi_T$ using its two boundary shells. Thus the normalized finite vector

$$
u_T=\frac{P_{\ell_T}\phi_T(\omega_T)}
{\|P_{\ell_T}\phi_T(\omega_T)\|}
$$

satisfies

$$
\boxed{\operatorname{span}(u_T)\le\ell_T=O(T),\qquad
\|(L-\omega_T)u_T\|\le K_0/T,\qquad
\mathcal Ku_T=u_T.}
\tag{9}
$$

For the residual, use $(L-\omega_T)P_{\ell_T}\phi_T=P_{\ell_T}(L-\omega_T)\phi_T+[L,P_{\ell_T}]\phi_T$. No derivative of a spatial cutoff or assumption about the spectral type is needed. Reality of $F$ preserves $\mathcal K$ under spectral calculus, and the span projection preserves it too.

## Separated embedding at a controlled span

Let $\bar u_T$ be coefficient conjugation of $u_T$. The symmetry relations give approximate frequencies $\pm\omega_T$ and $|\langle u_T,\bar u_T\rangle|\le K_0/(T\inf I)$. Form the normalized antisymmetric Hermitian tensor

$$
z_T=\frac{i(u_T\otimes\bar u_T-\bar u_T\otimes u_T)}
{\sqrt{2(1-\langle u_T,\bar u_T\rangle^2)}}.
$$

Its sum-generator residual is at most $4K_0/T$ for sufficiently large $T$. Attach the conserved energy marker $\widehat q=(ZZ+gX+hZ)/\sqrt\chi$, and use the exact three-cluster embedding from the slow-vector note with sine gap windows of width $W_T=\lceil T\rceil$. Choose their centers at $G_T$ and $4G_T$, where $G_T=10(W_T+\ell_T+3)$.

Unique long identity gaps make the embedding isometric, including all one-step commutator outputs. Its additional residual is at most $16\pi/(W_T+1)$. Reflection symmetrization preserves the norm and the endpoint-coupling lower bound, while increasing the residual by at most $\sqrt2$. Consequently the resulting $v_T$ has

$$
\|Lv_T\|\le\sqrt2\left(4K_0/T+16\pi/(W_T+1)\right),
\qquad \|Cv_T\|\ge c_*.
\tag{10}
$$

Its largest span is bounded by $5G_T+2W_T+\ell_T$, hence by $aT+b$ for fixed constants. Its smallest span also tends to infinity with the gap centers. Choosing $T$ proportional to each requested large $R$ proves (1), after enlarging $K,R_0$ to absorb the integer cutoffs. Unlike a physical-product estimate that loses a factor proportional to the square root of support, this anchored isometry retains the $T^{-1}$ residual rate.

## Inverse and response consequence

If $\delta B_Rv_R=v_R$, skew-adjointness gives

$$
1=|\langle v_R,\delta B_Rv_R\rangle|
=|\langle\delta v_R,B_Rv_R\rangle|
\le(K/R)\|B_Rv_R\|.
$$

This proves (2). For (3), take $u_R=Cv_R/\|Cv_R\|$, which has the required input symmetries and still has span at most $R$. Then $\langle v_R,Cu_R\rangle=\|Cv_R\|\ge c_*$ and the same argument applies to $A_Ru_R$.

An operator-norm approximation error $\epsilon$ subtracts at most $\epsilon$ from either of these unit-vector pairings. This proves the approximate-map versions without assuming that any individual source has an exact primitive.

The construction also yields a quantitative finite-span response obstruction at every positive frequency:

$$
\boxed{\langle u_R,C\frac\rho{\rho^2+L^2}Cu_R\rangle
\ge\frac{c_*^2}{\rho+K^2/(\rho R^2)}.}
\tag{11}
$$

At $\rho=K/R$ the right side is $c_*^2R/(2K)$. At fixed $\rho$, the previous inverse-frequency bath lower bound is recovered as $R\to\infty$.

The test inputs escape to large span and have not been shown to satisfy the first-current equation. The inverse lower bounds concern complete local source or input spaces, not the finite block $\mathcal F_5$ and not the selected source $Ca_\eta$. They quantify why enlarging that finite block cannot be justified by a uniform right-inverse constant; they do not rule out bounds using the selected coefficients, cancellations, or source-dependent propagation. No current atom, current-criticality, or diffusion conclusion follows.
