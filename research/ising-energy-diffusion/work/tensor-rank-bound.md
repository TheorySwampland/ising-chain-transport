# Certified finite-support and tensor-rank limitation

The existing complete support-eight reference is now certified to be essentially optimal for the full-residual primal-dual formulas at $t=\tan(k/2)=1/2$, $z=1$. Its minimum physical interval width lies in

$$
\boxed{[0.03183403022900430,\ 0.03183403022900463].}
\tag{1}
$$

Thus an inaccurate full-space linear solve does not explain that width. A separate exact Schmidt-tail calculation gives positive lower bounds on the additional cost of restricting raw tensor bond rank. These lower bounds do not determine the best fixed-rank optimizer, the actual scalar response, or the small-momentum limit.

## Exact normal residual

Use the [fixed-density certificate](finite-momentum-certificate.md), with source $u=|ZY\rangle$, projected generator $\delta_k$, physical factor $c=4g^2/\chi$, and trial space $\mathcal V_R=Q\mathcal H_R$. Let

$$
C_R=\delta_k|_{\mathcal V_R},\qquad
B_R=\eta^2 I+C_R^\dagger C_R\ge\eta^2 I.
$$

The codomain of $C_R$ includes the entire span-$R+1$ output. The unique complete-space minimizer and maximizer are

$$
a_R^*=B_R^{-1}C_R^\dagger u,
\qquad b_R^*=B_R^{-1}\eta u.
\tag{2}
$$

For exact reference vectors $\bar a,\bar b$, define

$$
n_a=B_R\bar a-C_R^\dagger u,
\qquad n_b=B_R\bar b-\eta u.
$$

Skew-adjointness gives the implementable formulas

$$
n_a=\eta^2\bar a-P_R\delta_k^2\bar a+P_R\delta_ku,
\qquad
n_b=\eta^2\bar b-P_R\delta_k^2\bar b-\eta u.
\tag{3}
$$

The first commutator is kept in full before the final restriction $P_R$. Since $P_R$ commutes with $Q$ for $R\ge2$, the energy projection is preserved exactly.

The spectral lower bound on $B_R$ yields

$$
\|\bar a-a_R^*\|\le\frac{\|n_a\|}{\eta^2}=:\epsilon_a,
\qquad
\|\bar b-b_R^*\|\le\frac{\|n_b\|}{\eta^2}=:\epsilon_b.
\tag{4}
$$

Completing the two quadratics gives the sharper objective bounds

$$
0\le P(\bar a)-P(a_R^*)
=\eta^{-1}\langle n_a,B_R^{-1}n_a\rangle
\le\frac{\|n_a\|^2}{\eta^3},
$$

$$
0\le D(b_R^*)-D(\bar b)
\le\frac{\|n_b\|^2}{\eta^3}.
\tag{5}
$$

Therefore, if $\bar\Gamma=P(\bar a)-D(\bar b)$ and $\Gamma_R^*=P(a_R^*)-D(b_R^*)$,

$$
\boxed{
\max\left\{0,\bar\Gamma-
\frac{\|n_a\|^2+\|n_b\|^2}{\eta^3}\right\}
\le\Gamma_R^*\le\bar\Gamma.
}
\tag{6}
$$

[tensor_rank_bound.py](tensor_rank_bound.py) evaluates (3) with integer phase-weighted Pauli transitions and rational projection. For the saved support-eight reference at $\eta=4/5$, it proves $\epsilon_a<9.717\times10^{-9}$ and $\epsilon_b<9.745\times10^{-9}$. The two unprefactored objective errors are below $7.554\times10^{-17}$ and $7.598\times10^{-17}$. Multiplying (6) by $c$ gives (1). The [normal-residual record](tensor-rank-bound-normal.json) contains exact fractions.

This is a lower bound on the width of this variational enclosure at the specified support. Other methods could provide additional information about the scalar response. The result does not assert an information-theoretic uncertainty in the physical quantity.

A focused [quarter-momentum normal-residual calculation](tensor-rank-bound-quarter-normal.json) gives the analogous complete support-eight minimum at $t=1/4,z=1$:

$$
c\Gamma_8^*\in[0.8482704434244622,\ 0.8482704434244747].
$$

The selected bond-32 tensor pair there has width about $0.91696324$. Even unrestricted improvement of its coefficients at the same support can therefore narrow that interval by at most about $7.5\%$. This identifies support growth as necessary for a substantially tighter certificate at that point; it does not establish how much larger support will help.

## Projected tensor rank

Cut a span-$R$ anchored tensor after site $\ell-1$, giving a coefficient matrix of shape $3\cdot4^{\ell-1}$ by $4^{R-\ell}$. A raw single tensor train with bond at most $r$ at that cut has matrix rank at most $r$.

The physical vector is $Qv=v-q\langle q,v\rangle/\chi$. The density $q$ has Schmidt rank one for $\ell\ge2$, and rank two at $\ell=1$. Denote this rank by $r_q$. Rank subadditivity gives

$$
\operatorname{rank}_{\ell}(Qv)\le r+r_q.
\tag{7}
$$

This includes arbitrary raw energy-gauge components; no constraint $v\perp q$ is imposed before projection. It also explains why the unprojected bond cap must not be compared directly with the projected reference's Schmidt spectrum.

