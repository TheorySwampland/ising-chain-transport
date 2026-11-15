# Certified finite frequency momentum curvature

The exact combined curvature $\mathcal C_2(\eta)$ is positive at $\eta=3$ and $\eta=10$, as certified below by full-generator residuals. The two insertion terms have opposite signs and nearly cancel. At smaller frequencies the same calculation does not resolve the omitted-support error. No zero-frequency conclusion or diffusion coefficient is inferred.

## Real representation

Use the fixed-density projection and current endpoint from [momentum-curvature.md](momentum-curvature.md). In the real anchored Pauli basis, write

$$
A=iK_0,\qquad C=V_1,\qquad D=iV_2,\qquad
K=\eta-A,\qquad u=|ZY\rangle,\qquad c=\frac{4g^2}{\chi}.
$$

Here $A$ and $D$ are real antisymmetric, $C$ is real symmetric, and $\|C\|,\|D\|\le2$. Let $T$ multiply each word by $(-1)^{\#Y}$. The energy projection commutes with $T$, and

$$
TAT=-A,\quad TCT=-C,\quad TDT=-D,\quad Tu=-u.
$$

Consequently $TK$ and $TD$ are symmetric, $TC$ is antisymmetric, and $K^{-\mathsf T}u=-TK^{-1}u$. The resolvent satisfies $\|K^{-1}\|\le\eta^{-1}$.

Define the exact vectors

$$
Ky=u,\qquad Kz=Cy,\qquad Kp=-Cz-\frac12Dy.
\tag{1}
$$

The curvature is

$$
\frac{\mathcal C_2(\eta)}c
=y^{\mathsf T}TCz+\frac12y^{\mathsf T}TDy.
\tag{2}
$$

The third solve is used to sharpen the error enclosure. It does not change the physical observable.

## Stationary functional

For arbitrary real local trial vectors $Y,Z,P$ orthogonal to energy, put

$$
\mathscr L(Y,Z,P)
=Z^{\mathsf T}TKZ-2Z^{\mathsf T}TCY
+\frac12Y^{\mathsf T}TDY
+2P^{\mathsf T}T(KY-u).
\tag{3}
$$

Using the symmetry properties above, its three first derivatives vanish at $(y,z,p)$ exactly when (1) holds. At that stationary point, $\mathscr L(y,z,p)=\mathcal C_2/c$. This quadratic functional turns trial-vector errors into second-order errors, which is substantially sharper than multiplying the first residual norm by a resolvent norm.

Compute full-space residuals

$$
r_y=KY-u,\qquad
r_z=KZ-CY,\qquad
r_p=KP+CZ+\frac12DY.
$$

Define rigorous upper bounds

$$
e_y=\frac{\|r_y\|}{\eta},\qquad
e_z=\frac{2e_y+\|r_z\|}{\eta},\qquad
e_p=\frac{2e_z+e_y+\|r_p\|}{\eta}.
\tag{4}
$$

Then $\|y-Y\|\le e_y$, $\|z-Z\|\le e_z$, and $\|p-P\|\le e_p$. The error estimate is

$$
\boxed{
|\mathcal C_2-c\mathscr L(Y,Z,P)|
\le c\left(2e_ze_y+e_z\|r_z\|+e_y^2+2e_p\|r_y\|\right).}
\tag{5}
$$

To prove it, let $a=y-Y$, $b=z-Z$, $d=p-P$. Stationarity and the quadratic nature of (3) give

$$
\mathscr L(Y,Z,P)-\mathscr L(y,z,p)
=b^{\mathsf T}TKb-2b^{\mathsf T}TCa
+\frac12a^{\mathsf T}TDa+2d^{\mathsf T}TKa.
$$

The residual equations imply $Ka=-r_y$ and $Kb=Ca-r_z$, reducing the right side to

$$
-b^{\mathsf T}TCa-b^{\mathsf T}Tr_z
+\frac12a^{\mathsf T}TDa-2d^{\mathsf T}Tr_y.
$$

Cauchy–Schwarz, $\|T\|=1$, and $\|C\|,\|D\|\le2$ prove (5). The argument is on the infinite-volume fluctuation space and does not assume a spectral gap or truncation convergence.

The implementation also intersects this enclosure with the elementary bound around $c[Y^{\mathsf T}TCZ+Y^{\mathsf T}TDY/2]$:

$$
c\left(2e_y\|Z\|+2\|Y\|e_z+2e_ye_z+2e_y\|Y\|+e_y^2\right).
\tag{6}
$$

Equation (6) follows by expanding the two bilinear forms and bounding their errors separately. At low frequency it can be smaller than (5), though both are too weak in the reported low-frequency cases.

## Exact residual evaluation

[curvature_resolvent.py](curvature_resolvent.py) uses sparse numerical solves on all anchored words of support at most $r$ only to choose $Y,Z,P$. Each numerical vector is rounded to the grid $2^{-44}\mathbb Z$ and projected orthogonally to energy with rational arithmetic. The exact energy vector is proportional to the integer vector $(2000,2800,1809)$ on $(ZZ,X,Z)$, whose squared norm is $15112481$.

The full untruncated commutator is then applied to each trial vector with integer arithmetic. In particular all output words of support $r+1$ are retained in the residual; setting this exterior part to zero would invalidate the certificate. Both boundary operators and their energy projections are also evaluated rationally. All norms in (4)–(6) are rounded upward using an integer square root, and all subsequent bounds are exact fractions. The JSON files retain the rational interval endpoints. Numerical solver tolerance and rounding of the trial vectors are therefore included in the residual, rather than assumed negligible.

This certifies a finite-frequency result from finite trial vectors. It does not turn a finite support cutoff into a controlled long-time approximation.

## Result

At support eight, the trial space has $3\,4^7=49152$ basis vectors. The exact curvature lies in the following intervals, whose displayed decimal endpoints are rounded outward:

| $\eta$ | Trial two-$V_1$ term | Trial cosine term | Certified interval for $\mathcal C_2(\eta)$ |
| --- | ---: | ---: | --- |
| $10$ | $-0.00181540778313$ | $0.00350049059800$ | $[0.00168508280480,\ 0.00168508282496]$ |
| $3$ | $-0.0180249604557$ | $0.0188407079416$ | $[0.00065257106653,\ 0.00097892390497]$ |
| $1$ | $-0.146619802335$ | $0.101665513222$ | $[-2.46645655908,\ 2.37654798084]$ |

Only the combined interval is certified; the two separately displayed terms are trial values. The strong cancellation at $\eta=3$ is resolved with a positive remainder. At $\eta=1$, even the sign remains uncertified, despite similar trial values across cutoffs. At $\eta=0.3$ the support-five and support-seven enclosures are wider still and give no useful constraint on the low-frequency behavior.

For comparison, support-seven gives $\mathcal C_2(3)\in[0.00020397611115,0.00142761372671]$. The support-eight computation tightens an already positive certificate rather than relying on the close agreement of decimal central values. The retained data are [support five](curvature-span5.json), [support seven](curvature-span7.json), and [support eight](curvature-span8.json).

The [finite-momentum check](check_curvature_resolvent.py) compares the insertion formula with a direct nonzero-momentum matrix resolvent at support four and $\eta=1,3,10$. It also compares the exact rational trial center with the floating-point insertion result. All checks passed. This independently tests the sine/cosine signs within the finite trial problem; the infinite-volume enclosure follows from the residual argument above.

Reproduce the principal result with:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/curvature_resolvent.py --span 8 --eta 10 3 1 --output research/ising-energy-diffusion/work/curvature-span8.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run research/ising-energy-diffusion/work/check_curvature_resolvent.py
```

## Consequence

The [Ward identity](curvature-ward.md) identifies the missing low-frequency cancellation as $\eta\widehat J_2(\eta)/(2\chi)\to D^2$ when $M_0\to D$. The present certificates substantiate the combined curvature at positive frequency and expose the growth of the required tail control; they do not establish that Abel limit. Extending the cutoff is worthwhile only if it tests a specific low-frequency hypothesis or is paired with a sharper analytic treatment of the exterior sector.
