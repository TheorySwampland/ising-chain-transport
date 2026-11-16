# A stable permutation bulk and its source boundary

Date: 2026-11-15. Status: an explicit noncommuting tensor satisfying the standard bulk divergence identity, together with a closure obstruction for its uniform auxiliary boundary contraction. The bulk and Hilbert tail requirements can be met simultaneously; that does not solve endpoint source matching for either adjoint input.

## Exact noncommuting bulk

Use the split two-site density $k$ from [the local-divergence note](product-bulk-divergence-obstruction.md). Let $\mathsf P_{a,i}$ swap a two-dimensional auxiliary spin with physical site $i$. For any complex $\lambda$, put

$$
\mathbb A_i=\lambda\mathsf P_{a,i},\qquad
\mathbb B_i=-i\lambda k_{a,i}\mathsf P_{a,i}.
$$

Then the exact identity is

$$
\boxed{i[k_{12},\mathbb A_1\mathbb A_2]
=\mathbb B_1\mathbb A_2-\mathbb A_1\mathbb B_2.}
\tag{1}
$$

This holds at the actual couplings, without an integrable-Hamiltonian assumption. Indeed,
$\mathsf P_{a,1}k_{a,2}=k_{12}\mathsf P_{a,1}$ and
$\mathsf P_{a,1}\mathsf P_{a,2}k_{12}
=k_{a,1}\mathsf P_{a,1}\mathsf P_{a,2}$.
Substitution proves (1). The two-site density includes the half-onsite terms; completing a finite interval still requires the missing endpoint halves and the exterior Ising bonds.

The Pauli expansion of the swap gives

$$
A_I=\frac\lambda2 I,\quad A_X=\frac\lambda2 X,\quad
A_Y=\frac\lambda2 Y,\quad A_Z=\frac\lambda2 Z.
$$

These auxiliary tensors do not commute. Their norm transfer operator is particularly simple:

$$
\boxed{\mathcal T=\sum_sA_s\otimes\overline{A_s}
=|\lambda|^2|\Phi\rangle\langle\Phi|,
\qquad |\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2.}
\tag{2}
$$

Thus $\rho(\mathcal T)=|\lambda|^2$. For $|\lambda|<1$, every fixed finite endpoint contraction has exponentially decaying shell norm and lies in the generator domain by the transfer criterion in the cited note. This supplies a concrete stable, noncommuting bulk after the scalar and commuting-bulk exclusions. It supplies no source equation at the endpoints.

## Uniform auxiliary boundary cannot match a local source

Consider the uniform contraction with a fixed $2\times2$ matrix $K$. For a canonical word $W=P_0\cdots P_{n-1}$, let

$$
b_{\lambda,K}(W)
=r^n\operatorname{tr}(K\,P_0P_1\cdots P_{n-1}),
\qquad r=\lambda/2.
\tag{3}
$$

This includes ordinary fixed left/right boundary vectors through a rank-one $K$, as well as their finite linear combinations at the same $\lambda$. Interior identity letters are allowed. Let $b=b_{\rm loc}+b_{\lambda,K}$ with $b_{\rm loc}$ finite local.

For $0<|\lambda|<1$, if $\delta b$ is finite local, then $K=0$. Hence this uniform contraction cannot invert either $p_1=XIZ-ZIX$ or $p_2=XZZ-ZZX$ by adding a finite local correction.

To prove the statement, take a canonical test word of span larger than both the source and $\delta b_{\rm loc}$. Skew-adjointness gives $b_{\lambda,K}(\delta W)=0$. Let $\mathcal M_\to(W)=P_0\cdots P_{n-1}$ and $F=gX+hZ$. At fixed span the onsite contributions multiply to $i[F,\mathcal M_\to(W)]$.

First choose words whose two endpoints are $X$. No bond contracts an endpoint. The forward-product images of the left and right exterior bond terms are respectively $2i\mathcal M_\to(W)$ and $-2i\mathcal M_\to(W)$, so their common factor $r^{n+1}$ cancels. The sum of the span-preserving bond images vanishes as well. Varying the interior letters makes $\mathcal M_\to(W)$ run over a basis of $M_2(\mathbb C)$, while the span can remain arbitrarily large by identity padding. Thus

$$
\operatorname{tr}(K\,i[F,\mathcal M_\to(W)])=0
\quad\text{for all such products},\qquad [K,F]=0.
\tag{4}
$$

Next choose words whose first endpoint is $X$ and whose final two letters are $ZZ$. Again there is no endpoint contraction. Only the left exterior bond contributes a forward-product image, equal to $2i\mathcal M_\to(W)$. The span-preserving bond terms contribute its negative, since the unweighted bond sum telescopes to zero. The onsite term vanishes by (4). Hence

$$
\boxed{b_{\lambda,K}(\delta W)
=2i(r-1)r^n\operatorname{tr}(K\mathcal M_\to(W)).}
\tag{5}
$$

The remaining interior letters again allow every Pauli matrix product. For nonzero $r$, equation (5) therefore forces $K=0$ unless $r=1$. The exceptional value is $\lambda=2$, outside the stable region of (2). At that value a nonzero $K$ has nonsummable shell norm: arbitrarily long identity-padded words retain a nonzero coefficient. Thus it supplies no nonzero Hilbert vector of the form (3).

The zero value $\lambda=0$ gives no tail. In every stable uniform case a finite source equation therefore reduces to a finite primitive, which the established [adjoint range theorem](adjoint-short-source-range.md) excludes for a nonzero combination of $p_1,p_2$.

## Remaining boundary problem

This example separates three requirements that should not be conflated. Noncommutativity can satisfy bulk cancellation, and strict transfer stability can guarantee a Hilbert vector and graph-domain convergence. The uniform endpoint contraction still fails the finite source equation because its span-changing seams have the wrong weights.

The argument does not cover end tensors depending separately on the first and last physical letters, auxiliary transitions into and out of the bulk block, or a general noncommuting MPO. Such extensions must solve the explicit endpoint and exterior equations while retaining a stable transfer sector. No matched primitive is constructed here. The result narrows the remaining finite-dimensional boundary problem without inferring either a Hilbert inverse or its general impossibility.

The subsequent [endpoint closure theorem](permutation-endpoint-closure.md) covers arbitrary one-letter endpoint tables and arbitrary span envelopes. Its polynomial boundary certificate forces every Hilbert tail in that larger class to terminate. Wider physical caps and general recurrent auxiliary sectors remain outside that exclusion; their complete boundary equations are recorded there.
