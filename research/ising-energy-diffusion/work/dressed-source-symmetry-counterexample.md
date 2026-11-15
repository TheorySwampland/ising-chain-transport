# A dressed source resonance with the physical symmetry

Date: 2026-11-15. This construction isolates a limitation of the initial current and selected local-input hypotheses. Its finite-dimensional core is extended below by an independent Gaussian continuum to give a finite positive initial Abel response. It is not a model of the Ising spectrum. It preserves the balanced generator's reflection, linear $Y$ parity, coefficient-conjugation identities, the exact source-channel reduction, the moving energy norm, and exact density continuity. The input source is gapped and has no invariant component. Nevertheless, the other momentum channels create a nonvanishing dressed contribution from a contact that has zero current effect when switched on by itself.

## Result

Write $s=2\sin(k/2)$, $c=\cos(k/2)$, and let $g,h$ have the prescribed Ising values. There is an eleven-dimensional self-adjoint family

$$
L_s=L_0+sC+(c-1)F,
\qquad E_s=e+c\sqrt B\,b,
\qquad B=g^2+h^2,
\tag{1}
$$

with physical current $j=Jd$, $J=\sqrt2g$, such that

$$
\|E_s\|^2=1+Bc^2=:\chi_s,
\qquad L_sE_s=-sj.
\tag{2}
$$

Let $Q_s=I-|E_s\rangle\langle E_s|/\chi_s$ and compress to its range. The source contact is exactly

$$
C_b=g(UV^\dagger+VU^\dagger),\qquad
CU=gV,\quad CV=gU,
\tag{3}
$$

for unit one-column source maps. Its remainder $C_*=C-C_b$ annihilates both $U$ and $V$. Let

$$
K_*=Q_s[L_0+sC_*+(c-1)F]Q_s|_{E_s^\perp},
\qquad K=K_*+sC_b.
\tag{4}
$$

An independent spectator pair $U_2,V_2$, each gapped by its own opposite-$Y$ partner, extends (3) to two-column isometries with exactly the physical four-dimensional contact geometry. Set its contact to $g(U_2V_2^\dagger+V_2U_2^\dagger)$ and keep it orthogonal to the density and current. All formulas below are unchanged.

For positive auxiliary constants $a,a_u,\omega,\omega_d,\kappa,\kappa_u$, define

$$
C_0=\frac{J^2\kappa^2}{2a^2},
\qquad \Omega^2=\frac{g^2\kappa_u^2}{2a_u^2}.
\tag{5}
$$

The model has

$$
m_j(0,\eta)=\frac{J^2\eta}{\eta^2+a^2},\qquad
U^\dagger\frac{\eta}{\eta^2+L_0^2}U
=\frac{\eta}{\eta^2+a_u^2},
\qquad U^\dagger a_\eta^j=0.
\tag{6}
$$

Thus the initial current has bounded Abel response, the entire input spectral window is zero below $a_u$, and the canonical selected coefficient vanishes identically. The isolated contact $L_0+sC_b$ leaves the current response unchanged. In contrast, for every $z>0$,

$$
\boxed{
\begin{aligned}
\langle j,(s^2z-iK_*)^{-1}j\rangle&\longrightarrow\frac{C_0}{z},\\
\langle j,(s^2z-iK)^{-1}j\rangle&\longrightarrow\frac{C_0z}{z^2+\Omega^2}.
\end{aligned}}
\tag{7}
$$

Both limits hold uniformly for $z$ in compact subsets of $(0,\infty)$. Their difference is nonzero. This shows that initial current criticality and any punctured or full input Hölder exponent, even together with a zero initial selected coefficient, do not control the dressed contact contribution. The construction retains an invariant component in the output $V$; the initial input condition does not exclude one.

## Matrix construction

Use the following orthonormal real basis, grouped by reflection $\mathscr R$ and linear $Y$ parity $S$:

| Sector $(\mathscr R,S)$ | Basis |
| --- | --- |
| $(+,+)$ | $e,b,A,z_0$ |
| $(+,-)$ | $y,v_0,v_1$ |
| $(-,+)$ | $t,u$ |
| $(-,-)$ | $d,w$ |

Set $U=u$, $V=(v_0+v_1)/\sqrt2$, and $V_\perp=(v_0-v_1)/\sqrt2$. Define $L_0$ by

