# Resolvent perturbation criterion and its obstruction

Date: 2026-11-15. Status: proved conditional criterion and proved obstruction to a particular perturbation method. The target diffusion proposition remains unresolved. The entry was reread in full before this research batch. This note extends [the exact memory reduction](memory-kernel.md); it does not assume the long-time conclusion of that note.

## Result

A standard weighted-resolvent argument can convert a zero-momentum limiting-absorption bound into the required joint momentum-frequency limit. Its assumptions are stated precisely below and its proof is elementary.

For this chain, however, the natural version of that argument is impossible. Products of two widely separated energy densities form normalized zero-frequency Weyl sequences in the space orthogonal to the conserved energy. The momentum perturbation acts on those vectors with a norm bounded away from zero. Consequently no bounded factorization of that perturbation can simultaneously have a uniformly bounded sandwiched resolvent at zero frequency.

This is an obstruction to that full-operator perturbation method, not to diffusion and not to every possible limiting-absorption or resonance theorem. A bound restricted to the actual current response may still hold, and a Mourre argument uses different hypotheses.

## Fixed projection

Use the asymmetric density

\[
q_x=Z_xZ_{x+1}+gX_x+hZ_x,
\qquad
q=|ZZ\rangle+g|X\rangle+h|Z\rangle,
\qquad \|q\|^2=\chi.
\]

The uniformly controlled density-gauge change in the preceding note makes its hydrodynamic limit equivalent to the specified symmetric density's limit. In the common anchored-Pauli Hilbert space let

\[
P=|q\rangle\langle q|/\chi,\quad Q=1-P,
\quad \mathcal H_Q=Q\mathcal H,
\quad K_0=L_0|_{\mathcal H_Q}.
\]

Since \(L_0q=0\), this restriction is self-adjoint. The momentum-dependent compressed generator is

\[
K_k=K_0+V(k),\qquad
V(k)=Q\bigl[(e^{-ik}-1)B+(e^{ik}-1)B^\dagger\bigr]Q,
\tag{1}
\]

where

\[
B|Xu\rangle=2i|ZYu\rangle,\quad
B|Yu\rangle=-2i|ZXu\rangle,\quad B|Zu\rangle=0.
\]

Its first derivative is

\[
V_1=V'(0)=Q\,i(B^\dagger-B)\,Q.
\tag{2}
\]

For \(u=|ZY\rangle\), which is orthogonal to \(q\), the memory function for this density gauge is

\[
M_q(k,\eta)=\frac{4g^2}{\chi}
\langle u,(\eta-iK_k)^{-1}u\rangle,
\qquad \eta>0.
\tag{3}
\]

In particular the exact energy resolvent is

\[
\int_0^\infty e^{-\eta t}\frac{S_q(k,t)}{\chi}\,dt
=\frac1{\eta+4\sin^2(k/2)M_q(k,\eta)}.
\tag{4}
\]

The original proposition is equivalent to \(M_q(k,k^2z)\to D\in(0,\infty)\) for every \(z>0\).

## Sufficient factorization theorem

Let \(\mathcal K\) be an auxiliary Hilbert space and \(G:\mathcal H_Q\to\mathcal K\) a bounded operator. Suppose the following conditions hold for all sufficiently small real \(k\):

1. The perturbation factors as

    \[
    V(k)=G^\dagger W(k)G,\qquad
    W(k)=W(k)^\dagger,\qquad \|W(k)\|\le c|k|.
    \tag{5}
    \]

2. The current vector satisfies \(u=G^\dagger v\) for some fixed \(v\in\mathcal K\).

3. The zero-momentum sandwiched resolvent has the uniform bound

    \[
    F_0(\eta)=G(\eta-iK_0)^{-1}G^\dagger,
    \qquad
    \sup_{0<\eta\le\eta_0}\|F_0(\eta)\|\le C.
    \tag{6}
    \]

4. The scalar zero-frequency limit exists and is strictly positive:

    \[
    D=\frac{4g^2}{\chi}
    \lim_{\eta\downarrow0}\langle v,F_0(\eta)v\rangle
    \in(0,\infty).
    \tag{7}
    \]

Then the target diffusion proposition follows. In fact,

\[
\left|M_q(k,\eta)-M_q(0,\eta)\right|
\le \frac{4g^2}{\chi}\|v\|^2
\frac{C^2c|k|}{1-Cc|k|}
\tag{8}
\]

uniformly in \(0<\eta\le\eta_0\), whenever \(Cc|k|<1\). Taking \(\eta=k^2z\) then proves the required joint limit.

To prove (8), the resolvent identity gives

\[
F_k=F_0+iF_0W(k)F_k
=(1-iF_0W(k))^{-1}F_0.
\]

The inverse exists by (6) and a Neumann series, with norm at most \((1-Cc|k|)^{-1}\). Therefore

\[
\|F_k-F_0\|
\le\frac{C^2c|k|}{1-Cc|k|}.
\]

