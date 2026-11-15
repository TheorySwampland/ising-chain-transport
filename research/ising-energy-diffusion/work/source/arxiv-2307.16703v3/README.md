# Source provenance

The coefficient-tail derivation uses §IV of [Chiba, arXiv:2307.16703v3](https://arxiv.org/html/2307.16703v3#S4). A local HTML cache was retrieved on 2026-11-15 and has SHA-256 `f47a72b180b865c0e2ee29b6cb2ac49b0b3c89804ec51b6e3a92379cb7e9f7ca`.

The page identifies its license as the arXiv perpetual non-exclusive license. The full article cache remains local and is excluded from version control. The repository retains the source link, version, checksum, and the new residual-propagation derivation in [quasilocal-charge-tail.md](../../quasilocal-charge-tail.md).

To retrieve the cited version for inspection:

```sh
curl --fail --location https://arxiv.org/html/2307.16703v3 \
    --output research/ising-energy-diffusion/work/source/arxiv-2307.16703v3/article.html
shasum -a 256 research/ising-energy-diffusion/work/source/arxiv-2307.16703v3/article.html
```

The checksum identifies the local rendering used in the derivation. Future HTML rendering or page furniture may change even when the cited paper version remains the same.
