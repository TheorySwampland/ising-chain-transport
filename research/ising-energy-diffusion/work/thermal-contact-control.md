# Thermal spectral response and contact curvature

Date: 2026-11-15. Status: exact spectral decomposition and a positive formula for the finite-rank contact contribution. The surviving separated current-energy response remains uncontrolled at low frequency. The entry and current status were reread for this batch.

## Result

The finite-rank second-vertex contact has a simpler response than the bulk current-energy channel. In the notation below its contribution to the momentum curvature is exactly

\[
\boxed{\mathcal C_{2,\mathrm{contact}}(\eta)
=2f(\eta)d(\eta)+\eta d(\eta)^2\ge0.}
\tag{1}
\]

Here \(f=J_R/\chi\), \(J_R=\operatorname{Re}\langle j,(\eta-iK_0)^{-1}j\rangle\), and \(0\le d\le(g^2+h^2)/(4\chi^2)\). In particular, zero invariant current weight alone implies

\[
\eta\mathcal C_{2,\mathrm{contact}}(\eta)\longrightarrow0.
\tag{2}
\]

Boundedness or convergence of the Abel current response is unnecessary for (2). Thus the contact is subleading at the critical \(\eta^{-1}\) curvature scale under a condition already necessary for the target diffusion proposition.

The thermal route does not provide the corresponding estimate for the separated current-energy channel. Detailed balance fixes the frequency-odd part of a temperature derivative, while the Abel kernel uses only its undetermined frequency-even part. Moreover, the full energy-insertion functional is unbounded even in every finite Liouvillian graph norm; see [thermal-insertion-obstruction.md](thermal-insertion-obstruction.md).

## Contact notation

Retain the fixed-energy-projection bath and let

\[
R=(\eta-iK_0)^{-1},\quad
p=q/\sqrt\chi,\quad
A=(N-1)/2,\quad
a=QA p,\quad b=K_0a,\quad w=QWp=-j/\sqrt\chi.
\]

Here \(N\) is Pauli-word span, not the finite-chain size used later. The exact centered second vertex differs from the compressed full-centered vertex by

\[
Z_{\mathrm{contact}}
=2i\bigl(|w\rangle\langle a|-|a\rangle\langle w|\bigr)
-\bigl(|b\rangle\langle a|+|a\rangle\langle b|\bigr).
\tag{3}
\]

The vectors \(a,b\) are reflection even and \(w\) is odd. Explicitly,

\[
a=\frac{|ZZ\rangle-q/\chi}{2\sqrt\chi},\qquad
b=-\frac{ig}{\sqrt\chi}(|YZ\rangle+|ZY\rangle),
\qquad
\mathsf a:=\|a\|^2=\frac{g^2+h^2}{4\chi^2}.
\tag{4}
\]

The onsite-current source \(u=|ZY\rangle\) is

\[
u=\alpha(w+ib),\qquad
\alpha=\frac{\sqrt\chi}{2g},\qquad
c=4g^2/\chi=\alpha^{-2}.
\tag{5}
\]

Define

\[
f(\eta)=\langle w,Rw\rangle=J_R(\eta)/\chi,\quad
r(\eta)=\langle a,Ra\rangle,\quad
d(\eta)=\mathsf a-\eta r(\eta).
\tag{6}
\]

Both spectral measures are symmetric. Thus \(f,r\) are real and nonnegative, and

\[
d(\eta)=\int\frac{\omega^2}{\eta^2+\omega^2}\,\mu_a(d\omega)
\in[0,\mathsf a].
\]

## Exact contact response

The resolvent identity and \(b=K_0a\) give

\[
\langle a,Rb\rangle=\langle b,Ra\rangle=id,
\qquad
\langle b,Rb\rangle=\eta d.
\]

Reflection eliminates every even-odd cross matrix element. Substituting (5) into the remaining scalar products gives

\[
\begin{aligned}
\langle a,Ru\rangle&=-\alpha d,&
\langle u,Ra\rangle&=\alpha d,\\
\langle b,Ru\rangle&=i\alpha\eta d,&
\langle u,Rb\rangle&=-i\alpha\eta d,\\
\langle w,Ru\rangle&=\alpha f,&
\langle u,Rw\rangle&=\alpha f.
\end{aligned}
\]

The contact contribution in the centered curvature expansion is

\[
\mathcal C_{2,\mathrm{contact}}
=\frac{ic}{2}\langle u,RZ_{\mathrm{contact}}Ru\rangle.
\]

Equation (3) now yields

\[
\langle u,RZ_{\mathrm{contact}}Ru\rangle
=-4i\alpha^2fd-2i\alpha^2\eta d^2,
\]

which proves (1). In particular,

\[
0\le\mathcal C_{2,\mathrm{contact}}(\eta)
\le\frac{2\mathsf a}{\chi}J_R(\eta)+\eta\mathsf a^2.
\tag{7}
\]

This is a formula for one specified component of the full curvature, not a bound on its two-\(W\) bulk term or on the full-centered second vertex.

## Low-frequency consequence

Let \(P_0\) be the spectral projection of \(K_0\) at zero and \(w_0=\|P_0j\|^2\). Spectral dominated convergence gives

\[
\eta J_R(\eta)\to w_0,
\qquad d(\eta)\to d_0:=\|a\|^2-\|P_0a\|^2.
\]