The current factorization and (3) prove (8). Only a scalar boundary limit is needed in (7); convergence of the full operator \(F_0(\eta)\) as \(\eta\downarrow0\) is unnecessary. All uncontrolled analytic input is at zero momentum in (6)–(7), while (5) is a separate algebraic condition. Thus this theorem is more specific than assuming the joint scalar limit itself.

## Support weight

Let \(N\) be the support length of an anchored Pauli word and let

\[
\mathcal H_s=\{a:\|(1+N)^sa\|<\infty\},\qquad
G_s=(1+N)^{-s},\quad s>0.
\]

A usual weighted limiting-absorption bound is the boundedness of

\[
G_s(\eta-iK_0)^{-1}G_s:
\mathcal H\longrightarrow\mathcal H.
\]

In weighted-space language it controls the resolvent from \(\mathcal H_s\) to \(\mathcal H_{-s}\). To use the perturbation theorem, the perturbation must in turn act from \(\mathcal H_{-s}\) to \(\mathcal H_s\): it needs two weights of smoothing.

The boundary operator does not have that property. For a normalized word \(|Xu\rangle\) of length \(n\),

\[
\left|\langle ZYu|G_s^{-1}BG_s^{-1}|Xu\rangle\right|
=2(n+2)^s(n+1)^s\longrightarrow\infty.
\tag{9}
\]

Projection away from \(q\) affects only short words and does not change this conclusion. Exponential support weights fail more strongly. More generally, any diagonal weight \(w(N)\to0\) gives the divergent matrix element \(2/[w(n+1)w(n)]\).

The operator \(B\) is bounded on each individual \(\mathcal H_s\), because it changes support length by only one. That preservation of weighted spaces is weaker than the smoothing needed by (5). Treating the two properties as interchangeable would give an invalid resolvent proof.

Weights depending only on the number of nonidentity Pauli factors have a different problem: widely separated products of two energies have at most four nonidentity factors. Such weights do not suppress the slow vectors constructed next, so their sandwiched resolvent cannot be uniformly bounded at zero.

## Energy-pair Weyl sequence

The fixed-density continuity equation is

\[
\delta q_x=j_x^{(q)}-j_{x+1}^{(q)},\qquad
j_x^{(q)}=-2gZ_{x-1}Y_x,\qquad \delta=iL_0.
\tag{10}
\]

For a finitely supported sequence \(f\) on \(r\ge4\), define

\[
v_f=\frac1\chi\sum_r f_rq_0q_r,
\qquad d_r=f_r-f_{r+1}.
\tag{11}
\]

The products in (11) have disjoint local energy blocks. In the anchored-Pauli basis products with different \(r\) are orthogonal: their two blocks' starting separation is different, and their nonidentity endpoints fix their anchor. Their squared norms are \(\chi^2\). Therefore

\[
\|v_f\|^2=\sum_r|f_r|^2,\qquad v_f\perp q.
\tag{12}
\]

At zero momentum a common translation is the identity. Applying (10) to the product and reindexing gives

\[
\delta v_f=\frac1\chi\sum_r d_r
\left(j_0^{(q)}q_r-q_0j_{r+1}^{(q)}\right).
\tag{13}
\]

The nonzero \(d_r\) can start at \(r=3\), which still leaves the blocks disjoint. All vectors in the two families in (13) are mutually orthogonal. Each vector in the first family, after anchoring, has its unique \(Y\) at position one; each vector in the second has its unique \(Y\) at position \(r+1\ge4\). Within either family the distant block separation distinguishes different \(r\). Each vector has squared norm \(4g^2\chi\). Hence the exact identity is

\[
\boxed{\|K_0v_f\|^2=\frac{8g^2}{\chi}
\sum_r|f_r-f_{r+1}|^2.}
\tag{14}
\]

For example,

\[
f_N(r)=N^{-1/2}\mathbf1_{\{4,\ldots,N+3\}}(r)
\]

gives

\[
\|v_N\|=1,\qquad v_N\rightharpoonup0,
\qquad \|K_0v_N\|^2=\frac{16g^2}{\chi N}\longrightarrow0.
\tag{15}
\]

Thus zero is in the essential spectrum of the energy-orthogonal generator. This conclusion uses exact conservation and locality; it does not assume diffusion. It excludes a spectral gap on this whole orthogonal space.

## Boundary channel

Let \(\Pi_B\) project onto the direct sum of the domain and range of \(B\): words beginning with \(X\) or \(Y\), and words beginning with \(ZX\) or \(ZY\). Among the terms in \(q_0q_r\), only \(gX_0q_r\) lies in this channel, so

\[
\Pi_Bv_f=\frac g\chi\sum_r f_rX_0q_r,
\qquad
\boxed{\|\Pi_Bv_f\|^2=\frac{g^2}{\chi}\|f\|_2^2.}
\tag{16}
\]

