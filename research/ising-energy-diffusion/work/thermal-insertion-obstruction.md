# Thermal insertion and the separated channel

Date: 2026-11-15. Status: exact channel identities and an obstruction to bounding the channel through a scalar thermal insertion. The target diffusion proposition and the low-frequency size of the actual propagated current-energy channel remain unresolved. The entry was read in full for this batch.

## Result

Let \(q_x=Z_xZ_{x+1}+gX_x+hZ_x\), \(b_x=-2gZ_xY_{x+1}\), and let \(J\) denote the symmetric total current. The surviving current-energy channel from [the even-source decomposition](even-pair-source.md) has basis vectors

\[
C_r=\frac1\chi\bigl(b_0q_{r+1}+q_0b_r\bigr),\qquad r\ge4.
\]

Write \(S_N=\{J_N,H_N\}/2\) on a periodic ring and define the linear thermal-insertion functional on a local density \(a\) by

\[
\Phi(a)=\lim_{N\to\infty}\frac1N\tau_N(S_N A_N),
\qquad A_N=\sum_xT^xa.
\tag{1}
\]

Using \(\tau_N(A_N^\dagger S_N)\) instead gives the conjugate functional and the same bounds. For the actual channel,

\[
\boxed{
\langle C_r,C_s\rangle=\kappa\delta_{rs},\quad
\kappa=\frac{8g^2}{\chi},\qquad
\Phi(C_r)=\lambda=4g^2.}
\tag{2}
\]

Consequently a thermal insertion sums the channel coefficients with a constant weight. It does not measure their \(\ell^2\) norm. In fact it is discontinuous, and not closable, on the local-density fluctuation space. It is not bounded by any fixed Liouvillian graph norm either. Finite-rank contact subtractions cannot repair this failure.

## Channel calculation

The families \(b_0q_{r+1}\) and \(q_0b_r\) are mutually orthogonal, including across the two orientations: the unique \(Y\) is in the left packet for the first family and in the right packet for the second. Each vector has squared norm \(4g^2\chi\). Different separations have distinct anchored Pauli words. This proves the norm identity in (2).

For the thermal insertion, a current-energy product at large separation has a unique assignment of its \(Y\)-containing packet to the current. The current overlap is

\[
\langle b,j\rangle
=\langle-2gZY,g(YZ-ZY)\rangle=2g^2.
\]

The distant energy packet contributes \(\chi\). Both orientations in \(C_r\) contribute \(2g^2\chi\), and the factor \(\chi^{-1}\) gives \(\Phi(C_r)=4g^2\). The supports are disjoint, so their anticommutator has no ordering correction. This argument concerns the limit in (1), where the ring exceeds every fixed packet support.

Thus, for every finitely supported coefficient sequence,

\[
\left\|\sum_rf_rC_r\right\|^2=\kappa\sum_r|f_r|^2,
\qquad
\Phi\!\left(\sum_rf_rC_r\right)=\lambda\sum_rf_r.
\tag{3}
\]

## Discontinuity and graph norm

For integers \(L\ge4\), take

\[
a_L=\frac1{\lambda L}\sum_{r=L}^{2L-1}C_r.
\]

Equation (3) gives

\[
\boxed{
\Phi(a_L)=1,\qquad
\|a_L\|^2=\frac1{2g^2\chi L}\longrightarrow0.}
\tag{4}
\]

Every \(a_L\) is a local density of finite support. Therefore the graph of the thermal functional contains a sequence converging to \((0,1)\), which rules out a bounded extension and rules out closability on its dense local-density domain.

The same conclusion holds in the current's reflection-odd sector. The formal insertion \(S_N\) is reflection odd, so \(\Phi(\Pi_-a)=\Phi(a)\). Replacing \(a_L\) by \(\Pi_-a_L\) leaves its thermal value unchanged and can only reduce its norm.

This obstruction is stronger than lack of a Hilbert-norm bound. For every fixed nonnegative integer \(m\),

\[
\boxed{\|K_0^m a_L\|=O_m(L^{-1/2})\longrightarrow0.}
\tag{5}
\]

To see this, expand each nested commutator by the Leibniz rule. At fixed order \(m\), it acts separately on two packets of bounded support once their separation exceeds a constant depending on \(m\). The result is a finite list of fixed left and right Pauli clusters with separation \(r\) shifted by bounded offsets. Every fixed output pattern defines a bounded isometric shift of the separation sequence. Equivalently, the Gram matrix indexed by \(r\) has finite bandwidth and bounded entries depending on \(m\), but not on \(L\). Thus

\[
\left\|K_0^m\sum_rf_rC_r\right\|\le c_m\|f\|_2
\]

for sufficiently separated packets. The coefficients in \(a_L\) have \(\ell^2\) norm \(1/(\lambda\sqrt L)\), proving (5). No fixed-order commutator can remove an entire nontrivial separated packet into the identity.

It follows that no bound of the form

\[
|\Phi(a)|\le C\sum_{m=0}^{M}\|K_0^m a\|
\tag{6}
\]

can hold for any fixed finite \(M\). In particular, finitely many dynamical moment bounds cannot make the thermal insertion relatively bounded with respect to the generator. This does not rule out useful bounds on a specially restricted orbit such as \((\eta-iK_0)^{-1}j\); that would require additional information about that orbit.

