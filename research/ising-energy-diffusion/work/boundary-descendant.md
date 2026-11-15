# Bounded boundary gauge for the descendant source

Date: 2026-11-15. Status: exact Ising identities and a conditional reduction of the [second-corrector theorem](vertex-corrector-transfer.md). The required descendant spectral estimate is not proved.

## Result

The actual momentum vertex is equivalent, up to a bounded change of basis, to a first-letter transverse-field rotation. Let \(\Gamma\) project onto anchored Pauli words beginning with \(X\) or \(Y\). Then

\[
\boxed{V=[\Gamma,\delta_0]+\mathsf T,}
\qquad
\mathsf T|Yw\rangle=-2g|Zw\rangle,
\quad
\mathsf T|Zw\rangle=-2g|Yw\rangle,
\quad
\mathsf T|Xw\rangle=0.
\tag{1}
\]

The operator \(\mathsf T\) preserves support and has norm \(2g\). For the actual source \(u=ZY\), \(\Gamma u=0\). Every corrector \(u-\delta_0a_\eta=r_\eta\) therefore satisfies

\[
\boxed{Va_\eta=\mathsf Ta_\eta-\delta_0\Gamma a_\eta-\Gamma r_\eta.}
\tag{2}
\]

The commutator piece is a controlled coboundary; the residual term matters on exceptionally small frequency windows and must not be dropped.

