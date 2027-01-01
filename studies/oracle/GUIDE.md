# When does one more observation help ridge regression?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#oracle) · [Full paper](../../docs/papers/oracle.pdf) · [Source](../../studies/oracle/paper.md) · [Lean](../../formal/Oracle.lean)

**47 · Statistical learning · Significant · 14/20** · Research draft awaiting independent review

A single scalar equation uses the population spectrum to update the penalty. If the number of features stays a fixed fraction below sample size, even keeping the penalty on average loss fixed eventually works, uniformly over all models.

## What we found

For Gaussian features, a nonzero signal and positive noise, one more sample strictly improves the best expected ridge prediction error once the sample count exceeds the feature dimension by a universal constant. The constant is not known.

[Nakkiran, Venkat, Kakade and Ma, Conjecture 1](https://arxiv.org/abs/2003.01897)

**Written proof · Partial check**

Moment identities and quadrature check steps in the Gaussian comparison. The dimension-uniform threshold is proved analytically for an oracle choice of tuning.

## Why it matters

The previous eventual guarantee could require arbitrarily many observations for poorly conditioned features or very weak signals.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The proof shows when one more observation helps across a wide range of regression problems, regardless of signal strength or conditioning. The universal threshold is an existence result, so it cannot yet set a sample budget.

The universal threshold removes all signal, noise and conditioning restrictions in the eventual comparison and applies up to a constant distance from interpolation.

## Connection to the release

A Brascamp–Lieb variance bound for random covariance matrices makes the error estimates uniform even as the population spectrum degenerates.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Insert one and two fresh observations into the same smaller sample. Compare the change in expected risk with the effect of shifting the penalty, keeping enough terms when the leading ones cancel.

Checks Gaussian moments, 36 scalar failures and 396 matrix identities. Independent quadrature finds five small-sample reversals among 336 comparisons, all at a tuning coefficient of 0.98.

[Read the argument](../../studies/oracle/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a weighted moment inequality, positive signal and noise margins and cancellation of fourth moments over rational numbers.

* [Oracle.lean](../../formal/Oracle.lean) — `weighted_square`, `weighted_complement`, `normalized_signal`, `normalized_noise`, `retuned_margin`, `fourth_cancellation`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof gives no practical cutoff. Some small samples get worse with the proposed retuning. It leaves the full conjecture open near and below interpolation and concerns expected risk for Gaussian features.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
