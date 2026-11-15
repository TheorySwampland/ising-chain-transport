# Finite dual against weight-four current primitives

Date: 2026-11-15. Status: an exact rational certificate for the specified Ising parameters. It proves a residual floor for every primitive of Pauli weight at most four, including arbitrary separation and infinite-support Hilbert vectors. It is not a lower bound on the unrestricted current atom.

## Result

Let $\mathsf N$ count the nonidentity letters of an anchored Pauli word, and let $P_{\le4}=\mathbf1_{[1,4]}(\mathsf N)$. Pauli weight is distinct from span: two occupied sites at arbitrarily large separation still have weight two. Write

$$
j_0=YZ-ZY,\qquad j=gj_0,\qquad
\delta=i[H,\cdot],\qquad g=7/5,\quad h=1809/2000.
$$

There is an explicit finite Hermitian vector $w$, odd under reflection and odd in linear $Y$ parity, satisfying

$$
\boxed{\langle j_0,w\rangle=2,
\qquad P_{\le4}\delta w=0.}
\tag{1}
$$

It has span five and 58 anchored coefficients. Its complete exact vector is recorded under `witness` in [weight-four-dual-check.json](weight-four-dual-check.json). Its squared norm is

$$
N_w:=\|w\|^2
=\frac{7438166422970773643248450664292856160297929}
{429732375218014154493870298599040000000000}
\simeq17.3088341766.
\tag{2}
$$

Consequently every $a=P_{\le4}a$ obeys

$$
\boxed{
\|j_0-\delta a\|^2\ge\varepsilon_4^2:=\frac4{N_w}
=\frac{1718929500872056617975481194396160000000000}
{7438166422970773643248450664292856160297929}
\simeq0.231095864643.}
\tag{3}
$$

For the physical current the corresponding result is

$$
\boxed{\|j-\delta a\|^2\ge g^2\varepsilon_4^2
\simeq0.452947894700.}
\tag{4}
$$

No restriction is placed on the primitive's separation, span, or norm. In particular a weight-at-most-four family cannot have residual tending to zero or uniformly bounded critical cost. This closes the bounded-weight-four ansatz, including the exact interface-kernel subspace $\operatorname{ran}\Gamma$ in [the interface note](weight-interface-coercivity.md). It does not exclude a fixed higher weight, a general Hilbert-space primitive, or a vanishing unrestricted current atom.

## Finite certificate

The construction is a single rational linear problem at span five. Use all reflection-odd pairs $s-\operatorname{rev}(s)$ with odd $Y$ parity and span at most five. There are 180 such coordinates. Apply the full infinite-volume commutator, retain every output of weight at most four, and impose a coefficient of one on $YZ-ZY$. The retained output has 278 anchored rows, including the exterior span-six rows. Setting free variables to zero in exact row reduction gives the certificate $w$.

Only the final vector identity is needed for the theorem. [check_weight_four_dual.py](check_weight_four_dual.py) reconstructs the rational vector, recomputes its complete commutator independently of the retained output rows, and checks (1), both symmetries, and the current normalization. Thus the certificate is directly reviewable as finite Pauli algebra; no inference from a floating-point rank or small singular value enters.

The nearest-neighbor part of the low-weight seed is especially simple. The complete weight-two component also contains a separated pair:

$$
P_2w=j_0+\frac hg(XY-YX)
+\frac{105575281926083}{234121342387834}(YIZ-ZIY).
\tag{5}
$$

The onsite-field commutator of the nearest-neighbor combination vanishes; that is not true of the complete expression (5). The additional weight-three and weight-four words cancel the remaining low-weight force, with a weight-five completion. There are only four weight-five terms. If $\mathscr R$ reverses a word,

$$
P_5w=(1-\mathscr R)\left[\alpha\,XXYXZ+\beta\,XYXXZ\right],
$$

$$
\alpha=-\frac{709188471369585}{819424698357419},
\qquad
\beta=-\frac{20852069567052293}{16388493967148380}.
\tag{6}
$$

All other 54 coefficients have span at most four and weight at most four. The large rational denominators reflect this selected exact solution; no optimized norm or particularly simple parameter-dependent formula is claimed.

The full force $f=\delta w$ has 44 terms, span at most six, and only weights five and six:

| Weight of force | Number of anchored terms |
| --- | ---: |
| Five | 40 |
| Six | 4 |

Its exact squared norm is

