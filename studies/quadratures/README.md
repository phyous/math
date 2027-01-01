# Sharp joint quadrature entropy at fixed covariance and Gaussian measurement ensembles

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/quadratures.pdf) · [Review](review.md) · [Lean](../../formal/Quadratures.lean)

Walborn and Cerf proposed a sharper uncertainty bound for position and momentum. We prove a formula for joint measurements of many modes and determine when the bound is attained. Finding its value can still require a difficult optimization.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py quadratures` and `lean formal/Quadratures.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py && python3 packets.py
```

Checks 288 moment matrices, nine entropy slopes and 1,200 measurement comparisons. A separate calculation tests 400 variance identities and 1,395 perturbations of a two-mode example. Five wave calculations hold the moments fixed.

The states have finite second moments. If one measurement reads a full set of commuting variables, only a pure Gaussian can achieve the exact minimum. The matrix optimization can still be difficult.

Checks a finite rational conditional Cauchy–Schwarz inequality for complex amplitudes, the loss from hidden coordinates, a supporting inequality and a one-mode covariance comparison. The entropy interpolation, matrix duality and pure-state construction are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