Therefore the contact's possible leading pole is determined exactly by invariant weights:

\[
\boxed{\lim_{\eta\downarrow0}\eta\mathcal C_{2,\mathrm{contact}}(\eta)
=\frac{2d_0w_0}{\chi}.}
\tag{8}
\]

The non-invariant mass \(d_0\) is strictly positive. Indeed, local Pauli algebra gives

\[
\|K_0a\|^2=\frac{2g^2}{\chi},\qquad
\|K_0^2a\|^2=\frac{8g^2}{\chi}(4g^2+h^2+4),
\]

so spectral Cauchy–Schwarz implies

\[
\frac{g^2}{2\chi(4g^2+h^2+4)}
\le d_0\le\frac{g^2+h^2}{4\chi^2}.
\tag{9}
\]

If \(w_0=0\), (8) proves (2), even if the continuous Abel response diverges. If \(w_0>0\), the separate Drude argument already contradicts the target diffusion statement. Thus a potential leading curvature obstruction in the zero-Drude case must come from the bulk propagated source, not this finite-rank contact.

## What temperature differentiates

To distinguish the thermal information from the needed channel norm, take a finite periodic chain with Hamiltonian eigenpairs \((E_m,|m\rangle)\). Use transition frequency \(\omega=E_n-E_m\), so the unsymmetrized correlation has convention

\[
C_{J,\beta}(t)=\int e^{-i\omega t}\,\mu_\beta(d\omega).
\]

At \(\beta=0\), define the positive joint measure

\[
\nu_N(dE,d\omega)
=\frac1{N\dim\mathcal H_N}
\sum_{m,n}|J_{mn}|^2
\delta_{(E_m+E_n)/2}(dE)
\delta_{E_n-E_m}(d\omega).
\tag{10}
\]

The mean energy is zero at infinite temperature for this Hamiltonian. Differentiating the symmetrized current spectral measure therefore gives

\[
\boxed{\left.\partial_\beta\mu_\beta^{\mathrm{sym}}(d\omega)\right|_0
=-\int E\,\nu_N(dE,d\omega).}
\tag{11}
\]

It is the transition's mean energy, not its frequency, that appears. Large positive or negative mean energy is compatible with arbitrarily small transition frequency.

Detailed balance reads \(\mu_\beta(-d\omega)=e^{-\beta\omega}\mu_\beta(d\omega)\) in the stated convention. Thus the odd part of the derivative is fixed:

\[
\frac12\left[\dot\mu_0(d\omega)-\dot\mu_0(-d\omega)\right]
=\frac\omega2\mu_0(d\omega).
\tag{12}
\]

The even part is exactly (11) and is not fixed by detailed balance. The Abel kernel \(\eta/(\eta^2+\omega^2)\) is even, so the known piece (12) contributes nothing to the thermal Abel response. Positivity and KMS do not convert a bound on the undifferentiated infinite-temperature current measure into a bound on (11).

## Positive estimate and its volume cost

For the positive kernel \(h_\eta(\omega)=\eta/(\eta^2+\omega^2)\), Cauchy–Schwarz in (10) gives the valid finite-volume inequality

\[
\left|\left.\partial_\beta\int h_\eta\,d\mu_\beta^{\mathrm{sym}}\right|_0\right|^2
\le
\left(\int h_\eta\,d\mu_0\right)
\left(\int E^2h_\eta(\omega)\,\nu_N(dE,d\omega)\right).
\tag{13}
\]

The second factor is the positive response of \(S=\{J,H\}/2\), divided by chain size. This vector is not a thermodynamic fluctuation vector. The exact Pauli count in [the insertion note](thermal-insertion-obstruction.md) gives, for \(N\ge6\),

\[
\frac1N\tau_N(S^2)
=2g^2\chi N-\bigl[4g^2(1+g^2)+6g^2h^2\bigr].
\tag{14}
\]

Consequently the elementary upper bound on the second factor of (13) diverges as \(N/\eta\). Subtracting the disconnected extensive energy variance may leave a finite connected thermal derivative, but the subtracted expression is no longer automatically a positive norm. It cannot silently replace the second factor in Cauchy–Schwarz.

More decisively, the actual separated current-energy channel has unit-normalized averages whose fluctuation norms and every fixed Liouvillian graph norm go to zero while their thermal insertion remains one. A uniform temperature derivative is a constant-coefficient sum over relative separation. It neither controls the \(\ell^2\) norm of \(\mathcal C^\dagger Rj\) nor supplies a bounded energy-insertion perturbation on that Hilbert space. Those obstructions are proved in the linked insertion note, without assuming a transport law.

## Algebra check and continuation

[check_contact_curvature.py](check_contact_curvature.py) verifies (1) directly against the finite-rank matrix expression using the actual Ising generator compressed to Pauli span four. The [retained result](contact-curvature-check.json) reports agreement at \(\eta=1,3,10\). This checks the new algebra, not the approximation of an infinite-volume resolvent. Run it with its declared dependencies:

```sh
uv run --no-project research/ising-energy-diffusion/work/check_contact_curvature.py
```

The new low-frequency information is (8): the contact's leading pole vanishes under the necessary zero-current-atom condition. The remaining problem is a vector-valued propagated current-energy response. Scalar temperature differentiation, finite graph-norm estimates, and subtraction of local contact terms do not control that vector.
