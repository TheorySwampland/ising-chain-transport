# Tensor corrector for the current atom

The source-specific tensor search reaches support twelve with a certified bound

\[
w_0\le0.26845731216378244.
\]

This raw train improves its own support-ten, bond-64 tensor trial, but does **not** improve the earlier bound \(w_0<0.2655927718460583\) from the complete support-ten corrector. A subsequent [symmetry projection](tensor-current-atom-symmetry.md) of this retained train gives the new strongest bound \(w_0\le0.265367016383\). That projected recipe has a larger tensor-sum representation; it is separate from the raw-bond comparison recorded here. Neither result proves zero atom or diffusion.

## Objective

[tensor_current_atom.py](tensor_current_atom.py) uses the zero-momentum source

\[
j=YZ-ZY,\qquad \|j\|^2=2,
\]

and selects a raw anchored tensor train \(v\) by minimizing

\[
\|j-\delta_0Qv\|^2+\lambda\|Qv\|^2,
\qquad \lambda=10^{-8}.
\tag{1}
\]

The physical primitive is \(a=Qv\). Since \(\delta_0q=0\), the complete derivative equals \(\delta_0v\). Its three raw tensor branches retain all support-\(R+1\) terms, including both boundary contributions. The objective reuses the tensor operator action, but replaces the finite-momentum memory source and parameterization. It has no memory prefactor and never divides by \(\eta=4t^2z/(1+t^2)\), which would vanish here.

The regularizer chooses a numerical trial only. The exact certificate omits its penalty and uses

\[
\boxed{w_0\le\frac12\|j-\delta_0a\|^2.}
\tag{2}
\]

This is the normalized atom convention in [local-current-corrector.md](local-current-corrector.md), with physical current \(gj\).

## Controlled search

The first trial reads the exact saved [support-ten primitive](current-primitive-span10.npz) and performs one TT-SVD initialization at raw bond cap 64. The dense vector has 786,432 anchored coefficients and is used only during initialization. Subsequent optimization uses tensor cores, matrix-free Hessian products, and the complete residual action.

The raw compressed seed has numerical atom bound \(0.3198367412\). An overall rescaling improves it to \(0.3161070025\). Two-core updates then select the support-ten trial below. A single continuation appends two exact identity sites to that selected train, preserving it as a support-twelve fallback. No random perturbation, additional support run, or rank grid was used.

Both runs use raw bond cap 64, one numerical regularizer, single-thread execution, and a 300-second selection budget. The first allows at most 120 CG iterations per block; the continuation allows 100. Each completes one bidirectional sweep and part of the second before the time budget stops further updates. Saving and the final objective evaluation add approximately one second in the first retained run and less than half a second in the second. The code now reserves checkpoint time inside the requested budget.

The selected result is checked after every rank truncation. Worsening proposals are backtracked or rejected; the original seed and best selected cores are saved separately. Raw trains are not constrained to the reflection-odd, even-\(Y\) sector. Their unwanted components are penalized by the full residual and remain included in the certificate. This distinguishes these raw bond caps from the earlier [compression diagnostic](corrector-structure.md), which projected symmetry after truncation and could increase exact rank.

## Result

The table displays upward-rounded atom bounds. Exact rational values and selected dyadic cores are retained in the linked certificates.

| Primitive support | Raw bond cap | Initial numerical atom bound | Selected exact atom bound | Certificate |
| --- | ---: | ---: | ---: | --- |
| 10 | 64 | 0.316107003 | 0.280047802499 | [Support ten](tensor-current-atom-span-ten-cap-sixty-four-certificate.json) |
| 12 | 64 | 0.280047803 | 0.268457312164 | [Support twelve](tensor-current-atom-span-twelve-cap-sixty-four-certificate.json) |

The support-twelve continuation lowers the selected tensor bound by about 4.14%. It remains about 1.08% above the strongest existing complete-support trial. This result does not establish that bond 64 is insufficient: optimization is incomplete, several block solves hit their CG limits, and ordinary SVD truncation is not optimal in the residual norm.