$$
\begin{array}{lll}
L_0e=-i\sqrt B\,\omega_dy,&
L_0b=i\omega_dy,&
L_0y=i\sqrt B\,\omega_de-i\omega_db,\\
L_0A=i\omega v_1,&L_0v_1=-i\omega A,&\\
L_0t=ia d,&L_0d=-ia t,&\\
L_0u=ia_u w,&L_0w=-ia_u u.&
\end{array}
\tag{8}
$$

The omitted actions vanish. The density correction has only

$$
Fe=-i\sqrt B\,\omega_dy,
\qquad Fy=i\sqrt B\,\omega_de.
\tag{9}
$$

The real symmetric vertex is

$$
\begin{aligned}
C={}&-J(|e\rangle\langle d|+|d\rangle\langle e|)\\
&+\kappa(|t\rangle\langle V_\perp|+|V_\perp\rangle\langle t|)\\
&+\kappa_u(|w\rangle\langle z_0|+|z_0\rangle\langle w|)\\
&+g(|u\rangle\langle V|+|V\rangle\langle u|).
\end{aligned}
\tag{10}
$$

These four summands act on orthogonal pairs, so $\|C\|=\max\{J,\kappa,\kappa_u,g\}$. Taking the auxiliary constants equal to one respects the actual bounds $\|C\|\le2g$ and $\|F\|\le4g$. The argument does not require their saturation.

For coefficient conjugation $D$ in this basis, the exact balanced identities are

$$
SL_0S=-L_0,\quad SCS=-C,\quad SFS=-F,
$$

$$
\mathscr RL_0\mathscr R=L_0,\quad
\mathscr RC\mathscr R=-C,\quad
\mathscr RF\mathscr R=F,
$$

$$
DL_0D=-L_0,\quad DCD=C,\quad DFD=-F.
\tag{11}
$$

In particular $(\mathscr RD)L_s(\mathscr RD)^{-1}=-L_s$ and the physical conjugation $SD$ sends $L_s$ to $L_{-s}$. The energy projection commutes with $S$, $\mathscr R$, and $D$, so compression preserves these identities. Equations (8)–(10) give

$$
[L_0+(c-1)F]E_s=0,\qquad CE_s=-Jd,
$$

which proves (2) without replacing $E_s$ by its value at zero momentum. Also $U,V,j$ remain orthogonal to $E_s$ for every $s$.

## Two dressed zero modes

Remove $C_b$. The moving bath is then the direct sum of two blocks. One is spanned by $u,w,z_0$. The other contains the current, output source, and density-orthogonal directions. This gives the exact cross identities

$$
U^\dagger(\eta-iK_*)^{-1}j=0,
\qquad U^\dagger(\eta-iK_*)^{-1}V=0.
\tag{12}
$$

The first block has the normalized zero mode proportional to

$$
n_+(s)=z_0+i\frac{s\kappa_u}{a_u}u.
\tag{13}
$$

Its nonzero eigenvalues are $\pm\sqrt{a_u^2+s^2\kappa_u^2}$. Consequently the dressed input response is exactly

$$
P(s,\eta):=U^\dagger(\eta-iK_*)^{-1}U
=\frac{\eta^2+s^2\kappa_u^2}
{\eta(\eta^2+a_u^2+s^2\kappa_u^2)}.
\tag{14}
$$

At $\eta=s^2z$, this tends to $\kappa_u^2/(a_u^2z)$, whereas its zero-momentum value tends to zero. An atomless, gapped initial input can therefore acquire an order-one diffusive-scale dressed response.

The current block has the unnormalized odd-$Y$ zero mode

$$
n_-(s)=v_0-i\frac{\kappa s}{a\sqrt2}d
-\frac{J\kappa s^2c\sqrt B}
{a\sqrt2\,\omega_d\chi_s}y.
\tag{15}
$$

It is automatically energy orthogonal. Direct substitution gives

$$
[L_0+sC_*+(c-1)F]n_-(s)
=\frac{iJ\kappa s^2}{a\sqrt2\chi_s}E_s,
\tag{16}
$$

so $K_*n_-=0$ exactly. Write

$$
N_s^2=\|n_-(s)\|^2
=1+\frac{\kappa^2s^2}{2a^2}
+\frac{J^2\kappa^2s^4c^2B}
{2a^2\omega_d^2\chi_s^2}.
\tag{17}
$$

