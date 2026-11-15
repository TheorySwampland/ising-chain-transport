# Current coupling to composite energy

Date: 2026-11-15. Status: exact static selection rule, nonzero contact form factor, and compressed pair algebra. No decay law for composite energy packets is assumed or proved. In particular, this note does not establish a low-frequency bound on the quadratic coefficient in [momentum-curvature.md](momentum-curvature.md).

## Result

For every finite current Krylov order, the connected symmetrized three-energy form factor at total momentum zero contains the exact factor

$$
\sigma_1-\sigma_2
=8i\prod_{a=1}^3\sin(p_a/2),
\qquad
\sigma_1=\sum_{a=1}^3e^{-ip_a},\quad
\sigma_2=\sum_{a=1}^3e^{ip_a},\quad
\sum_ap_a=0.
$$

It therefore vanishes cubically as the three momenta approach zero, at each fixed Krylov order. This is stronger than simply assigning the current and a packet to the same reflection sector. The first time derivative of the current has the nonzero, exactly calculated form factor

$$
\boxed{
F_1=-g^2h^2(\sigma_1-\sigma_2)
\left[\frac{\sigma_1\sigma_2}{2}+2(\sigma_1+\sigma_2)+\frac{17}{6}\right].
}
\tag{1}
$$

Thus the three-energy contact observable has a nonzero projection onto the current-generated Krylov space, with leading small-momentum amplitude

$$
F_1=-\frac{58i}{3}g^2h^2p_1p_2p_3+O(|p|^5).
\tag{2}
$$

The cubic zero is kinematic; its coefficient need not remain bounded after summing arbitrarily high Krylov orders or taking a zero-frequency resolvent limit. Nonzero contact coupling does not prove that widely separated energy packets have appreciable spectral weight in the current's cyclic subspace.

## Form factor

Use the specified symmetric energy density $e_x$, the total current

$$
J=g\sum_x(Y_xZ_{x+1}-Z_xY_{x+1}),
\qquad \delta=i[H,\cdot],
$$

and, initially on a periodic ring of $N$ sites,

$$
E(p)=\sum_xe^{-ipx}e_x.
$$

The allowed finite-ring momenta satisfy $p_a\in2\pi\mathbb Z/N$ and $p_1+p_2+p_3=0$ modulo $2\pi$. Near zero take the sum to be exactly zero. The choice of bond-center phases instead of left-endpoint phases gives the same expressions when the total momentum is zero.

Let $\operatorname{Sym}(A_1A_2A_3)$ mean the average over all six operator orderings, including repeated orderings when arguments coincide. Define

$$
F_n(p_1,p_2,p_3)
=\lim_{N\to\infty}\frac1N
\tau_N\!\left((\delta^nJ)\operatorname{Sym}[E(p_1)E(p_2)E(p_3)]\right).
\tag{3}
$$

For fixed $n$, this can equivalently be defined by the finite connected-cluster sum on the infinite chain, which makes the continuous momentum interpretation unambiguous. To see why no disconnected divergence is present, translation invariance gives

$$
\tau_N((\delta^nJ)E(p))=0
\qquad\text{for every allowed }p.
\tag{4}
$$

For $p\ne0$, this is momentum orthogonality. For $p=0$, $E(0)=H$, and conservation together with the tracial commutator identity gives zero; for $n=0$, the same statement follows directly from Pauli orthogonality. All one-point means are zero. Every disconnected contribution to the symmetrized four-point expression therefore vanishes after summation, so (3) equals its connected version.

At each fixed $n$, $\delta^nJ$ is a sum of translates of a finite-support density. A tracial connected correlator of this density with three nearest-neighbor energy densities vanishes unless their supports form a connected overlap cluster. Only finitely many relative positions then contribute. Consequently $F_n$ is a finite Laurent polynomial in $z_a=e^{-ip_a}$ with $z_1z_2z_3=1$.

## Exact cubic factor

The polynomial is symmetric in $z_1,z_2,z_3$, by the explicit symmetrization of the energy factors. Bond reflection fixes $H$, reverses $J$, commutes with $\delta$, and changes $E(p)$ to $e^{ip}E(-p)$. The product of the three extra phases is one. Hence

$$
F_n(z_1^{-1},z_2^{-1},z_3^{-1})=-F_n(z_1,z_2,z_3).
\tag{5}
$$

