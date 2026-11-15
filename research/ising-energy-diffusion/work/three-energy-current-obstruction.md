# Sharp obstruction for oriented triple-energy primitives

Date: 2026-11-15. The oriented, fully symmetrized three-energy ansatz cannot produce an improving first current corrector. Its exact optimal residual is already attained by a two-site primitive:

$$
\boxed{
\inf_{a\in\mathcal T_-\cap D(\delta)}
\frac{\|j_0-\delta a\|^2}{2}
=\frac{g^2}{g^2+h^2}
=\frac{7840000}{11112481}
\simeq0.7055130173000971.}
\tag{1}
$$

Here $\delta=i[H,\cdot]$, $j_0=YZ-ZY$, and $\mathcal T_-$ is the **Hilbert closure** of all the oriented triple-energy primitives defined below, including their overlapping contacts. The physical current is $J=gj_0$; replacing the trial primitive by $ga$ gives the identical normalized residual floor for $J$.

Equation (1) restricts this ansatz. It is not a lower bound on the actual current Drude weight. General local correctors already improve this restricted value, as recorded in [local-current-corrector.md](local-current-corrector.md). No conclusion about four-energy products or more general primitives is included.

## Triple convention

Use the specified symmetric density $e_x$ and its physical current

$$
\delta e_x=j_x-j_{x+1},\qquad
j_x=g(Y_xZ_{x+1}-Z_{x-1}Y_x).
$$

Define complete Hermitian symmetrization by

$$
\operatorname{Sym}(A,B,C)=\frac16\sum_{\pi\in S_3}A_{\pi(1)}A_{\pi(2)}A_{\pi(3)}
=\frac13\bigl[A\circ(B\circ C)+B\circ(C\circ A)+C\circ(A\circ B)\bigr],
$$

where $A\circ B=(AB+BA)/2$. In the zero-momentum fluctuation quotient put

$$
T_{r,s}=\operatorname{Sym}(e_0,e_r,e_{r+s}),\qquad
P_{r,s}=T_{r,s}-T_{s,r},\qquad r,s\geq0.
\tag{2}
$$

Individual $T_{r,s}$ are centered when needed before taking a fluctuation norm. The difference $P_{r,s}$ is automatically centered. Bond reflection exchanges $T_{r,s}$ and $T_{s,r}$, so $P_{r,s}$ is reflection odd and $P_{s,r}=-P_{r,s}$. Repeated factors and overlaps are included exactly; no separated-support approximation is used at a contact.

## Finite dual witness

Introduce the anchored words

$$
v=XY-YX,\qquad A=XZ-ZX,\qquad
R_3=XXZ-ZXX+YYZ-ZYY.
$$

Direct full-generator commutators give

$$
\delta j_0=2hA,\qquad
\delta A=2gv-2hj_0,\qquad
\delta v=-2gA+2R_3.
\tag{3}
$$

For $g\ne0$, define

$$
w=j_0+\frac hg v.
$$

Then

$$
\delta w=\frac{2h}{g}R_3,\qquad
\langle w,j_0\rangle=2,\qquad
\|w\|^2=\frac{2(g^2+h^2)}{g^2}.
\tag{4}
$$

The key exact statement is

$$
\boxed{\langle R_3,P_{r,s}\rangle=0\quad\text{for every }r,s\geq0.}
\tag{5}
$$

Its proof consists of an all-separation support lemma and six finite symbolic contacts.

### Support lemma

Every nonzero anchored Pauli word in $P_{r,s}$ has span at least $r+s-1$. Write $R=r+s$.

* If $r,s\geq2$, the three energy factors are disjoint. Each contributes a nonidentity letter; the leftmost letter lies at a site at most $1$ and the rightmost at a site at least $R$. The span is at least $R$.
* If $r=0$ and $R\geq2$, disjointness gives $T_{0,R}=e_0^2e_R$ and $T_{R,0}=e_0e_R^2$. The scalar contractions cancel modulo translations, so

    $$
    P_{0,R}=(e_0^2-\tau(e_0^2)I)e_R-e_0(e_R^2-\tau(e_R^2)I).
    $$

    Both remaining clusters are nonempty and give span at least $R$.
* If $r=1$ and $s\geq2$, the distant factor commutes with the overlapping pair. With $c_1=\tau(e_0e_1)$, the scalar contractions again cancel modulo translations:

    $$
    P_{1,s}=(e_0\circ e_1-c_1I)e_R-e_0(e_s\circ e_R-c_1I).
    $$

    In the first term the nonempty left cluster lies in $[0,2]$ and the right cluster in $[R,R+1]$. In the second they lie in $[0,1]$ and $[R-1,R+1]$. Both spans are at least $R-1$.
