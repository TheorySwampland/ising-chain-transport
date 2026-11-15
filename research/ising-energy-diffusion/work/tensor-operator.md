# Tensor commutator

The [tensor operator implementation](tensor_operator.py) applies the complete finite-momentum generator $\delta_k=Q\,i[H,\cdot]_kQ$ to matrix-product trial vectors without enumerating the anchored-word basis. It preserves the fixed density projection, exact rational tangent phases, and every exterior row of support $R+1$. This removes exponential basis storage for a fixed-rank trial and one commutator action. Subsequent [global](tensor-optimizer.md) and [corewise](tensor-core-optimizer.md) optimizers select physical trials using this action; no all-scale low-rank accuracy theorem is established.

## Representation

An anchored Pauli word of support at most $R$ is padded on the right with identities to length $R$. Site zero is its first nonidentity factor; consequently the physical index at site zero lies in $\{X,Y,Z\}$ and later indices lie in $\{I,X,Y,Z\}$. This identifies the orthonormal anchored-word space with a subspace of $(\mathbb C^4)^{\otimes R}$, with exactly one representative for every translation class.

A `TT` has open boundary cores of shape `(left_bond, 4, right_bond)`. Each `Core` stores two arbitrary-precision integer arrays and one positive integer denominator. Every represented coefficient is therefore a Gaussian rational. A `TTSum` is a lazy list of Gaussian-rational scalar multiples of tensor trains, so neither addition nor projection forces a large direct-sum bond. `combine` pads its inputs to a common support. `word_coefficient` evaluates one selected coefficient by sequential contraction.

The fixed density remains

$$
q=|ZZ\rangle+\frac75|X\rangle+\frac{1809}{2000}|Z\rangle,
\qquad \chi=\|q\|^2.
$$

The function `project_q` evaluates its overlap using only these three word coefficients and subtracts the corresponding three product states. It also removes forbidden site-zero identity components. Projection is performed both before and after the commutator; no symmetric-density gauge is substituted.

## Local operator

On one Pauli factor, write

$$
C_p(A)=i[p,A],\qquad A_Z(A)=\{Z,A\}.
$$

Both $C_p$ and $A_Z$ are real integer $4\times4$ matrices in the Pauli basis. The two-site identity

$$
i[Z\otimes Z,\cdot]
=\frac12(C_Z\otimes A_Z+A_Z\otimes C_Z)
$$

gives a rank-four finite-state MPO. Its states are idle, open-$C$, open-$A$, and done. With row state preceding column state, its nonzero local blocks are

$$
W=\begin{pmatrix}
I&C_Z&A_Z&2800C_X+1809C_Z\\
0&0&0&1000A_Z\\
0&0&0&1000C_Z\\
0&0&0&I
\end{pmatrix}.
$$

The left boundary selects idle and the right boundary selects done. Dividing the full MPO by $2000$ gives the open-chain commutator at the specified couplings. A path either takes one onsite transition or opens and closes a bond on consecutive sites. It cannot create longer-range interactions.

Append one identity site to the input before applying this MPO. Then the right exterior bond is already included. Every resulting core rank is at most four times the input rank. No matrix of size $4^R$ is constructed.

## Translation quotient

The open-chain action produces two possible left boundaries. If output site zero is nonidentity, the anchor is unchanged. If output site zero is identity, the only possible contributing interaction is the bond between sites zero and one: the input starts with $Z$ and the next factor is $X$ or $Y$. The transformed factor at site one is nonidentity, so canonicalization shifts exactly one site, never two. The implementation contracts the first core's identity slice into the second core and appends a right identity. This branch receives $e^{ik}$.

The omitted left exterior bond is an additional exact product operation: apply $C_Z$ at the input's first site, prepend $Z$, and multiply by $e^{-ik}$. Thus, writing $O_R$ for the padded open action, $P_{\ne I}$ for the first-site nonidentity projection, $S_I$ for removal of a first-site identity, and $E_L$ for that left exterior operation,

$$
\delta_k^{\rm raw}v=P_{\ne I}O_Rv+e^{ik}S_IO_Rv+e^{-ik}E_Lv.
$$

All three terms have padded length $R+1$. Right padding does not duplicate shorter words. The generator used by the certificate is exactly $Q\delta_k^{\rm raw}Q$.

For rational $t=\tan(k/2)$, the two phases are evaluated as Gaussian rationals,

$$
e^{ik}=\frac{1-t^2+2it}{1+t^2},\qquad e^{-ik}=\overline{e^{ik}}.
$$

The production action uses no floating-point trigonometric evaluation and no tensor truncation.

## API

The main functions are `TT.word(word, span)`, `combine`, `project_q`, `raw_delta(vector, t)`, and `projected_delta(vector, t)`. Physical indices follow the existing low-bit-first integer-word encoding: `11` is $ZY$ and `15` is $ZZ$. `density(span)` and `source(span)` construct the fixed density and the source $u=|ZY\rangle$.

The [tensor certificate implementation](tensor_certificate.py) consumes the same exact cores and lazy sums. Its contractions compute norms, overlaps, and the two independent first-order defects directly, including the exterior support. The subsequent numerical optimizers select trial cores, then round them to rationals and recompute the full defects for certification.

## Check

The saved [operator check](tensor-operator-check.json) compares complex rank-two tensor inputs with the existing full sparse action at every support from two through six, for $t=1/2$, $1/7$, and $-2/5$. It compares both the raw and doubly projected operators, retaining all support-$R+1$ rows. The largest floating-point comparison error is $1.12\times10^{-16}$; fixed-energy orthogonality is also checked in exact arithmetic.

A rank-three input at support 64 is acted on without dense expansion. Its support-65 output has maximum rank 12, fifteen lazy terms, and 198,776 stored real/imaginary integer entries. The corresponding full anchored output basis has $3\cdot4^{64}\approx1.02\times10^{39}$ entries. Exact nonzero coefficient probes separately verify the left and right exterior terms at this support. These are implementation and scaling checks, not optimized diffusion certificates.

Reproduce with:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_operator.py \
    --check --max-span 6 \
    --output research/ising-energy-diffusion/work/tensor-operator-check.json
```

For a fixed number of summands and bounded bond rank, core storage grows linearly with support. Exact integer bit complexity also grows with the denominator and contraction length. Repeated actions can multiply ranks and summand counts; the implementation provides no uniform bound on those increases. The remaining constructive problem is to find independent primal and dual tensor trials whose full defects are $o(|k|)$ with a common positive primal limit on the joint scale, as required by the [finite-momentum theorem](finite-momentum-certificate.md).