$$
\boxed{
N_f:=\|\delta w\|^2
=\frac{6073696965240314168721507822764579524469}
{33572841813907355819833617078050000000}
\simeq180.911017271.}
\tag{7}
$$

The weight-six terms come from the exposed outer $X$ in the two words in (6), and their squared norm is $8(\alpha^2+\beta^2)$. This accounts for the four highest-weight outputs. Every coefficient of the full force, and its separate weight norms, is retained in the archive.

## All-separation proof

The generator changes Pauli weight by at most one. On any fixed weight cutoff, its absolute row and column sums are uniformly bounded independently of the distances between occupied sites, as established in [the weight decomposition](remainder-weight-obstruction.md). In particular $\delta P_{\le4}$ extends to a bounded operator into $P_{\le5}\mathcal H$. Approximating by finite words in the graph norm shows that every vector in $P_{\le4}\mathcal H$ belongs to $D(\delta)$.

For such a primitive, skew-adjointness and (1) give

$$
\langle w,j_0-\delta a\rangle
=\langle w,j_0\rangle+\langle\delta w,a\rangle=2.
$$

Cauchy–Schwarz proves (3). Replacing $j_0$ by $gj_0$ proves (4). This argument uses only the exact low-weight support of $\delta w$, so increasing the separation of occupied sites cannot weaken the bound.

The physical first-corrector cost therefore satisfies

$$
\boxed{
\eta\|a\|^2+\eta^{-1}\|j-\delta a\|^2
\ge\frac{g^2\varepsilon_4^2}{\eta},
\qquad a=P_{\le4}a.}
\tag{8}
$$

It diverges at least as $\eta^{-1}$ within this ansatz. The statement concerns the optimization restricted by Pauli weight. Removing that restriction removes the orthogonality step in the proof; (8) must not be applied to the unrestricted current response.

## Required high-weight component

The same finite witness gives a quantitative restriction on unrestricted correctors. Let $a\in D(\delta)$ and $r=j_0-\delta a$. Because $f=\delta w=P_{>4}f$,

$$
2\le\|w\|\|r\|+\|f\|\|P_{>4}a\|.
$$

Thus

$$
\boxed{
\|P_{>4}a\|^2
\ge\frac{(2-\sqrt{N_w}\|r\|)_+^2}{N_f}.}
\tag{9}
$$

In fact one may replace $P_{>4}$ here by the finite projection onto the 44 Pauli words appearing in $f$. Those words have weights five or six and span at most six. The inequality therefore forces a component in a specified local high-weight subspace, not merely somewhere at large span.

For a family with unit-current residual tending to zero,

$$
\boxed{
\liminf\|P_{>4}a\|^2\ge\frac4{N_f}
=\frac{134291367255629423279334468312200000000}
{6073696965240314168721507822764579524469}
\simeq0.0221103173280.}
\tag{10}
$$

For physical-current residuals replace the $2$ in (9) by $2g$, and multiply the limiting bound (10) by $g^2$. This is only a nonzero norm requirement. It does not establish divergence of the high-weight norm, a low-frequency response, or failure of the unrestricted critical-corrector condition.

## Interface data and scope

The archive also retains $u=P_{\le4}w$, $y=P_5w$, and $J_{45}u$. The latter is nonzero:

$$
\|J_{45}u\|^2
=\frac{116264441496738010906622399550157609}
{6714568362781471163966723415610000}.
\tag{11}
$$

Accordingly the witness should not be treated as a conserved low-weight vector with a single removable boundary term. Its exact property is the completed cancellation $P_{\le4}\delta(u+y)=0$. Any use in the full coupled low/high equations must retain the nonzero interface term in (11).

No conserved-charge rank search or increasing-span sweep was used. One span-five problem was sufficient, and its rational solution is verified by the full Pauli action. Reproduce it with:

```sh
uv run --no-project python -B research/ising-energy-diffusion/work/check_weight_four_dual.py --output research/ising-energy-diffusion/work/weight-four-dual-check.json
```

The construction proves that all-separation weight-four primitives cannot approximate the current arbitrarily well. The later [weight-five retuning](weight-five-retuning.md) also excludes weight-five primitives while preserving this witness's coefficients below weight four. Larger cutoffs, unrestricted invariant weight, and the diffusion proposition remain open. The residual floor is a restriction on a chosen approximation class and is not a Drude-weight lower bound.