* Exchange $r,s$ for the other boundary. The remaining contacts have $R\leq2$ and satisfy the stated bound trivially.

Since $R_3$ has span three, this proves (5) whenever $r+s\geq5$. Antisymmetry leaves only the six contacts $r<s$ and $r+s\leq4$.

### Contact coefficient

The relevant exact Pauli coefficients of those six contacts are:

| $(r,s)$ | Coefficient of $XZ$ | Coefficient of $ZX$ | Coefficients of $XXZ,ZXX,YYZ,ZYY$ |
| --- | --- | --- | --- |
| $(0,1)$ | $-2gh/3$ | $2gh/3$ | All zero |
| $(0,2)$ | $-gh/2$ | $gh/2$ | All zero |
| $(0,3)$ | $0$ | $0$ | All zero |
| $(0,4)$ | $0$ | $0$ | All zero |
| $(1,2)$ | $-gh/4$ | $gh/4$ | All zero |
| $(1,3)$ | $0$ | $0$ | All zero |

In particular the smallest corner has no other terms:

$$
\boxed{P_{0,1}=-\frac{2gh}{3}A=-\frac g3\delta j_0.}
\tag{6}
$$

The table proves the remaining cases of (5). All complete contact expansions are retained in [the symbolic archive](three-energy-obstruction-check.json), so the omitted coefficients are not discarded in the calculation.

The current contact is real and nonzero at $h\ne0$. From (3), skew-adjointness gives the coefficient of $j_0$ in $\delta P$ as $-h\langle A,P\rangle$. Thus the only positive-orientation nonzero current contacts are

$$
\begin{array}{c|cc}
(r,s)&[j_0],\delta P_{r,s}&[v],\delta P_{r,s}\\\hline
(0,1)&4gh^2/3&-4g^2h/3\\
(0,2)&gh^2&-g^2h\\
(1,2)&gh^2/2&-g^2h/2.
\end{array}
\tag{7}
$$

All other coefficients in these two local directions vanish for $r<s$. Larger separations are excluded by the support lemma; the remaining short cases are in the table. The two columns satisfy the cancellation required by $w$. In particular, retaining only the physical-current term of a corner loses an equally necessary local contact.

## Sharp residual floor

Equation (5) gives $\langle\delta w,a\rangle=0$ for every $a\in\mathcal T_-$, by continuity of the inner product. For $a\in\mathcal T_-\cap D(\delta)$, skew-adjointness therefore implies

$$
\langle w,\delta a\rangle=-\langle\delta w,a\rangle=0.
$$

No graph-density assumption for the triple-energy span is needed. Consequently,

$$
\|j_0-\delta a\|^2
\geq\frac{|\langle w,j_0-\delta a\rangle|^2}{\|w\|^2}
=\frac{2g^2}{g^2+h^2}.
\tag{8}
$$

This lower bound is attained. Set $Q_*=g^2+h^2$ and

$$
a_*=-\frac{h}{2Q_*}A
=\frac{3}{4gQ_*}P_{0,1}.
$$

Using (3),

$$
j_0-\delta a_*=
\frac{g^2}{Q_*}j_0+\frac{gh}{Q_*}v
=\frac{g^2}{Q_*}w.
\tag{9}
$$

It saturates Cauchy–Schwarz in (8), proving (1). Its exact norm is

$$
\|a_*\|^2=\frac{h^2}{2Q_*^2},\qquad
\|j_0-\delta a_*\|^2=\frac{2g^2}{Q_*}.
$$

At $h=0$, the same formulas are regular: $w=j_0$, $\delta w=0$, $P_{0,1}=a_*=0$, and the normalized floor is one. Thus the result respects the exactly conserved current of the transverse-field chain. No division by $h$ is used in the argument.

## Relative continuity and boundary consequence

The proposed two-dimensional continuity complex does exist exactly. For all integer gaps for which the displayed local products are interpreted before common translation, define

$$
U_{r,s}=\operatorname{Sym}(j_0,e_r,e_{r+s})
-\operatorname{Sym}(e_0,j_{r+1},e_{r+s}),
$$

$$
V_{r,s}=\operatorname{Sym}(e_0,j_r,e_{r+s})
-\operatorname{Sym}(e_0,e_r,j_{r+s+1}).
$$

The Leibniz rule and common-translation identity give