The support-ten and support-twelve histories contain 28 and 30 completed block attempts. Of these, 17 and 20 hit the CG iteration cap; 10 and 5 proposals were rejected. Five and six accepted proposals required truncation backtracking. The maximum merged block has 65,536 complex variables; no dense Hessian is formed.

The physical support-twelve primitive has squared norm approximately \(1.29734647843\), and its exact full residual has squared norm approximately \(0.536914624328\). Its raw dyadic archive stores 202,072 real/imaginary core integers. Its residual space includes all 50,331,648 possible anchored words through span thirteen, without enumerating that space during optimization or exact tensor certification.

## Certificate and check

[tensor_atom_certificate.py](tensor_atom_certificate.py) rounds every selected complex core to a 28-bit dyadic grid, projects \(Q\) exactly, applies `raw_delta` at momentum zero, and evaluates (2) using integer tensor contractions. Its source coefficient is exactly the coefficient of word 14 minus word 11. The factor \(1/2\) comes from \(\|j\|^2=2\); no finite-momentum susceptibility prefactor is used.

The support-ten selected dyadic bound is \(0.2800478024982109\), differing from the numerical bound by \(1.90\times10^{-11}\). The support-twelve selected dyadic bound is \(0.26845731216378244\), differing by \(3.93\times10^{-11}\). All exterior rows are included. The helper also reports an optional exact real rescaling; at support twelve it only improves the bound by approximately \(1.11\times10^{-8}\), and the table uses the directly selected primitive.

The exact archives are [support ten](tensor-current-atom-span-ten-cap-sixty-four-certificate.trial.json.gz) and [support twelve](tensor-current-atom-span-twelve-cap-sixty-four-certificate.trial.json.gz). Numerical cores and histories are retained under the same optimizer stems, for example [support-twelve cores](tensor-current-atom-span-twelve-cap-sixty-four.npz) and [history](tensor-current-atom-span-twelve-cap-sixty-four.json). Each `-seed.npz` preserves its original tensor fallback. New optimizer and certificate runs refuse to replace retained output archives.

Both exact archives were reloaded and every certificate scalar recomputed successfully. The support-twelve exact contraction and readback took approximately 128 and 120 seconds, respectively; these were certificate operations, not additional optimization runs.

The source normalization was checked against the analytic support-two optimum \(7840000/11112481\), with numerical discrepancy \(1.11\times10^{-16}\); the exact helper independently reproduces that rational result. The two-core embedding discrepancy stayed below \(3.69\times10^{-14}\). Middle-block checks of Hessian symmetry, the quadratic prediction, and mixed-gauge norm stayed below \(7.78\times10^{-16}\), \(2.14\times10^{-14}\), and \(5.05\times10^{-14}\), respectively. These checks validate the new source/objective integration, not global optimization or an asymptotic transport claim.

## Reproduction

Choose new output names to preserve the retained trials. The first selection is:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
PYTHONDONTWRITEBYTECODE=1 \
uv run research/ising-energy-diffusion/work/tensor_current_atom.py \
    --primitive research/ising-energy-diffusion/work/current-primitive-span10.npz \
    --initial-bond 64 --max-bond 64 --regularizer 1e-8 \
    --sweeps 2 --cg-maxiter 120 --seconds-per-role 300 --check \
    --output <new-support-ten-result.json>
```

For the single support continuation, replace the primitive argument with `--seed-npz <selected-support-ten-cores.npz> --span 12`, and use `--cg-maxiter 100`. The certificate command is:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/work/tensor_atom_certificate.py \
    --from-npz <selected-cores.npz> --metadata <matching-result.json> \
    --bits 28 --output <new-certificate.json>
```

## Remaining issue

The test shows that a current-specific tensor corrector can improve its residual when support is extended, while retaining an exact full-generator certificate. Under the controlled budget it does not beat the strongest existing current-atom bound. An improved optimizer, a different constrained tensor representation, or an analytic all-support construction would be separate next steps. Nothing here supplies residual convergence to zero, the sharp all-scale norm-residual tradeoff, or the joint momentum-frequency limit required for diffusion.
