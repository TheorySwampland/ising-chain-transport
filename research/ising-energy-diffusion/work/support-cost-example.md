# Support cost under locality alone

A finite positive Abel response, or even an abstract diffusive density family, does not guarantee tight local primal-dual certificates at support $o(\eta^{-1})$. A bounded nearest-neighbor half-line generator gives exact optimal endpoints showing this. It explains a limitation of what can be inferred from the [general support bound](support-resolvent-bound.md), rather than establishing a support or tensor-rank lower bound for the actual Ising chain.

## Model and response

On $\ell^2(\mathbb N_0)$, let $S e_n=e_{n+1}$ and define

$$
K=\beta(S+S^*),\qquad \delta=iK,\qquad u=e_0,\qquad \beta>0.
$$

The generator is bounded, has nearest-shell coupling norm $\beta$, and has a symmetric source spectral measure. Deleting the first site leaves an identical half-line. Its Schur complement therefore gives

$$
f(\eta):=\Re\langle u,(\eta-iK)^{-1}u\rangle
=\frac1{\eta+\beta^2f(\eta)}
=\frac{\sqrt{\eta^2+4\beta^2}-\eta}{2\beta^2}.
\tag{1}
$$

In particular $f(\eta)\to1/\beta\in(0,\infty)$.

This bath can be embedded in an abstract diffusive density family. Add a unit vector $q$ orthogonal to the bath and set

$$
L_k=0\oplus K+2\sin(k/2)(|q\rangle\langle u|+|u\rangle\langle q|).
$$

It is a bounded analytic self-adjoint family. Its density resolvent is exactly

$$
\langle q,(\eta-iL_k)^{-1}q\rangle
=\frac1{\eta+4\sin^2(k/2)f(\eta)}.
$$

Equation (1), together with the temporal spectral argument in the [memory reduction](memory-kernel.md), gives the diffusive density limit with $D=1/\beta$. Thus the support obstruction below persists even in an abstract family with the desired diffusion behavior. This is not a realization of the Ising Hamiltonian.

## Exact local optimum

Restrict both trials to $\mathcal V_R=\operatorname{span}\{e_0,\ldots,e_{R-1}\}$. Define the independently optimized full-residual endpoints

$$
P_R^*(\eta)=\inf_{a\in\mathcal V_R}
\left(\eta\|a\|^2+\eta^{-1}\|u-iKa\|^2\right),
$$

$$
D_R^*(\eta)=\sup_{b\in\mathcal V_R}
\left(2\Re\langle u,b\rangle-\eta\|b\|^2-\eta^{-1}\|Kb\|^2\right).
\tag{2}
$$

The output at site $R$ is retained in both norms. These are the best endpoints among all such finite-support vectors, with no tensor-rank or ansatz restriction.

Let $P_R$ also denote the orthogonal projection onto $\mathcal V_R$ when it occurs inside an operator formula, and put $B_R=\eta^2 I+P_RK^2P_R$. Completing the two quadratics gives

$$
D_R^*=\eta(B_R^{-1})_{00},
\qquad
P_R^*=\frac1\eta-\frac{\beta^2}{\eta}(B_R^{-1})_{11},
\tag{3}
$$

where the second term is absent when $R=1$. The matrix $K^2$ preserves site parity. On the even sites, its first diagonal entry is $\beta^2$ and all later diagonal entries are $2\beta^2$. On the odd sites, every diagonal entry is $2\beta^2$. The off-diagonal entries within either parity chain are $\beta^2$. In particular the final diagonal contribution is retained; replacing $P_RK^2P_R$ by $(P_RKP_R)^2$ would lose it.

Let $m=\lfloor R/2\rfloor$, $n=\lceil R/2\rceil$, and

$$
\gamma=2\operatorname{arsinh}\left(\frac\eta{2\beta}\right),
\qquad 2\cosh\gamma=2+\frac{\eta^2}{\beta^2}.
$$

The determinant recurrence of these tridiagonal matrices yields

$$
\boxed{
P_R^*(\eta)=\frac1\eta
\left[1-\frac{\sinh(m\gamma)}{\sinh((m+1)\gamma)}\right],
}
\tag{4}
$$

$$
\boxed{
D_R^*(\eta)=\frac\eta{\beta^2}
\frac{\sinh(n\gamma)}{\sinh((n+1)\gamma)-\sinh(n\gamma)}.
}
\tag{5}
$$

For an algebraic version, put $x=1+\eta^2/(2\beta^2)$ and use $U_{-1}(x)=0$, $U_0(x)=1$, $U_{r+1}(x)=2xU_r(x)-U_{r-1}(x)$. The odd-block inverse corner is $\beta^{-2}U_{m-1}/U_m$; the even-block corner is $\beta^{-2}U_{n-1}/(U_n-U_{n-1})$. Since $U_r(\cosh\gamma)=\sinh((r+1)\gamma)/\sinh\gamma$, this proves (4)–(5), including $R=1$.

## Necessary support scale

Suppose $\eta\downarrow0$ and $\eta R/\beta\to s\in(0,\infty)$. Equations (4)–(5) give

$$
P_R^*(\eta)\longrightarrow\frac1\beta\coth\frac s2,
\qquad
D_R^*(\eta)\longrightarrow\frac1\beta\tanh\frac s2.
$$

Therefore

$$
\boxed{
P_R^*(\eta)-D_R^*(\eta)
\longrightarrow\frac{2}{\beta\sinh s}>0.
}
\tag{6}
$$

If $\eta R/\beta\to0$, the primal endpoint diverges and the dual endpoint tends to zero, as is also immediate from (4)–(5). Consequently tight local certificates require

$$
\eta R\longrightarrow\infty.
\tag{7}
$$

This necessity concerns the optimal full-residual certificates, not a poor finite-section choice or an inaccurate optimizer.

The exact gap makes the accuracy cost more explicit. Write $A=\sinh((m+1)\gamma)$ and $B=\sinh(m\gamma)$. For even $R=2m$,

$$
P_R^*-D_R^*
=\frac{\sinh^2\gamma}{\eta A(A-B)};
$$

for odd $R=2m+1$,

$$
P_R^*-D_R^*
=\frac{\sinh^2\gamma}
{\eta A[\sinh((m+2)\gamma)-A]}.
\tag{8}
$$

Both identities follow from $A^2+B^2-2\cosh\gamma\,AB=\sinh^2\gamma$. At $R\eta/\beta\to\infty$ and $R\eta^3\to0$, the gap is asymptotic to $(4/\beta)e^{-\eta R/\beta}$. Thus a polynomial accuracy target $O(\eta^p)$ requires support of order $\eta^{-1}\log(1/\eta)$ in this example. This matches the order, though not the constants, of the general upper construction.

The implication for the research route is limited but concrete. An efficient tensor certificate needs information about the actual Ising operator orbit, its rank, or source-specific propagation. Locality, a bounded inter-shell coupling, and a positive finite Abel limit do not themselves imply a short-support certificate. None of the formulas here proves that the physical Ising trials need this support or that their bond rank must grow exponentially.

## Exact check

[support_cost_example.py](support_cost_example.py) forms the full rectangular $K$ action, solves both finite normal equations with rational arithmetic, and compares the endpoints to the Chebyshev formulas. All twenty cases at $R=1,\ldots,10$ and $\eta=1/2,1/10$ agree exactly. The [data](support-cost-example-check.json) are checks of this abstract model.

```sh
uv run research/ising-energy-diffusion/work/support_cost_example.py
```
