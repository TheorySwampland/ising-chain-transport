# Exact corrector variational principle

The symmetric-current Abel response admits matching primal and dual variational formulas. Their gap is exactly a sum of two defect norms. More sharply, a finite positive Abel limit is equivalent to a precise large-norm asymptotic for the best possible current corrector. This gives a constructive target, but the retained finite-support calculations do not establish its all-scale hypothesis.

## Convention

Work in the zero-momentum susceptibility Hilbert space, with skew-adjoint generator $\delta=i[H,\cdot]$. Set

$$
j=YZ-ZY,\qquad J=gj,\qquad \|j\|^2=2.
$$

Inner products below use their real part where necessary. Let $\nu$ be the unnormalized spectral measure of $L=-i\delta$ in the vector $j$, so $\nu(\mathbb R)=2$. For $\eta>0$, define

$$
f(\eta)=\operatorname{Re}\langle j,(\eta-\delta)^{-1}j\rangle
=\left\langle j,\frac{\eta}{\eta^2-\delta^2}j\right\rangle
=\int\frac{\eta}{\eta^2+\omega^2}\,d\nu(\omega).
\tag{1}
$$

The physical susceptibility-normalized response is $F_J(\eta)=(g^2/\chi)f(\eta)$. A limit of this scalar response is not by itself the requested joint momentum-frequency limit.

## Primal and dual formula

For $a,b\in D(\delta)$, let

$$
\mathcal P_\eta(a)=\eta\|a\|^2+\eta^{-1}\|j-\delta a\|^2,
$$

$$
\mathcal D_\eta(b)=2\operatorname{Re}\langle j,b\rangle
-\eta\|b\|^2-\eta^{-1}\|\delta b\|^2.
$$

Then

$$
\boxed{f(\eta)=\inf_{a\in D(\delta)}\mathcal P_\eta(a)
=\sup_{b\in D(\delta)}\mathcal D_\eta(b).}
\tag{2}
$$

Both extrema are attained uniquely. Writing $R_\eta=(\eta^2-\delta^2)^{-1}$, their optimizers are

$$
a_\eta=-\delta R_\eta j,\qquad
b_\eta=\eta R_\eta j,\qquad
r_\eta:=j-\delta a_\eta=\eta b_\eta.
\tag{3}
$$

The spectral multipliers show that these vectors lie in $D(\delta)$. They satisfy $\delta b_\eta=-\eta a_\eta$.

### Gap identity

For every admissible pair, expansion and skew-adjointness give

$$
\boxed{
\mathcal P_\eta(a)-\mathcal D_\eta(b)
=\eta^{-1}\|j-\delta a-\eta b\|^2
+\eta^{-1}\|\delta b+\eta a\|^2.}
\tag{4}
$$

Indeed, the two cross terms containing $\delta$ cancel because $\operatorname{Re}\langle\delta a,b\rangle=-\operatorname{Re}\langle a,\delta b\rangle$. For the vectors in (3), both defects vanish. Direct spectral substitution gives their common value (1), proving (2). Equivalently, completing the square gives

$$
\mathcal P_\eta(a)-f(\eta)
=\eta\|a-a_\eta\|^2+\eta^{-1}\|\delta(a-a_\eta)\|^2,
$$

$$
f(\eta)-\mathcal D_\eta(b)
=\eta\|b-b_\eta\|^2+\eta^{-1}\|\delta(b-b_\eta)\|^2.
\tag{5}
$$

Thus every local pair supplies a certified interval

$$
\frac{g^2}{\chi}\mathcal D_\eta(b)
\leq F_J(\eta)\leq
\frac{g^2}{\chi}\mathcal P_\eta(a),
$$

with exact width given by (4). One may replace a negative lower endpoint by zero.

### Improvement over the earlier bound

The earlier triangle estimate was

$$
F_J(\eta)\leq\frac{g^2}{\chi}
\left(\sqrt\eta\|a\|+\eta^{-1/2}\|j-\delta a\|\right)^2.
$$