## Separation weight

The exact regularity cost is visible on this channel. Give its coefficients the weighted norm

\[
\left\|\sum_rf_rC_r\right\|_s^2
=\kappa\sum_{r\ge4}(1+r)^{2s}|f_r|^2.
\]

The functional norm is

\[
\|\Phi\|_s^2
=\frac{\lambda^2}{\kappa}
\sum_{r\ge4}(1+r)^{-2s}
=2g^2\chi\sum_{r\ge4}(1+r)^{-2s}.
\tag{7}
\]

Therefore

\[
\boxed{\Phi\text{ is bounded on this weighted channel if and only if }s>1/2.}
\tag{8}
\]

At \(s=1/2\), the divergence is logarithmic. The weights here describe separation; ordinary Pauli support-length weights are comparable on this two-packet subspace and have the same threshold. In relative-momentum language, the thermal insertion evaluates the Fourier amplitude at momentum zero. Such point evaluation is not bounded on an unweighted \(L^2\) space.

Even when a thermal insertion is finite, it cannot bound the channel norm in the reverse direction. For example, any two distinct separations give a unit vector

\[
v_{r,s}=\frac{C_r-C_s}{\sqrt{2\kappa}},
\qquad \Phi(v_{r,s})=0.
\tag{9}
\]

Yet \(\|\mathcal C^\dagger v_{r,s}\|=\sqrt\kappa\), where \(\mathcal C f=\sum_rf_rC_r\). A scalar thermal derivative can cancel between separations while the \(\ell^2\) current-energy channel remains nonzero.

## Contact subtraction

The finite-rank contact vectors in the transformed second vertex have support at most two. For all sufficiently large \(L\), they are exactly orthogonal to \(a_L\). Hence subtracting those contacts leaves the discontinuity (4) unchanged. More generally, every fixed bounded functional tends to zero on \(a_L\), while \(\Phi(a_L)=1\).

This excludes a repair by a bounded static contact subtraction. It does not exclude cancellations between fully propagated scalar curvature terms: such cancellations involve additional resolvents and must be proved at that level.

## Finite-volume norm

The same obstruction appears as an extensive divergence on a ring. For every periodic ring of length \(N\ge6\), direct Pauli counting gives

\[
\boxed{
\tau_N(S_N^2)
=2g^2\chi N^2
-\bigl[4g^2(1+g^2)+6g^2h^2\bigr]N.}
\tag{10}
\]

Thus the squared fluctuation norm \(\tau_N(S_N^2)/N\) grows linearly in \(N\), rather than approaching a finite value.

Here is a complete count. Write

\[
J_N=gJ_{0,N},\quad
H_N=H_{ZZ,N}+gH_{X,N}+hH_{Z,N},
\quad
S_P=\{J_{0,N},H_{P,N}\}/2.
\]

Then \(S_N=gS_{ZZ}+g^2S_X+ghS_Z\). The three sectors are orthogonal: \(S_{ZZ}\) has one \(Y\) and either one or three \(Z\) factors; \(S_X\) has one each of \(Y,Z,X\); and \(S_Z\) has one \(Y\) and two \(Z\) factors. Their squared norms are

\[
\tau_N(S_{ZZ}^2)=2N(N-2),\qquad
\tau_N(S_X^2)=2N(N-2),\qquad
\tau_N(S_Z^2)=2N(N-3).
\tag{11}
\]

For \(S_X\), the transverse field at either endpoint of a current string anticommutes with it, leaving \(2N(N-2)\) distinct three-site words. For \(S_Z\), longitudinal fields at the \(Y\) endpoint anticommute; the single-\(Y\) terms from the other endpoint cancel between the two current orientations. The configurations containing \(Y\) flanked by two \(Z\) factors also cancel between orientations. This leaves \(2N(N-3)\) words. For \(S_{ZZ}\), disjoint current and bond terms produce \(2N(N-3)\) distinct four-site words. Bonds sharing the current's \(Z\) endpoint produce another \(2N\) next-nearest-neighbor \(YZ\) words; the other overlaps anticommute. Equations (11) and sector orthogonality give (10).

The norm divergence does not contradict the existence of a thermal derivative of a fixed local correlation at a fixed time. That derivative is a connected scalar insertion. The divergent norm includes arbitrarily distant independent energy fluctuations that are absent from a fixed connected scalar contraction.

## Exact check and scope

[check_thermal_insertion.py](check_thermal_insertion.py) verifies (2) for separations four through eight and checks every sector count in (11) on rings of length six through fourteen, using exact rational Pauli algebra. The retained [result](thermal-insertion-check.json) reports `PASS`; at the target couplings, \(\kappa=62720000/15112481\) and \(\lambda=196/25\).

Reproduce with

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_thermal_insertion.py
```

The conclusion is a distinction between two mathematical objects: the scalar thermal insertion and the norm of the separated current-energy channel. A finite or even vanishing temperature derivative of a scalar current response does not by itself control \(\|\mathcal C^\dagger(\eta-iK_0)^{-1}j\|_2\). The results above do not prove that this actual orbit has a divergent channel norm, and do not determine its low-frequency asymptotic.
