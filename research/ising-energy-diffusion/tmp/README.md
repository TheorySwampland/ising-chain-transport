# Retained tensor seed

This directory preserves the initial support-six TT-SVD warmstart probe and its rank-two, rank-four, rank-eight, and rank-sixteen core archives. The probe reads the exact full-space trial archive in `../work/` and reports coefficient-compression costs before and after scalar optimization. It was used to initialize the [physical optimizer](../work/tensor-optimizer.md); that optimizer now implements its own archive-to-core initialization, so these files are provenance rather than a required execution dependency.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run research/ising-energy-diffusion/tmp/tensor_warmstart_probe.py
```

This command regenerates the four seed archives. Final optimized cores and exact response certificates are stored under `../work/`.

## Local quadratic prototype

[tensor_local_cache_probe.py](tensor_local_cache_probe.py) preserves an experimental cached-environment evaluation of a single-core quadratic form. The retained [corewise optimizer](../work/tensor-core-optimizer.md) instead uses a persistent Hessian graph. The prototype is not an execution dependency of the saved physical trials.

## Two-core embedding probe

[tensor_two_core_embedding_probe.py](tensor_two_core_embedding_probe.py) preserves the focused identity-embedding and untruncated SVD-reconstruction checks used to develop the [two-core optimizer](../work/tensor-two-core-optimizer.md). The retained production code also checks selected block objectives and keeps complete accepted-trial histories.
