# Order adaptation and testing in separated Gaussian mixtures with unknown covariances

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ordercost.pdf) · [Review](review.md) · [Lean](../../formal/Ordercost.lean)

When all components share one unknown covariance, the best worst-case penalty for learning their count is proportional to the square root of log sample size. When each covariance can differ, one fit achieves the count-informed rates up to a constant.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ordercost` and `lean formal/Ordercost.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

A determinant search through 12 components, exact endpoint signs, reconstructed moment and weight checks, a failed weight-floor control and rational cosine cancellations through 100 components.

The penalty is relative to the corresponding known-count benchmark over all separations. Absolute estimation rates are slower in the unshared model. Dimension and count budget are fixed, weights are bounded below, and the covariance model is specified.

Checks the zero set and sign of a folded polynomial, the three-component moment identity and a finite likelihood comparison. The analytic, transport and statistical arguments are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