Let $\mathcal T_s(A)$ be the Frobenius distance from a matrix $A$ to matrices of rank at most $s$. The singular-value decomposition gives $\mathcal T_s(A)^2=\sum_{j>s}\sigma_j(A)^2$. Distance to any set is 1-Lipschitz, so

$$
\mathcal T_s(a_R^*)\ge\mathcal T_s(\bar a)-\epsilon_a,
\qquad
\mathcal T_s(b_R^*)\ge\mathcal T_s(\bar b)-\epsilon_b.
\tag{8}
$$

All vectors in these formulas are reshaped at the same cut, which preserves the Hilbert norm. If rigorous lower bounds on the reference tails are $t_a,t_b$, define

$$
d_a=[t_a-\epsilon_a]_+,
\qquad d_b=[t_b-\epsilon_b]_+,
\qquad s=r+r_q.
$$

Strong convexity of the two objectives then implies, for every pair of such projected tensor trials,

$$
\boxed{
P(a)-D(b)\ge\Gamma_R^*+\eta(d_a^2+d_b^2).
}
\tag{9}
$$

The best dual value within a bond cap is nonnegative because the zero vector is admissible. Consequently the minimum of the clipped physical enclosure width is the same as the minimum of $c(P-D)$; (9) bounds that minimum as well. The bound does not require the nonlinear tensor optimizer to find a global optimum.

## Exact Schmidt-tail certificate

[schmidt_tail_certificate.py](schmidt_tail_certificate.py) uses a numerical SVD only to select dyadic factors $U,\Sigma,V$. It then computes, with Gaussian-integer contractions, rigorous rational upper bounds on

$$
e_0=\|A-U\Sigma V^\dagger\|_F,
\qquad d_U=\|U^\dagger U-I\|_F,
\qquad d_V=\|V^\dagger V-I\|_F.
$$

Suppose $d_U,d_V<1$. Polar decomposition supplies exact isometries $U_0,V_0$ with operator-norm distances at most $d_U,d_V$. Since $\|V\|\le1+d_V$,

$$
\|A-U_0\Sigma V_0^\dagger\|_F
\le e_0+\|\Sigma\|_F[d_U(1+d_V)+d_V]=:e.
\tag{10}
$$

The exact singular values of $U_0\Sigma V_0^\dagger$ are the stored nonnegative diagonal entries of $\Sigma$. Another application of the distance inequality gives

$$
\boxed{
\mathcal T_s(A)\ge
\left[\left(\sum_{j>s}\Sigma_{jj}^2\right)^{1/2}-e\right]_+.
}
\tag{11}
$$

Every square root is bounded from the appropriate side by rational integer-square-root arithmetic. Thus neither an assumed SVD accuracy nor floating orthogonality enters the lower bound. The factor archive binds the exact matrix by a normalized integer fingerprint and stores dyadic numerators without pickle.

## Retained rank bound

At support eight, cut four has shape $192\times256$ and $r_q=1$. The [combined result](tensor-rank-bound.json) applies (9) using both exact reference matrices. Displayed positive lower bounds are rounded downward.

| Raw bond cap $r$ | Unavoidable physical rank penalty | Lower bound on best physical width |
| ---: | ---: | ---: |
| 2 | $0.01693734$ | $0.04877137$ |
| 4 | $0.00973073$ | $0.04156476$ |
| 8 | $0.00400254$ | $0.03583657$ |
| 16 | $0.00113393$ | $0.03296796$ |
| 32 | $0.00021156$ | $0.03204559$ |
| 64 | $0.00002747$ | $0.03186150$ |

For comparison, the selected cap-sixteen two-core interval has width about $0.05901704$, and the cap-thirty-two interval about $0.03714591$. Their corresponding lower bounds are $0.03296796$ and $0.03204559$. The bounds prove a positive rank penalty but do not close the optimization gap. In particular, the unaccounted difference cannot be identified as optimizer error: the lower bound uses only one cut and the weak coercivity constant $\eta$, so it may miss further representational cost.

The [primal factor archive](joint-schmidt-tail-reference.npz) and [dual factor archive](tensor-rank-bound-dual-factor.npz) retain the rounded SVD and exact contraction report. Their matrix fingerprints match the saved full-space reference. The primal certificate's total error is below $5.18\times10^{-11}$; the normal-residual reference uncertainty in (4) is also explicitly subtracted. Factor archive readbacks passed. Small known-matrix and complex-rounding checks of the helper passed before these applications.

## Reproduction

First compute the exact normal residuals:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_rank_bound.py
```

Use `--t 1/4 --output research/ising-energy-diffusion/work/tensor-rank-bound-quarter-normal.json` for the additional normal-residual point. No Schmidt-factor sweep was performed there.

Then combine that result with the retained or newly selected Schmidt factors:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_rank_bound.py \
    --normal-input research/ising-energy-diffusion/work/tensor-rank-bound-normal.json \
    --output research/ising-energy-diffusion/work/tensor-rank-bound.json
```

Existing factor certificates are reused only when their exact input fingerprint matches. New factors are loaded before exact contraction, then saved with their rational report and checked again on readback. These are fixed-support, fixed-parameter optimization bounds; they supply no uniform small-momentum rank estimate or diffusion proof.

Adding `--verify-factors` to the second command recomputes every exact SVD contraction from the saved factors and compares the rational report. It does not repeat the numerical SVD.
