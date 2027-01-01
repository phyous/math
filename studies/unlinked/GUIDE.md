# How many regression formulas can fit the same unlinked data?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#unlinked) · [Full paper](../../docs/papers/unlinked.pdf) · [Source](../../studies/unlinked/paper.md) · [Lean](../../formal/Unlinked.lean)

**30 · Statistical identifiability · Significant · 14/20** · Research draft awaiting independent review

With d independent non-Gaussian predictors and all moments, at most d! different lists of absolute weights can occur. Smooth strongly log-concave laws attain this number even after the weights are sorted. With only finite variance the largest possible dimension is d minus two for d at least two.

## What we found

For independent predictors of unit variance with at most one Gaussian, two predictors allow at most eight coefficient vectors. With three or more, the largest possible dimension of the solution set is the number of predictors minus two. If all moments exist, a sharp factorial bound replaces the continuum.

[Balabdaoui, Slawski and Steffani, closing conjecture on pages 11–12](https://arxiv.org/abs/2507.14986v1)

**Written proof · Partial check**

The interval boxes support the construction with three predictors. The two-predictor ceiling and the smooth continuum require the functional argument for independent variables.

## Why it matters

Knowing the exact predictor and response distributions can still leave different regression weights after accounting for sign changes and relabeling.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

The factorial bound for unequal predictor laws and the two-predictor ceiling constrain what separate data can determine. The matching continuum uses a classical family of laws. The analysis assumes independent standardized predictors with at most one Gaussian.

This settles a proposed identification principle and gives sharp limits on what separate predictor and response samples can determine.

## Connection to the release

Power series, zeros of entire functions and a dilation identity convert distributional equality into exact restrictions on the coefficient set.

## Proof and calculations

Every equivalent vector must maximize some non-Gaussian coordinate in its family if all moments exist. Otherwise a contraction forces Gaussianity. A separate two-variable argument only needs variance, and explicit characteristic functions give continuous ambiguities in higher dimensions.

Compares 62,464 finite coefficient rows, all 5,040 orders of seven geometric blocks and 288 rigorously bracketed points in a three-predictor continuum.

[Read the argument](../../studies/unlinked/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the moment growth step, factorial induction from coordinate covers, separation of dilation intervals, block concatenation and density inequalities.

* [Unlinked.lean](../../formal/Unlinked.lean) — `moment_step`, `sum_bound`, `factorial_bound`, `separated_products`, `pow_sum`, `concatenate`, `density_constants`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Predictors have unit variance and at most one is Gaussian. Candidate models share the same independent noise law. This is a population identifiability result and gives no finite-sample reconstruction guarantee.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