The nonzero eigenvalues of this block stay separated from zero for small $s$: at $s=0$ their absolute values are $a$, $\omega$, and $\omega_d\sqrt{1+B}$. Finite-dimensional norm continuity after identifying the moving energy complement gives a uniform gap on the orthogonal complement of (15).

Define the other dressed form factors

$$
Q(s,\eta)=V^\dagger(\eta-iK_*)^{-1}V,
\qquad
V^\dagger(\eta-iK_*)^{-1}j=i\beta(s,\eta).
\tag{18}
$$

The sources $V,j$ have the same $Y$ parity, so only the positive Abel kernel contributes. The zero-mode projection and the uniform complementary gap give

$$
\begin{aligned}
Q(s,\eta)&=\frac1{2N_s^2\eta}+O(\eta),\\
\beta(s,\eta)&=\frac{J\kappa s}{2aN_s^2\eta}+O(\eta),\\
m_*(s,\eta)&=\frac{J^2\kappa^2s^2}{2a^2N_s^2\eta}+O(\eta).
\end{aligned}
\tag{19}
$$

The error bounds are uniform for sufficiently small $s$ and $\eta$. In particular the initially zero cross form factor becomes $\beta(s,s^2z)\sim J\kappa/(2azs)$.

## Exact contact update and the missing estimate

By (12), the two-source resolvent update reduces to

$$
\boxed{
m(s,\eta)-m_*(s,\eta)
=-\frac{s^2g^2P(s,\eta)\beta(s,\eta)^2}
{1+s^2g^2P(s,\eta)Q(s,\eta)}.}
\tag{20}
$$

This follows either by eliminating $U,V$ in the two-dimensional resolvent equation or by the [dressed Schur formula](physical-two-source-resolvent.md). It is negative, although the isolated-contact correction with the undeformed reflection blocks is nonnegative. The full momentum family does not preserve those blocks at fixed nonzero $s$.

Substituting (14) and (19) at $\eta=s^2z$ gives

$$
s^2g^2PQ\longrightarrow\frac{\Omega^2}{z^2},
\qquad
m-m_*\longrightarrow-rac{C_0\Omega^2}{z(z^2+\Omega^2)},
$$

which proves (7). The selected dressed quantity identified by the Schur criterion is

$$
\boxed{
\mathcal B(s,s^2z)
:=\frac{\beta(s,s^2z)^2}{Q(s,s^2z)}
\longrightarrow\frac{C_0}{z}>0.}
\tag{21}
$$

Here $E_0=0$ because $U^\dagger R_*j=0$. The sharper selected negative term from the physical Schur formula also remains nonzero:

$$
B_{\rm eff}(s,s^2z)\longrightarrow
\frac{C_0\Omega^2}{z(z^2+\Omega^2)}.
$$

Thus the new obstruction is precisely the uncontrolled dressed current-to-output feedback, not merely the failure of a stronger sufficient bound on $\mathcal B$. Even a zero initial canonical coefficient and arbitrarily strong initial input Hölder regularity do not force it to vanish.

The equivalent low-mode picture is also explicit. The contact couples (13) and (15) with matrix element

$$
\langle \widehat n_+(s),sC_b\widehat n_-(s)\rangle
=-i\frac{g\kappa_u}{\sqrt2a_u}s^2+o(s^2).
\tag{22}
$$

Both an $O(s)$ rotation of the initially gapped input into a bath zero mode and an $O(s)$ rotation of the current into an output zero mode occur through $C_*$. The remaining contact then couples the two modes on the actual $s^2$ scale. This is a concrete interface mechanism, not a failure caused by leaving the energy direction in the bath.

The exact density Schur identity also makes the consequence for this model's energy correlation explicit:

$$
\frac{s^2}{\chi_s}\langle E_s,(s^2z-iL_s)^{-1}E_s\rangle
=\frac1{z+m(s,s^2z)/\chi_s}
\longrightarrow
\frac{z^2+\Omega^2}{z\bigl(z^2+\Omega^2+C_0/\chi\bigr)},
\qquad \chi=1+B.
$$

This differs from $1/(z+D)$ for every constant $D>0$. Equivalently, spectral-measure convergence gives the normalized time correlation

