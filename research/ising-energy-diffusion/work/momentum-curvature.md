# Exact first nonzero momentum correction

This note identifies the concrete scalar quantity to examine next. It uses the fixed onsite-density gauge from the [resonance note](resonance-criterion.md), whose scaling limit is equivalent to the specified symmetric-density limit. The formulas below hold at every fixed positive Laplace frequency. No uniform expansion at the diffusive scale is presumed.

## Analytic perturbation

Let $q=ZZ+gX+hZ$, $Q=1-|q\rangle\langle q|/\chi$, $u=|ZY\rangle$, and define

$$
K_0=L_0|_{Q\mathcal H},\qquad
V_1=Qi(B^\dagger-B)Q,\qquad
V_2=Q(B+B^\dagger)Q.
$$

The exact bath family is

$$
K_k=K_0+\sin k\,V_1+(\cos k-1)V_2.
\tag{1}
$$

Its memory response is $M_q(k,\eta)=c\langle u,R_k(\eta)u\rangle$, where $c=4g^2/\chi$ and $R_k(\eta)=(\eta-iK_k)^{-1}$. For every fixed $\eta>0$ the bounded perturbation gives analyticity near $k=0$. Put $R=R_0(\eta)$. The ordinary resolvent expansion gives

$$
R_k=R+ikRV_1R
+k^2\left(-RV_1RV_1R-\frac i2RV_2R\right)+O_\eta(k^3).
\tag{2}
$$

The remainder notation explicitly allows constants that diverge as $\eta\downarrow0$.

## Vanishing linear coefficient

The onsite density $q_x$ and the Hamiltonian are real in the $Z$ basis. Complex conjugation therefore relates its real tracial correlation at $t$ to the same correlation at $-t$. Stationarity and translation invariance then make the spatial correlation even as well. Thus $S_q(k,t)$ is real and even in $k$ and in $t$.

The exact Schur-complement relation has denominator $\eta+4\sin^2(k/2)M_q(k,\eta)$. It follows that $M_q(k,\eta)$ is even in $k$ for nonzero small $k$, and analyticity extends that statement to zero. Consequently

$$
\boxed{\langle u,RV_1Ru\rangle=0\qquad(\eta>0).}
\tag{3}
$$

Equation (3) concerns the resolvent-integrated amplitude. It does not assert that its two-time integrand vanishes pointwise, nor that an absolute integral of that integrand vanishes.

## Quadratic coefficient

The first potentially nonzero correction is

$$
M_q(k,\eta)=M_q(0,\eta)+k^2\mathcal C_2(\eta)+O_\eta(k^4),
$$

with the exact coefficient

$$
\boxed{
\mathcal C_2(\eta)=\frac{4g^2}{\chi}
\left[-\langle u,RV_1RV_1Ru\rangle
-\frac i2\langle u,RV_2Ru\rangle\right].}
\tag{4}
$$

Both terms are necessary. Replacing the analytic Ising family by its linear derivative alone discards the second term and may destroy a cancellation. In time variables, the first term has two $V_1$ insertions and three nonnegative time gaps; the second has one $V_2$ insertion and two gaps, with the usual common Laplace factor. They are exactly the structures appearing in the [multitime criterion](transport-criterion-literature.md).

Evenness removes the linear momentum term in the final scalar response, but does not remove the large slow-sector action of $V_1$ proved in the [energy-pair calculation](resonance-criterion.md). That action can reappear after two insertions.

## Required control

Computing $\mathcal C_2(\eta)$ at fixed positive $\eta$, or proving a bound on just one summand of (4), would not establish diffusion. A useful result must characterize the combined low-frequency behavior and control the remainder or a suitable resummation when $\eta=k^2z$.

For comparison, the [Gaussian example](gaussian-current-counterexample.md) has $V_2=0$ and $\mathcal C_2(\eta)\sim-\sqrt\pi/(2\eta^2)$; its ordinary expansion is singular on the diffusive path even though the exact scalar resolvent exists. The Ising chain's additional $V_2$ term and its specific current couplings must be retained rather than inferred from that example.

The next focused question is therefore whether the two terms in (4) have a controlled combined low-frequency limit or cancellation, and whether the same structure can control higher insertions. This is still an unproved dynamical question for the target Hamiltonian.