Every symmetric Laurent polynomial subject to $z_1z_2z_3=1$ is a polynomial in $\sigma_1=z_1+z_2+z_3$ and $\sigma_2=z_1z_2+z_2z_3+z_3z_1$. Indeed, multiplying by a sufficiently large power of the product converts it into an ordinary symmetric polynomial without changing its value. Inversion exchanges $\sigma_1$ and $\sigma_2$. Equation (5) therefore says that this polynomial is antisymmetric in two variables. It is divisible by their difference:

$$
\boxed{F_n=(\sigma_1-\sigma_2)G_n(\sigma_1,\sigma_2),
\qquad G_n(a,b)=G_n(b,a).}
\tag{6}
$$

Since $p_1+p_2+p_3=0$,

$$
\sigma_1-\sigma_2
=-2i\sum_a\sin p_a
=8i\prod_a\sin(p_a/2)
=ip_1p_2p_3+O(|p|^5).
\tag{7}
$$

Equations (6)–(7) prove the cubic zero without an expansion of the dynamics. They also give exact vanishing when any one of the momenta is zero and the other two are opposite. An analogous symmetrized two-energy form factor at total momentum zero vanishes identically: reflection merely exchanges its two energy arguments.

There is a further time-parity restriction. Complex conjugation fixes $H$ and $e_x$, reverses $J$, and changes $\delta$ to $-\delta$. Thus $\delta^nJ$ is odd under complex conjugation for even $n$. A symmetrized product of three real Hermitian energy densities is real Hermitian. Its trace against an imaginary Hermitian operator is zero. Applying this to each real-space coefficient yields

$$
F_{2m}=0\qquad(m\ge0).
\tag{8}
$$

Odd Krylov orders need not vanish, as (1) demonstrates.

## First nonzero contact vertex

The exact current force is

$$
\delta J=2gh\sum_x(X_xZ_{x+1}-Z_xX_{x+1}).
\tag{9}
$$

Only one Ising bond, one transverse-field factor, and one longitudinal-field factor from the three energies can contribute to its trace. Introduce $B(p)=\sum_xe^{-ipx}Z_xZ_{x+1}$ and analogous single-site sums $X(p),Z(p)$. Then

$$
E(p)=B(p)+g\frac{1+e^{ip}}2X(p)+h\frac{1+e^{ip}}2Z(p).
\tag{10}
$$

For a fixed assignment $(p_a,p_b,p_c)$ to the bond, $X$, and $Z$ factors, respectively, anchor the force at sites $0,1$. There are four nonzero local contractions:

| Force string | Bond position | $X$ position | $Z$ position | Symmetrized trace including force sign |
| --- | ---: | ---: | ---: | ---: |
| $X_0Z_1$ | 0 | 0 | 0 | $1/3$ |
| $X_0Z_1$ | 1 | 0 | 2 | $1$ |
| $-Z_0X_1$ | -1 | 1 | -1 | $-1$ |
| $-Z_0X_1$ | 0 | 1 | 1 | $-1/3$ |

The factors $1/3$ arise from averaging the six Pauli orderings; they would be missed by treating overlapping energies as commuting scalars. Writing $A=z_a$, $B=z_b$, $C=z_c$, with $ABC=1$, the sum of these four contractions is

$$
T(A,B,C)=\frac13(1-A^{-1})+AC^2-B^2.
$$

Including the field factors in (10), the coefficient $2gh$ in (9), and all six assignments gives

$$
F_1=\frac{g^2h^2}{2}
\sum_{(A,B,C)\in\operatorname{Perm}(z_1,z_2,z_3)}
(1+B^{-1})(1+C^{-1})
\left[\frac13(1-A^{-1})+AC^2-B^2\right].
\tag{11}
$$

Collecting this symmetric Laurent polynomial gives exactly (1). At $\sigma_1=\sigma_2=3$, its even factor is $58/3$, proving (2). For the target rational couplings, the coefficient of $ip_1p_2p_3$ is exactly $-1550065167/50000000$.

[check_multipacket_form_factor.py](check_multipacket_form_factor.py) independently enumerates the six Pauli orderings using the shared phase table from [current_moment.py](current_moment.py). It retains all 24 nonzero Laurent coefficients in [multipacket-form-factor.json](multipacket-form-factor.json) and checks their equality to (1), inversion oddness, and permutation symmetry. For this first derivative the local force has zero overlap with every single energy density, so disconnected contractions vanish separately. Three nearest-neighbor energies connected to the force have left endpoints in $[-3,3]$, which is the complete enumeration range.