Equation (2) removes its positive cross term: the same corrector already gives the sharper upper bound $F_J\leq(g^2/\chi)\mathcal P_\eta(a)$. No assumption about the quality of the chosen corrector is needed.

If one sets $b=(j-\delta a)/\eta$ for a local $a$, the first defect in (4) vanishes and

$$
\mathcal P_\eta(a)-\mathcal D_\eta(b)
=\eta^{-3}\|(\eta^2-\delta^2)a+\delta j\|^2.
\tag{6}
$$

Independent optimization of $b$ can substantially improve on this residual certificate at small $\eta$. In either case, commutators must retain their full exterior support.

## Local core

The finite Pauli-word vectors form a graph core for $\delta$. One justification is the finite-range commutator estimate: for a fixed initial support $r$, successive commutators have support at most $r+n$, and their norms admit a bound of the form $C^n(r+n)!/r!$. Thus every finite-support vector is analytic on a nonzero time interval, and the analytic-vector core theorem applies to the self-adjoint generator $-i\delta$.

For each fixed $\eta>0$, graph-core approximation therefore leaves both extrema in (2) unchanged when the infimum and supremum are restricted to local vectors. It does not give a support bound uniform as $\eta\downarrow0$.

This distinction also applies to norm-constrained approximation. Define the unrestricted best residual

$$
E(A)=\inf\{\|j-\delta a\|:a\in D(\delta),\ \|a\|\leq A\},\qquad A\geq0.
\tag{7}
$$

Restricting the infimum to local $a$ gives the same number for every fixed $A$. To see this, approximate a chosen admissible $a$ in graph norm by local $a_n$. If needed, replace $a_n$ by $\min(1,A/\|a_n\|)a_n$. For $A>0$, the factors tend to one whenever this adjustment is necessary, and the residual still converges. The case $A=0$ is immediate.

The equality of these infima supplies no explicit sequence of supports or a rate. In particular, the support-limited least-squares pairs $(\|a_r\|,\|j-\delta a_r\|)$ provide only individual upper bounds on $E(\|a_r\|)$. They are not the graph of $E(A)$ and cannot be fitted as if they were its optimizers.

## Sharp approximation criterion

The following equivalence uses the global function (7), not a numerically observed support curve:

$$
\boxed{
\lim_{\eta\downarrow0}f(\eta)=c\in(0,\infty)
\quad\Longleftrightarrow\quad
\lim_{A\to\infty}A E(A)=\frac c2\in(0,\infty).}
\tag{8}
$$

The corresponding susceptibility-normalized scalar coefficient is $(g^2/\chi)c$. Establishing (8) for the chain would still leave joint momentum control to be proved.

### From approximation to response

Taking the infimum first at fixed primitive norm gives the exact scalar tradeoff

$$
f(\eta)=\inf_{A\geq0}\left\{\eta A^2+\eta^{-1}E(A)^2\right\}.
\tag{9}
$$

For one inequality choose $A=\|a\|$. For the other, approximate the defining infimum of $E(A)$ by vectors with norm at most $A$.

Suppose $AE(A)\to\ell\in(0,\infty)$. For every $0<\epsilon<\ell$ and all sufficiently large $A$,

$$
\frac{\ell-\epsilon}{A}\leq E(A)\leq\frac{\ell+\epsilon}{A}.
$$

The upper bound in (9), evaluated at $A^2=(\ell+\epsilon)/\eta$, gives $\limsup f\leq2(\ell+\epsilon)$. For all large $A$, the arithmetic-geometric mean inequality gives a lower bound $2(\ell-\epsilon)$ in (9). On the remaining bounded interval $A\leq A_0$, monotonicity implies $E(A)\geq E(A_0)>0$; otherwise the asserted positive asymptotic would be impossible. Its contribution to (9) diverges as $\eta\downarrow0$. Hence $\liminf f\geq2(\ell-\epsilon)$. Letting $\epsilon\downarrow0$ proves $f\to2\ell$.