$$
\frac{\Omega^2}{\Omega^2+C_0/\chi}
+\frac{C_0/\chi}{\Omega^2+C_0/\chi}
\cos\!\left(t\sqrt{\Omega^2+C_0/\chi}\right)
$$

on the $s^{-2}$ time scale. No spectral mass is lost in this inversion: the limiting normalized Stieltjes transform has $zG(z)\to1$ as $z\to\infty$.

## Finite-dimensional boundary

The output atom is deliberate. In fixed finite dimension, suppose $P_0$ projects onto the zero eigenspace of a self-adjoint $K_0$, and

$$
P_0j=P_0U=P_0V=0.
\tag{23}
$$

For any common bounded family $K_*(s)=K_0+O(s)$, switching on $sC_b$ then changes the current resolvent scalar by only $O(s)$ at $\eta=s^2z$, uniformly on compact positive $z$ intervals.

To prove this, split the bath into $P_0$ and its gapped complement $Q_0$. The $Q_0$ inverse denominator has a uniformly bounded inverse for small $s,\eta$. Because $C_bP_0=P_0C_b=0$, the contact changes only this gapped block; the change in its inverse is $O(s)$. Both off-diagonal blocks are $O(s)$. Their Schur self-energy therefore changes by $O(s^3)$, while the effective current endpoints have size $O(s)$ and change by $O(s^2)$. Each inverse Schur operator is a compression of the full self-adjoint resolvent and has norm at most $1/\eta$. The resolvent identity bounds its change by $O(s^3/\eta^2)$. In the current scalar, the direct gapped change is $O(s)$, the endpoint changes contribute $O(s^3/\eta)$, and the Schur change contributes $O(s^5/\eta^2)$. All are $O(s)$ on $\eta=s^2z$.

Thus removing both source atoms eliminates this particular fixed-dimensional counterexample. In the infinite chain the initially complementary spectrum need not be gapped, so that conclusion does not follow merely from absence of atoms.

## Positive initial response

The same obstruction persists with a finite positive initial Abel response and the exact physical current norm. Add

$$
\mathcal H_c=L^2\!\left(\mathbb R,\frac{e^{-x^2}}{\sqrt\pi}\,dx\right),
\qquad L_c=M_x,\qquad v(x)=1,
$$

and choose $J_f,J_c>0$ with $J_f^2+J_c^2=2g^2$. Replace the current and density vertex by

$$
j=J_fd+J_cv,
\qquad C_{\rm density}=-(|e\rangle\langle j|+|j\rangle\langle e|).
\tag{24}
$$

All other finite-channel edges are unchanged. For frequency reflection $(\mathcal Pf)(x)=f(-x)$ and complex conjugation $\mathcal J$, extend the symmetries by

$$
\mathscr R_c=-I,\qquad S_c=-\mathcal P,
\qquad D_c=\mathcal P\mathcal J.
$$

They satisfy every identity in (11); $v$ has reflection and $Y$ parity $(-,-)$ and $D_cv=v$. The multiplication operator is self-adjoint, the symmetry maps preserve its domain, and the added density coupling is bounded. Thus the full family has a common self-adjoint domain. The density remains (1), with exactly the same norm and Ward identity (2), and $\|j\|^2=2g^2$. The initial input $U$ remains gapped and its canonical coefficient remains zero.

The Gaussian channel response is

$$
m_c(\eta)=J_c^2\int_{\mathbb R}\frac{\eta}{\eta^2+x^2}
\frac{e^{-x^2}}{\sqrt\pi}\,dx
=J_c^2\int_0^\infty e^{-\eta t-t^2/4}\,dt
\longrightarrow D_0:=\sqrt\pi J_c^2>0.
\tag{25}
$$

Dominated convergence also gives a uniform bound. At zero momentum the total response is $J_f^2\eta/(\eta^2+a^2)+m_c(\eta)\to D_0$. The susceptibility-normalized initial Green–Kubo value is $D_0/\chi$.

The continuum does not spoil the finite contact mechanism through its shared density coupling. To see this exactly, use the normalized density complement

$$
r_s=\frac{c\sqrt B\,e-b}{\sqrt{\chi_s}}.
$$

After removing $E_s$, the pair $(r_s,y)$ has frequency $\omega_d\sqrt{\chi_s}$ and couples to the remaining channel current through

