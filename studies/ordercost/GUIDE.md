# What does it cost to learn how many Gaussian components there are?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ordercost) · [Full paper](../../docs/papers/ordercost.pdf) · [Source](../../studies/ordercost/paper.md) · [Lean](../../formal/Ordercost.lean)

**65 · Statistical inference · Significant · 14/20** · Research draft awaiting independent review

For three components with a common covariance the order-testing and parameter-risk transitions both use the twelfth power of separation. With individual covariances they use powers 16 and 20. The room between these powers makes reliable count selection possible before the faster estimation regime begins.

## What we found

When all components share one unknown covariance, the best worst-case penalty for learning their count is proportional to the square root of log sample size. When each covariance can differ, one fit achieves the count-informed rates up to a constant.

[Source problem · adaptation to component count](https://arxiv.org/abs/2612.46005)

**Written proof · Partial check**

Finite determinants and moments check the extremal constructions. The rate proof distinguishes common from unequal covariances and fixes the underlying statistical experiment.

## Why it matters

A broader Gaussian peak can hide several narrower ones. Whether estimating the number of components is as hard as recovering their parameters determines the cost of adapting to an unknown count.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Component-count adaptation has sharply different costs with common and separate covariances across all separations. The benchmark depends on the model and requires a positive weight floor.

The comparison isolates an unavoidable cost of estimating the number of components. The cost changes when a common unknown covariance is replaced by separate ones.

## Connection to the release

The backward heat operator removes variance from a polynomial moment sequence. Implicit differentiation and positivity then construct two different component counts that are nearly impossible to tell apart.

## Proof and calculations

Recent inverse moment bounds control a small-model selector. To prove that the logarithmic penalty is necessary under covariance sharing, we build mixtures with consecutive counts and nearly equal weights that match all moments through degree 2k minus one.

A determinant search through 12 components, exact endpoint signs, reconstructed moment and weight checks, a failed weight-floor control and rational cosine cancellations through 100 components.

[Read the argument](../../studies/ordercost/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the zero set and sign of a folded polynomial, the three-component moment identity and a finite likelihood comparison. The analytic, transport and statistical arguments are on paper.

* [Ordercost.lean](../../formal/Ordercost.lean) — `residual_pos`, `residual_zero`, `three_to_two`, `event_quadratic`, `event_bound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The penalty is relative to the corresponding known-count benchmark over all separations. Absolute estimation rates are slower in the unshared model. Dimension and count budget are fixed, weights are bounded below, and the covariance model is specified.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