### From response to approximation

Define

$$
G(t)=\inf_a\{\|j-\delta a\|^2+t\|a\|^2\}
=\sqrt t\,f(\sqrt t),\qquad t>0.
$$

It is increasing and concave, being the infimum of increasing affine functions of $t$. Its spectral formula gives

$$
G'(t)=\int\frac{\omega^2}{(t+\omega^2)^2}\,d\nu(\omega)
=\|a_{\sqrt t}\|^2.
\tag{10}
$$

If $f(\eta)\to c\in(0,\infty)$, then $G(t)\sim c\sqrt t$. Concavity yields, for every $\lambda>1$,

$$
\frac{G(\lambda t)-G(t)}{(\lambda-1)t}
\leq G'(t)\leq
\frac{G(t)-G(t/\lambda)}{(1-1/\lambda)t}.
$$

Divide by $G(t)/t$, take $t\downarrow0$, and then $\lambda\downarrow1$. The bounds tend to $1/2$, proving $tG'(t)/G(t)\to1/2$. Consequently, the optimal corrector has exact asymptotic equipartition:

$$
\eta\|a_\eta\|^2\longrightarrow\frac c2,
\qquad
\eta^{-1}\|r_\eta\|^2\longrightarrow\frac c2.
\tag{11}
$$

The first limit implies $A_\eta:=\|a_\eta\|\to\infty$. Its spectral expression is continuous and strictly decreasing in $\eta$ when the spectral measure has nonzero mass away from zero, as it must here. Therefore every sufficiently large $A$ equals $A_\eta$ for a unique sufficiently small $\eta$.

Moreover, $E(A_\eta)=\|r_\eta\|$: a smaller residual at norm at most $A_\eta$ would contradict the minimality of $a_\eta$ in (2). Multiplying the two limits in (11) proves $A_\eta E(A_\eta)\to c/2$, and the parametrization by $A_\eta$ proves the reverse implication in (8).

The dual optimizer has the matching scales

$$
\eta\|b_\eta\|^2\to c/2,
\qquad \eta^{-1}\|\delta b_\eta\|^2\to c/2.
$$

Thus a finite positive response is compatible with no normalizable invariant current: the optimizing dual vectors become large while their derivatives become small.

## Spectral regularity class

Uniform boundedness of $f(\eta)$ near zero is equivalent to both of the following conditions:

$$
E(A)=O(A^{-1})\quad(A\to\infty),
\tag{12}
$$

$$
\nu([-r,r])=O(r)\quad(r\downarrow0).
\tag{13}
$$

For (12), the sufficient direction follows from (9). Conversely, if $f(\eta)\leq B$ at small $\eta$, then (2) gives $\|a_\eta\|^2\leq B/\eta$ and $\|r_\eta\|^2\leq B\eta$. Choosing $\eta=B/A^2$ proves $E(A)\leq B/A$ for large $A$.

For (13), the kernel in (1) is at least $1/(2r)$ on $[-r,r]$ when $\eta=r$, giving $\nu([-r,r])\leq2r f(r)$. Conversely, if $\nu([-r,r])\leq Cr$ for $r\leq r_0$, integration by parts in the radial cumulative measure gives

$$
f(\eta)\leq\frac{\pi C}{2}+\frac{\eta\|j\|^2}{r_0^2}.
$$

For example, the first term follows from integrating $2\eta C r^2/(\eta^2+r^2)^2$ over $r>0$; the spectral mass outside $[-r_0,r_0]$ supplies the second term.

Thus the all-scale corrector bound is exactly a critical approximation class, or equivalently a linear upper bound on low-frequency spectral mass. It is stronger than absence of an atom. It need not put $j$ in the strong inverse-half-power domain: a nonzero smooth spectral density at zero has a logarithmically divergent integral $\int|\omega|^{-1}\,d\nu(\omega)$.

