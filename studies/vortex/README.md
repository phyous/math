# Unavoidable cancellation and sharp sampling exponents for stochastic vorticity transport near Type I collapse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/vortex.pdf) · [Review](review.md) · [Lean](../../formal/Vortex.lean)

If a Navier–Stokes flow approaches a Type I singularity under the stated bound, backward paths with positive and negative contributions must nearly cancel. Even ideal changes of sampling probabilities then require a growing power of the inverse time remaining.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py vortex` and `lean formal/Vortex.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Two smooth stretching vortices give exact ordinary and optimal variance. Independent quadrature and a radial moment equation check 24 stretch factors in each. A three-dimensional test checks all 81 gradient covariance entries and 500 ordered products.

The statements assume a finite-time singularity and a Type I bound in a finite spatial norm. The returning example relies on unverified profile tracking from OpenAI's Paper V. The cost concerns independent likelihood-weighted paths, with no lower bound on other algorithms.

Nine proofs check the sign variance, a pressure test, the gain over long windows, iteration, moment comparison and algebra from the finite examples.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