The boundary perturbation therefore acts nontrivially on arbitrarily slow normalized vectors. In particular, \(B^\dagger v_f=0\), \(Q Bv_f=Bv_f\), and

\[
\boxed{\|V_1v_f\|=\frac{2|g|}{\sqrt\chi}\|f\|_2.}
\tag{17}
\]

For the natural bounded factorization with \(G=\Pi_BQ\), the zero-momentum bound (6) is false. A quantitative lower bound follows without estimating time decay. Put \(c_0=g^2/\chi\), \(u_N=\Pi_Bv_N/\sqrt{c_0}\), and

\[
A_\eta=\eta+K_0^2/\eta.
\]

The vectors \(u_N\) are normalized and lie in \(\mathcal H_Q\). Weighted Cauchy–Schwarz gives

\[
\langle u_N,A_\eta^{-1}u_N\rangle
\ge\frac{|\langle u_N,v_N\rangle|^2}
{\langle v_N,A_\eta v_N\rangle}
=\frac{c_0}{\eta+\|K_0v_N\|^2/\eta}.
\tag{18}
\]

Since

\[
A_\eta^{-1}
=\operatorname{Re}(\eta-iK_0)^{-1},
\]

sending \(N\to\infty\) at fixed \(\eta>0\) yields

\[
\boxed{
\left\|\Pi_BQ\operatorname{Re}(\eta-iK_0)^{-1}Q\Pi_B\right\|
\ge\frac{g^2}{\chi\eta}.}
\tag{19}
\]

The divergence is of the same order as the elementary unweighted resolvent bound. No estimate with a smaller power of \(\eta^{-1}\) can hold in this full channel.

## General factorization obstruction

The failure extends beyond diagonal support weights and the particular choice \(\Pi_B\). Suppose bounded operators \(G:\mathcal H_Q\to\mathcal K\) and \(J:\mathcal K\to\mathcal K\) factor the linear perturbation as

\[
V_1=G^\dagger JG.
\tag{20}
\]

Equation (17) implies

\[
\|Gv_N\|
\ge\frac{2|g|}{\sqrt\chi\,\|G\|\,\|J\|}
=:c_*>0.
\tag{21}
\]

For each \(N\), take the unit auxiliary vector \(a_N=Gv_N/\|Gv_N\|\). Apply the same Cauchy–Schwarz argument to \(G^\dagger a_N\) and \(v_N\):

\[
\langle a_N,G A_\eta^{-1}G^\dagger a_N\rangle
\ge\frac{\|Gv_N\|^2}
{\eta+\|K_0v_N\|^2/\eta}.
\]

Taking \(N\to\infty\) gives

\[
\boxed{
\left\|G\operatorname{Re}(\eta-iK_0)^{-1}G^\dagger\right\|
\ge c_*^2/\eta.}
\tag{22}
\]

Therefore a bounded factorization of \(V_1\) and a uniform bound (6) cannot both hold. The same conclusion follows from a factorization of \(V(k_*)\) at any fixed sufficiently small nonzero \(k_*\): its action on \(v_N\) has norm \(2|e^{-ik_*}-1||g|/\sqrt\chi\), again independent of \(N\). Thus the sufficient theorem's assumptions (5) and (6) are incompatible for this full momentum perturbation, even if \(W(k)\) is not differentiable.

## Consequence for further research

The full-operator weighted Neumann-series method is closed off by (22). Increasing the support weight or merely assuming a stronger decay estimate in that same channel cannot repair it: the estimate would contradict explicit vectors.

This does not show that the scalar current resolvent diverges. The vectors \(v_N\) escape to large relative separation and have exactly zero overlap with every fixed short-range current vector. Operator norm and a fixed-vector spectral density test different questions. Nor does the argument rule out a Mourre theorem based on a conjugate operator: such a theorem controls perturbations by commutator regularity rather than by the bounded sandwich factorization (20).

A viable continuation must exploit the current's small overlap with composite slow modes, resolve the latter in a multichannel or multiscale argument, or obtain a perturbed limiting-absorption estimate by another mechanism. The constructive advance here is the explicit family (11)–(17), which any proposed uniform mixing argument must accommodate.

## Exact convention check

[The executable calculation](check_energy_pair.py) checks the finite signed sequence \((f_4,\ldots,f_8)=(1,-2,0,3,-1)\) using rational arithmetic and infinite-volume anchored Pauli strings. It compares the generic commutator against (13), checks the norms (12), (14), (16), and (17), and differentiates the momentum phases of the generic bond commutator directly to check the sign and translation convention in \(V_1\). Run it with:

```sh
uv run research/ising-energy-diffusion/work/check_energy_pair.py
```

The retained [result](energy-pair-check.json) reports `PASS`, \(\|f\|_2^2=15\), and \(\|\Delta f\|_2^2=40\). This finite check substantiates the algebraic conventions; the all-support argument and the limiting obstruction are the derivations above.