An exact unitary gauge removes that error term from a direct transfer argument. It changes the first source from \(u\) to \(v=YZ+hY\), but the corrector \(a'_\eta=-a_\eta-X/2\) has residual \(-r_\eta\) and **the same \(\mathsf T\) descendant up to sign**. Thus the next sufficient dynamical input can be stated solely for \(\mathsf Ta_\eta\), without introducing an additional unknown source.

## Boundary algebra

Use the common anchored-word Hilbert space and full self-adjoint generator \(L_0\), with \(\delta_0=iL_0\). The left boundary operator obeys

\[
B|Xw\rangle=2i|ZYw\rangle,\qquad
B|Yw\rangle=-2i|ZXw\rangle,
\qquad B|Zw\rangle=0.
\]

Its range begins with \(Z\), whereas its initial space begins with \(X\) or \(Y\). Hence

\[
[\Gamma,B]=-B,\qquad [\Gamma,B^\dagger]=B^\dagger,
\qquad i[\Gamma,B+B^\dagger]=V.
\tag{3}
\]

Let \(\mathsf F\) be the transverse-field commutator acting on the first letter:

\[
\mathsf F|Yw\rangle=2ig|Zw\rangle,\qquad
\mathsf F|Zw\rangle=-2ig|Yw\rangle,\qquad
\mathsf F|Xw\rangle=0.
\tag{4}
\]

Every other term in \(L_0-(B+B^\dagger)-\mathsf F\) commutes with \(\Gamma\). The longitudinal field exchanges first letters \(X,Y\), leaving their joint subspace invariant. Ising terms preserve that subspace except for the left extension/contraction already included in \(B+B^\dagger\). Terms away from the left endpoint leave its letter unchanged. These statements also cover one-site words and the contractions of two-site words.

Therefore \(\mathsf T=-i[\Gamma,\mathsf F]\) gives precisely (1). All commutators in (1) are bounded. The identity extends from local words to the generator domain, and \(\Gamma\) preserves that domain. In particular applying \(\delta_0\) to \(\Gamma a_\eta\) in (2) is legitimate.

The boundary partial-isometry algebra also gives

\[
\mathsf F^2=\mathsf T^2=4g^2P_{YZ},\qquad
\mathsf F\mathsf T+\mathsf T\mathsf F=0,
\]

where \(P_{YZ}\) selects words beginning with \(Y\) or \(Z\).

## Descendant comparison on a wedge

Assume the first critical estimate

\[
\eta\|a_\eta\|^2+\eta^{-1}\|r_\eta\|^2\le C_1.
\tag{5}
\]

For \(m_w(\rho)=\langle w,\rho(\rho^2+L_0^2)^{-1}w\rangle\), positivity and the square-root triangle inequality give from (2)

\[
\boxed{
\eta m_{Va_\eta}(\rho)
\le3\eta m_{\mathsf Ta_\eta}(\rho)
+3C_1\left(\rho+\frac{\eta^2}{\rho}\right).}
\tag{6}
\]

Indeed \(m_{\delta_0b}(\rho)\le\rho\|b\|^2\), while \(m_z(\rho)\le\rho^{-1}\|z\|^2\). Since \(\Gamma\) is a contraction, these bounds apply to the last two terms of (2).

Consequently a bound on \(\eta m_{\mathsf Ta_\eta}(\rho)\) transfers to the original descendant uniformly on

\[
0<\eta\le\eta_0,\qquad \eta^2\le\rho\le\rho_0.
\tag{7}
\]

For example \(\rho_0\le1\) makes the extra term at most \(6C_1\). This is not a full-axis equivalence: the error \(\eta^2/\rho\) is unbounded when \(\rho\ll\eta^2\). In particular a small residual could still generate a small invariant descendant component, which an all-\(\rho\) condition would detect.

The wedge contains the parameters used in the second-corrector transfer. With observation time \(\mathcal T\ge1\), \(s=2|\sin(k/2)|\le1\),

\[
\eta=\mathcal T^{-1}+s^{3/2},\qquad
\rho=2/\mathcal T+2s,
\]

one has \(\eta^2\le2/\mathcal T^2+2s^3\le\rho\). Thus a bound on the simpler source only on (7) suffices for the stated \(o(|k|^{-7/4})\) freezing proof through (6).

## Exact unitary gauge

The same algebra provides a direct formulation without the comparison error in (6). Put

\[
U_k=e^{-ik\Gamma},\qquad
\widetilde L_k=U_kL_kU_k^\dagger.
\]

Using (3) in the exact family \(L_k=L_0+(e^{-ik}-1)B+(e^{ik}-1)B^\dagger\), the two boundary phases cancel. Only (4) rotates:

\[
\boxed{
\widetilde L_k=L_0+\sin k\,\mathsf T
+(\cos k-1)\mathsf F.}
\tag{8}
\]

This keeps the exact cosine vertex; it does not linearize the family. The new first derivative is \(\mathsf T\), and the new second derivative is \(-\mathsf F\). Also \(U_ku=u\), so full-generator resolvent matrix elements in \(u\) are exactly unchanged. A compressed energy projection must be transformed along with the generator; (8) alone does not identify two fixed-projection bath resolvents.

For \(q=ZZ+gX+hZ\),

\[
U_kq=q+g(e^{-ik}-1)X,
\qquad \|U_kp-p\|=\frac{gs}{\sqrt\chi},
\quad p=q/\sqrt\chi.
\tag{9}
\]

Thus replacing the transformed energy vector \(U_kp\) by \(p\) changes its correlation uniformly in time by at most \(2gs/\sqrt\chi\). Similarly,

\[
\|e^{itL_k}p-p\|
\le\|e^{it\widetilde L_k}p-p\|+\frac{2gs}{\sqrt\chi}.
\tag{10}
\]

The changed first source must be kept explicitly. Define the unnormalized vector

\[
v=YZ+hY,\qquad \|v\|^2=1+h^2.
\]

The exact signs are

\[
Vq=2gu,\qquad
\delta_0\Gamma q=-2g(YZ+ZY+hY),
\]

\[
\boxed{\mathsf Tq=Vq+\delta_0\Gamma q=-2gv,\qquad
\mathsf Fq=-2igv.}
\tag{11}
\]

Consequently

\[
\widetilde L_kp
=-\frac{2ig}{\sqrt\chi}(e^{-ik}-1)v,
\]

whose scalar coefficient has squared modulus \((4g^2/\chi)s^2\). The normalization change is in the explicitly unnormalized source \(v\).

## The rotated source has the same descendant

The local field identity

\[
\delta_0X=-2(YZ+ZY+hY)
\]

gives

\[
v=-u-\frac12\delta_0X.
\]

For the selected original family, choose

\[
\boxed{a'_\eta=-a_\eta-X/2.}
\]

Then

\[
\boxed{v-\delta_0a'_\eta=-r_\eta,
\qquad \mathsf Ta'_\eta=-\mathsf Ta_\eta,}
\tag{12}
\]

because \(\mathsf TX=0\). No second unknown dynamical source appears. The first critical constant changes only by a bounded local primitive:

\[
\eta\|a'_\eta\|^2+\eta^{-1}\|r_\eta\|^2
\le\left(\sqrt{C_1}+\frac{\sqrt{\eta_0}}2\right)^2
=:C'_1.
\tag{13}
\]

The family \(a'_\eta\) need not be energy orthogonal. That restriction is unnecessary for the integrated Duhamel identity or its norm bound. If it is imposed, projecting \(a'_\eta\) off \(q\) changes its \(\mathsf T\) descendant only by the known source \(-g^2v/\chi\), whose initial critical cost is controlled by (13).

Suppose now, only on a small wedge (7),

\[
\boxed{\eta m_{\mathsf Ta_\eta}(\rho)\le C_T.}
\tag{14}
\]

At its lower endpoint \(\rho=\eta^2\), this implies the precise invariant-weight restriction

\[
\|P_0\mathsf Ta_\eta\|^2\le C_T\eta.
\]

Equation (2) then gives \(\|P_0Va_\eta\|^2\le2(C_T+C_1)\eta\). These weights may be nonzero at each fixed \(\eta\); the wedge condition is genuinely weaker than an all-frequency condition forcing them to vanish exactly.

For the rotated family,

\[
\widetilde W_k=(\widetilde L_k-L_0)/s
=\operatorname{sgn}(k)\cos(k/2)\mathsf T-\frac s2\mathsf F,
\qquad \|\widetilde W_k\|=2g,
\]

and its difference from \(\operatorname{sgn}(k)\mathsf T\) has norm at most \(2gs\). Apply the fixed-vertex integrated argument to the source \(v\) and family (12). With

\[
\eta=\mathcal T^{-1}+s^{3/2},\qquad
\rho=2/\mathcal T+2gs,
\]

the actual \(g=7/5\ge1\) ensures \(\rho\ge\eta^2\) when \(\mathcal T\ge1\) and \(s\le1\). One obtains

\[
\begin{aligned}
\|e^{i\mathcal T\widetilde L_k}p-p\|
\le\sqrt{\frac{4g^2}{\chi}}\Big[&
(3\sqrt{C'_1}+2\sqrt{C_T})s\sqrt{\mathcal T}\\
&+(\sqrt{C'_1}+2\sqrt{gC_T})s^{7/4}\mathcal T
+2g\sqrt{C'_1}s^{9/4}\mathcal T\Big].
\end{aligned}
\tag{15}
\]

For completeness, the second-source estimate before substitution contains

\[
2s\sqrt{C_T/\eta}\sqrt{\mathcal T+gs\mathcal T^2}
\]

inside the first integrated-current bound. The last term of (15) retains the exact-gauge cosine remainder. Bounds \(\eta^{-1/2}\le\sqrt{\mathcal T}\), \(\eta^{-1/2}\le s^{-3/4}\), and \(\sqrt\eta\le\mathcal T^{-1/2}+s^{3/4}\) yield (15).

Equations (10) and (15) prove the same compact-uniform freezing conclusion at \(\mathcal T=o(s^{-7/4})\). This direct proof does not assume the full-axis comparison of \(Va_\eta\) and \(\mathsf Ta_\eta\). The wedge condition (14) remains a sufficient unproved dynamical estimate, not a consequence of the boundary algebra.

## Canonical family and known slow packets

For the canonical first corrector

\[
a_\eta=-\delta_0(\eta^2+L_0^2)^{-1}u,
\qquad r_\eta=\eta^2(\eta^2+L_0^2)^{-1}u,
\]

\(a_\eta\) has even linear \(Y\) parity. Both \(Va_\eta\) and \(\mathsf Ta_\eta\) therefore have odd parity. They are exactly orthogonal to the separated energy-product pair and triple vectors used in the existing full-bath obstruction. Symmetric spectral-window projections of \(L_0\) commute with this parity, so the orthogonality remains true after such a projection. Those particular even-parity slow vectors do not test the descendant condition.

This is not a decay estimate. The surviving current-energy channel in [the even-source note](even-pair-source.md) also has odd \(Y\) parity and is not removed. Nor does the earlier even-pair source \(WRj\) coincide with the present descendant: the canonical corrector keeps the time-antisymmetric, even-\(Y\) part of the initial resolvent before the vertex acts.

The initial family is not unique. With physical symmetric current \(j=g(YZ-ZY)\), bond vector \(P=ZZ\), and \(F_\eta=(\eta^2+L_0^2)^{-1}\), reflection gives

\[
u_-=-j/(2g),\qquad u_+=\delta_0P/(4g),
\]

\[
a_\eta=a_{\eta,-}
+\frac{(1-\eta^2F_\eta)QP}{4g},
\qquad a_{\eta,-}=-\delta_0F_\eta u_-.
\]

The alternative family \(\widetilde a_\eta=a_{\eta,-}+QP/(4g)\) has exact first cost

\[
m_{u_-}(\eta)+\frac{\eta(g^2+h^2)}{16g^2\chi},
\]

and the particularly simple original-vertex descendant

\[
\boxed{V\widetilde a_\eta=Va_{\eta,-}-\frac{u}{2\chi}.}
\tag{16}
\]

Thus bounded initial response reduces the original descendant condition for this permitted family to the symmetric-current odd-reflection part plus a known controlled source. It is a different selected family, not an equivalence asserted for the canonical optimizer.

## Invariant transition

An all-\(\rho\) condition still imposes exact invariant orthogonality. If \(P_0\) denotes the full invariant projection, define

\[
\mathcal T_\eta=P_0VL_0F_\eta VP_0.
\]

Since \(Vq=2gu\), the canonical original descendant obeys

\[
\boxed{P_0Va_\eta=-\frac{i}{2g}\mathcal T_\eta q.}
\tag{17}
\]

The initial critical bound forces \(P_0u=0\). It also gives \(P_0V_2q=0\), because \(V_2q=2igu\). Therefore the original cosine vertex cannot cancel a nonzero regularized second-order invariant transition (17). Its diagonal matrix element in \(q\) vanishes by \(Y\) parity, but off-diagonal invariant transitions have not been excluded.

Condition (14) does not require exact disappearance of every such component at each fixed \(\eta\): its lower endpoint \(\rho\ge\eta^2\) permits sufficiently small invariant weight. The direct transfer argument needs only the displayed parameter range. This distinction is essential; neither energy orthogonality nor the bounded gauge proves a full-axis descendant estimate.

## Remaining question

The bounded unitary gauge removes operator-support growth from the momentum vertex and preserves the relevant descendant after an explicit local change of first corrector. The unresolved estimate is now the source-specific weighted low-frequency control of the first-letter flip \(\mathsf Ta_\eta\), on the wedge required by the transfer proof. It is narrower than full-bath mixing and avoids one unnecessary canonical-family component, but it has not been established for this Hamiltonian.

The [two-channel sharpness example](second-vertex-counterexample.md) satisfies even the stronger full-axis second-source condition and still has nontrivial motion at \(k^{-7/4}\). Hence this boundary reduction supplies a concrete Ising-specific target without making two controlled corrector levels sufficient for diffusion. The example does not have the present Pauli-word algebra.

The subsequent [balanced descendant reduction](balanced-descendant.md) removes a reflection-preserving part of this first-letter vertex. A positive modified-span Ward identity shows what extra canonical restriction that part would impose. The narrower physical target is now the endpoint difference \(\mathsf T_-\) acting on a first corrector for the symmetric current, with the moving density and second vertex retained exactly.