Two-sided estimates $c_-/A\leq E(A)\leq c_+/A$ imply a positive finite range for the Abel response, $2c_-\leq\liminf f\leq\limsup f\leq2c_+$. They do not force convergence. The single asymptotic constant in (8), or matching primal and dual limits, is additional information.

## Retained numerical bound

The sharp primal formula improves finite-frequency upper bounds immediately, without another optimization. [combine_abel_bound.py](combine_abel_bound.py) evaluates $\mathcal P_\eta$ for every retained local primitive, takes their minimum, and intersects it with the exact moment enclosure. The [result](corrector-abel-bound.json) retains rational endpoints. For example, with outward-rounded displayed decimals,

$$
0.46527431676285\le F_J(0.3)\le1.130235579752,
$$

$$
0.18889094144708\le F_J(0.1)\le2.826225879694.
$$

The previous moment-only upper endpoints were approximately $1.433834$ and $4.118831$. The improved upper bounds still diverge as frequency approaches zero, so they do not certify a finite diffusion coefficient. Reproduce them with `uv run research/ising-energy-diffusion/work/combine_abel_bound.py`.

There is a useful distinction between the stored least-squares primitives and a regularized primal optimizer. For an exact support-constrained minimizer of $\|j-\delta a\|^2$, its residual $r$ obeys $\langle\delta a,r\rangle=0$, hence $\operatorname{Re}\langle a,\delta r\rangle=0$. Choosing the naive partner $b=r/\eta$ in (4) therefore gives

$$
\mathcal P_\eta(a)-\mathcal D_\eta(r/\eta)
=\eta\|a\|^2+\eta^{-3}\|\delta r\|^2.
$$

If $\eta\|a\|^2$ remains of order one, this partner cannot close the primal-dual gap. The statement is about the exact unregularized minimizer; saved dyadic primitives satisfy its normal equations only approximately. It motivates optimizing the regularized objective itself or constructing an independent dual vector, rather than extrapolating the unregularized support curve as a certificate of a positive response limit.

## Constructive rate and certificate

Suppose a proved family of local primitives indexed by large $R$ satisfies

$$
\|a_R\|\leq A R^p,\qquad
\|j-\delta a_R\|\leq B R^{-q},\qquad p,q>0.
$$

Optimizing the sharp primal bound over $R$ gives

$$
f(\eta)\leq
A^{\frac{2q}{p+q}}B^{\frac{2p}{p+q}}
\left[
\left(\frac qp\right)^{\frac p{p+q}}
+\left(\frac pq\right)^{\frac q{p+q}}
\right]
\eta^{\frac{q-p}{p+q}}(1+o(1)),
\tag{14}
$$

where integer choices of $R$ only change the $o(1)$ term. Equal exponents give the bounded critical case $f\leq2AB+o(1)$. Faster residual decay, $q>p$, would instead force $f(\eta)\to0$. Slower residual decay, $q<p$, leaves an upper bound that diverges and makes no claim that the true response diverges.

For an exact finite positive limit, a sufficient constructive certificate is a local pair $a_\eta,b_\eta$ for every sufficiently small $\eta$ such that

$$
\mathcal P_\eta(a_\eta)\to c\in(0,\infty),\qquad
\|j-\delta a_\eta-\eta b_\eta\|=o(\sqrt\eta),\qquad
\|\delta b_\eta+\eta a_\eta\|=o(\sqrt\eta).
\tag{15}
$$

The gap identity then proves $f(\eta)\to c$ by squeezing. A positive dual bound and a bounded primal bound only prove positive liminf and finite limsup. A fixed finite-support pair cannot generally supply these all-scale statements.

The retained support-ten primitive in [local-current-corrector.md](local-current-corrector.md) supplies one point of the approximation problem and certified finite-$\eta$ upper bounds. Neither its residual nor its norm identifies the asymptotic product in (8). The required remaining advance is an explicit all-scale construction or analytic control of the global optimization problem, followed by the separate joint-limit estimate.
