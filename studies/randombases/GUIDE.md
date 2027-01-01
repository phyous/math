# How many random measurements reveal quantum steering?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#randombases) · [Full paper](../../docs/papers/randombases.pdf) · [Source](../../studies/randombases/paper.md) · [Lean](../../formal/Randombases.lean)

**77 · Quantum information · Significant · 13/20** · Research draft awaiting independent review

For m independent random bases with m log(d)/d approaching c, the largest compatible visibility times m approaches the root z ≥ 1 of z − 1 − log(z) = c. A spectral test and an explicit joint simulation attain the same limit.

## What we found

At twice the threshold visibility for steering with all projective measurements, the number of random bases needed is about 2.678 times the dimension divided by its natural logarithm. At just 10% above threshold the factor grows to about 50.09.

[Huang, Open questions, §8](https://doi.org/10.5281/zenodo.25527029)

**Written proof · Partial check**

The finite parent measurement and covariance calculations check the ingredients. The random-setting threshold is a limit for a specified noise model.

## Why it matters

A short list of measurements can hide steering even when a shared state is clear enough to reveal it. The result predicts how long a random list must be in high dimension.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

A matching simulation and witness give the sharp random-setting count for steering near the projective threshold. This is a large-dimension result for white noise, with the optimal designed constant open.

The result gives a sharp random-design answer to the steering settings question and determines the required order even for optimized measurements at fixed relative visibility.

## Connection to the release

Combines Gaussian large deviations, integration over orthonormal bases and a construction of positive matrix-valued distributions with specified marginals.

## Proof and calculations

A rare long sum of vectors gives the limiting obstruction to joint simulation. A change of probability measure favors such sums and averages them into a candidate joint measurement. Orthogonality cancels its largest errors, leaving a small correction that preserves positivity.

Checks 144 Gaussian covariance blocks, 77 angular eigenrelations and an exact 2,187-outcome parent with all 21 prescribed marginals. A linear correction fails positivity at 129 outcomes.

[Read the argument](../../studies/randombases/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a rational regression identity, linear and quadratic marginal averages over independent rows and the scalar square-root bound. The probability estimates are on paper.

* [Randombases.lean](../../formal/Randombases.lean) — `affine_square`, `product_variance`, `restore_removed`, `square_parent_marginal`, `square_parent_total`, `root_bound`, `regression`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These are large-dimension limits for complex Haar bases and white noise at fixed relative distance above threshold. Other designs may use fewer settings. The number of repetitions per setting is a separate question.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