Reproduce from the repository root:

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_multipacket_form_factor.py --output research/ising-energy-diffusion/work/multipacket-form-factor.json
```

## Separated-pair compression

There is also an exact operator-level derivative structure behind the large action of $V_1$ on the pair Weyl vectors. Use the onsite-assigned density $q_x=Z_xZ_{x+1}+gX_x+hZ_x$, and $b_x=-2gZ_xY_{x+1}$, so $\delta q_x=b_{x-1}-b_x$. In the common anchored basis at momentum $k$, define the isometry

$$
\mathcal E f=\frac1\chi\sum_{r\ge4}f_rq_0q_r,
$$

and the isometry $\mathcal U$ from two copies of $\ell^2(\{r\ge3\})$ into the current-energy sector by

$$
\mathcal U(a,c)
=\frac1{\sqrt{4g^2\chi}}\sum_{r\ge3}
\bigl(a_rb_0q_r+c_rq_0b_r\bigr).
$$

These are isometries by Pauli orthogonality, and their ranges are orthogonal. Extend $f_r$ by zero below four. Translation of the left-current term carries phase $e^{-ik}$, giving the exact identity

$$
\boxed{
iK_k\mathcal E=d\mathcal U D_k,
\quad d=\frac{2g}{\sqrt\chi},
\quad
D_kf=\bigl(e^{-ik}f_{r-1}-f_r,\ f_{r+1}-f_r\bigr).
}
\tag{12}
$$

The energy projection does not alter this identity because both pair sectors are orthogonal to the single energy vector. It follows in particular that $\mathcal E^\dagger K_k\mathcal E=0$.

Away from the separation boundary, a plane wave $f_r=e^{ipr}$ has the squared vertex symbol

$$
d^2\left[4\sin^2\frac{k+p}{2}+4\sin^2\frac p2\right].
\tag{13}
$$

At $k=0$ this is a relative-momentum gradient. At nonzero $k$, even a packet with vanishing relative momentum has a center-momentum coupling of order $k$. Differentiating the first component in (12) at zero gives $-if_{r-1}$, explaining the nonvanishing $V_1$ norm of the slow pair sequence. It is the derivative of a momentum-dependent conservation vertex, rather than evidence of an unsuppressed zero-total-momentum pair vertex.

For clarity, this structure can be retained exactly in a block elimination. Let $P_2=\mathcal E\mathcal E^\dagger$ and let $K_{F,k}$ be the compression to $F=(1-P_2)\mathcal H_Q$. Since $K_k\mathcal E$ is bounded, deleting the pair-to-complement coupling is a bounded self-adjoint perturbation; the compressed generator is self-adjoint on its induced domain. Put $R_F=(\eta-iK_{F,k})^{-1}$. The pair block of the full resolvent is

$$
\boxed{
\mathcal E^\dagger(\eta-iK_k)^{-1}\mathcal E
=\left[\eta+d^2D_k^\dagger\mathcal U^\dagger R_F\mathcal U D_k\right]^{-1}.
}
\tag{14}
$$

Thus the exact pair self-energy has a gradient on both sides. Equation (14) is a compressed algebraic identity, not a closed diffusion equation: the central operator $\mathcal U^\dagger R_F\mathcal U$ still contains unrestricted many-body dynamics, including collision and higher-packet sectors. No bound or Markov approximation for it has been established.

## Relation to momentum curvature

The cubic form factor uses the reflection-odd symmetric total current $J$. The fixed-projection curvature formula instead uses $u=|ZY\rangle$, corresponding to the onsite-assigned total current

$$
J_q=-2g\sum_xZ_xY_{x+1}
=J+\frac12\delta\sum_x(gX_x+hZ_x).
\tag{15}
$$

The additional time derivative is reflection even. It need not satisfy the cubic rule, and its finite-frequency contact terms cannot be discarded. The two-$V_1$ resolvent insertion and the one-$V_2$ insertion in $\mathcal C_2(\eta)$ are not equal to the static form factor (3). No direct bound on either insertion follows from this note.

The [curvature Ward identity](curvature-ward.md) identifies an exact energy-return subtraction in their combination. Equations (6) and (12) are candidates for controlling composite-energy contributions after preserving that subtraction and the gauge terms in (15). Such an argument would still need uniform propagation estimates for the composite sector, the contact quotient $G_n$ after resummation, and the coupling between the current and separated packets. None has been proved here.

In particular, the cubic zero does not justify assigning a long-time power law, assuming that three energies propagate as independent diffusive modes, or claiming that the global bath obstruction has been cured. The substantive progress is an exact small-momentum selection factor, an explicit nonzero current-accessible contact coefficient, and a gradient-factored pair self-energy that a current-specific argument can retain.