$$
\lambda_d(|r_s\rangle\langle j|+|j\rangle\langle r_s|),
\qquad \lambda_d=-\frac{s c\sqrt B}{\sqrt{\chi_s}}.
$$

Let $m_{\rm ch}$ be the current response after decoupling this pair, with either the rest or full finite contact. Schur elimination of the pair adds the positive rank-one term $\lambda_d^2q_d|j\rangle\langle j|$ to the channel inverse denominator, where $q_d=\eta/(\eta^2+\omega_d^2\chi_s)$. The rank-one inverse identity gives

$$
\boxed{
m(s,\eta)=\frac{m_{\rm ch}(s,\eta)}
{1+\lambda_d^2q_d(s,\eta)m_{\rm ch}(s,\eta)}.}
\tag{26}
$$

Here $m_{\rm ch}=m_{\rm finite,ch}+m_c$ by the direct sum. On $\eta=s^2z$, $\omega_d>0$ gives $\lambda_d^2q_d=O(s^4)$ uniformly on compact positive $z$ intervals. Apply (26) first to the finite channel alone: its already proved bounded response gives $m_{\rm finite,ch}=m_{\rm finite}/(1-\lambda_d^2q_dm_{\rm finite})=m_{\rm finite}+O(s^4)$. Adding (25) then bounds $m_{\rm ch}$ uniformly. Equation (26) therefore changes the combined response by only $O(s^4)$ and preserves the earlier finite-channel limits.

Put $C_f=J_f^2\kappa^2/(2a^2)$. The strengthened limits are

$$
\boxed{
m_*(s,s^2z)\longrightarrow D_0+\frac{C_f}{z},
\qquad
m(s,s^2z)\longrightarrow D_0+\frac{C_fz}{z^2+\Omega^2}.}
\tag{27}
$$

Thus the contact difference is unchanged apart from replacing $C_0$ by $C_f$. The initial isolated contact still has zero current effect. Under the rest deformation, $U$ remains in its independent block, so its current and output cross form factors remain zero. Equation (26)'s rank-one inverse also gives $\beta=\beta_{\rm ch}/(1+\lambda_d^2q_dm_{\rm ch})$ and $Q=Q_{\rm ch}-\lambda_d^2q_d\beta_{\rm ch}^2/(1+\lambda_d^2q_dm_{\rm ch})$. Hence the dressed obstruction still satisfies $\mathcal B(s,s^2z)\to C_f/z>0$.

The normalized energy resolvent now tends to

$$
\left[z+\frac{D_0}{\chi}
+\frac{C_f}{\chi}\frac{z}{z^2+\Omega^2}\right]^{-1}.
\tag{28}
$$

It differs from every $1/(z+D)$ with constant $D>0$, despite the finite positive initial Green–Kubo value, atomless gapped input, vanishing initial canonical coefficient, fixed current norm, and exact density continuity. The output's invariant component is still retained; no corresponding Ising atom is asserted.

## Scope for the chain

The construction does not assert invariant atoms for either actual Ising source. Its output has $\|P_0V\|^2=1/2$, which is a separate unproved possibility in the chain. The input is fully gapped, so strengthening the punctured input condition to exclude its invariant weight does not remove the example. The finite core's initial current response tends to zero; the analytic Gaussian extension has a finite positive initial Abel limit and retains the dressed obstruction.

The missing actual-chain task is to control the dressed form factor in (21), and the companion selected term in [physical-two-source-resolvent.md](physical-two-source-resolvent.md), uniformly on $\eta=s^2z$. An actual-chain estimate excluding this mechanism must use more than the listed zero-momentum source regularity, discrete symmetry, bounded momentum vertices, and exact density continuity. It could exclude the relevant output invariant component or control its momentum-induced current overlap, but neither follows from the initial input Hölder condition. The example introduces no claim about the sign or existence of the desired diffusion constant.

The [matrix checker](check_dressed_source_symmetry.py) verifies 25 identities symbolically, including the moving-density Ward identity and both compressed zero modes, and checks the finite contact update numerically. Its [saved output](dressed-source-symmetry-check.json) contains nine finite-parameter illustrations of the proved limits. Run it with `uv run --no-project research/ising-energy-diffusion/work/check_dressed_source_symmetry.py` from the repository root. These checks cover the finite core only; the Gaussian extension is proved analytically above. The illustrations are not used to infer an asymptotic exponent.