$$
\boxed{\delta T_{r,s}=U_{r,s}-U_{r-1,s}+V_{r,s}-V_{r,s-1}.}
\tag{10}
$$

For example, the cross terms generated by the two finite differences are common translates of one another and cancel. No commutativity of overlapping factors is required because full symmetrization obeys the Leibniz rule.

Reflection sends $U_{r,s}$ to $V_{s,r}$. With $F_{r,s}=U_{r,s}-V_{s,r}$, the oriented complex is

$$
\boxed{\delta P_{r,s}=F_{r,s}-F_{r-1,s}-F_{s,r}+F_{s-1,r}.}
\tag{11}
$$

Finite wedge sums telescope to relative-boundary fluxes, but every resulting derivative remains orthogonal to $w$. If such an identity is written as $\delta a=j_0+B$, then necessarily $\langle w,B\rangle=-2$ and

$$
\|B\|\geq\frac{\sqrt2|g|}{\sqrt{g^2+h^2}}.
$$

In particular, $B$ cannot consist only of words of span greater than two: those are orthogonal to the two-site witness. A current-isolating corner must leave a compensating contact or another component with the same nonzero witness pairing. Sending the outer relative boundary to infinity does not remove this constraint.

## Norm scaling

The favorable static norm scaling of bulk triples does not evade the residual floor. For separated gaps $r,s,r',s'\geq4$, put

$$
c_0=1+(g^2+h^2)/2,\qquad c_{\pm1}=(g^2+h^2)/4,
\qquad c_m=0\ (|m|>1).
$$

Tracial clustering and ordered matching of the three disjoint energy factors give the Gram kernel

$$
\langle T_{r,s},T_{r',s'}\rangle
=\sum_t c_t c_{t+(r'-r)}c_{t+(r'-r)+(s'-s)}.
$$

Its two-dimensional Fourier symbol is

$$
s(\theta)s(\theta-\phi)s(\phi),\qquad
s(k)=1+(g^2+h^2)\cos^2(k/2)\in[1,\chi].
$$

Therefore finite separated coefficient families satisfy

$$
\|f\|_{\ell^2}^2
\leq\left\|\sum_{r,s}f_{r,s}T_{r,s}\right\|^2
\leq\chi^3\|f\|_{\ell^2}^2.
$$

For oriented coefficients on $r<s$, antisymmetric extension gives

$$
2\|f\|_{\ell^2}^2
\leq\left\|\sum_{r<s}f_{r,s}P_{r,s}\right\|^2
\leq2\chi^3\|f\|_{\ell^2}^2.
\tag{12}
$$

For instance, order-one weights on order $L^2$ separated gap pairs produce primitive norm of order $L$. Normalizing those weights by $L$ keeps the norm of order one. Regardless of the growth or normalization chosen, adding any contacts and bulk triples leaves the current residual bounded below by (8). In particular, no such family can achieve the first-corrector condition $\|j_0-\delta a_\eta\|=O(\sqrt\eta)$.

The best regularized primal bound restricted to this ansatz necessarily diverges: if $\mathcal P_\eta(a)=\eta\|a\|^2+\eta^{-1}\|j_0-\delta a\|^2$, then

$$
\lim_{\eta\downarrow0}\eta\inf_{a\in\mathcal T_-\cap D(\delta)}\mathcal P_\eta(a)
=\frac{2g^2}{g^2+h^2}.
$$

The lower bound follows from (8), and the fixed primitive $a_*$ proves the matching upper limit. This is a limitation of the restricted variational upper certificate, not a divergence theorem for the actual Abel response.

## Symbolic check and scope

[check_three_energy_obstruction.py](check_three_energy_obstruction.py) uses exact symbolic $g,h$ and the full infinite-volume Pauli commutator. Its 38 checks cover (3)–(7), every relevant contact, the attaining primitive and residual, and overlapping examples of the continuity identity. All checks pass. [The archive](three-energy-obstruction-check.json) retains full contact expansions, witness coefficients, norms, and the exact target-parameter floor.

Reproduce with:

```sh
uv run --no-project research/ising-energy-diffusion/work/check_three_energy_obstruction.py
```

The all-separation theorem uses the support proof, not extrapolation from the finite checks. The conclusion covers full symmetrization (2), all separations and their Hilbert closure, arbitrary coefficient choices, and arbitrary primitive norm growth. Higher-degree energy products, different ordering conventions with explicit commutator insertions, and general local primitives remain outside this conclusion. The diffusion proposition itself is unchanged and unresolved.
