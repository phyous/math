# How much uncertainty is left when we know the correlations?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#quadratures) · [Full paper](../../docs/papers/quadratures.pdf) · [Source](../../studies/quadratures/paper.md) · [Lean](../../formal/Quadratures.lean)

**49 · Quantum information · Significant · 14/20** · Research draft awaiting independent review

A small part of a wave can sit very far from the rest. It carries much of the variance while adding little entropy. Adjusting all the packets together makes the correlations exact, even before taking the limit.

## What we found

Walborn and Cerf proposed a sharper uncertainty bound for position and momentum. We prove a formula for joint measurements of many modes and determine when the bound is attained. Finding its value can still require a difficult optimization.

[Equation 29 · Walborn and Cerf](https://arxiv.org/abs/2612.43831v1)

[Equation 29 · Walborn and Cerf](https://arxiv.org/abs/2612.43831v1)

**Written proof · Partial check**

The checks test covariance identities and perturbations. The entropy proof supplies the general bound, the exact-covariance construction and the distinction between a minimum and an infimum.

## Why it matters

The ordinary uncertainty principle can miss information hidden in correlations. The bound also tells us how much information a receiver using a fixed Gaussian measurement can extract from an optimally chosen set of signals.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Walborn and Cerf proposed the formula and a one-mode route. The new proof covers joint measurements across modes and determines when equality can hold. It leaves a covariance optimization to solve.

Proves a December conjecture on position and momentum, extends it to coupled measurements and gives a Gaussian signaling rule at a fixed input covariance.

## Connection to the release

A recent theorem on three weighted measurements gives a second proof for one mode. Gaussian interpolation and a matrix multiplier allow many modes, joint readings and a prescribed covariance.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Move from complex Gaussian coordinates to the actual measurement and track how fast entropy changes. A matrix bound handles several measurement settings together. A superposition of separated wave packets shows the bound is sharp.

Checks 288 moment matrices, nine entropy slopes, 1,224 measurement comparisons and 54 Gaussian parameter combinations. Separate calculations test two-mode perturbations and the entropy of displaced packets.

[Read the argument](../../studies/quadratures/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a finite rational conditional Cauchy–Schwarz inequality for complex amplitudes, the loss from hidden coordinates, a supporting inequality and a one-mode covariance comparison. The entropy interpolation, matrix duality and pure-state construction are on paper.

* [Quadratures.lean](../../formal/Quadratures.lean) — `square`, `residual`, `finiteResidual`, `conditionalCauchy`, `hiddenLoss`, `supportBound`, `smallAxis`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The states have finite second moments. If one measurement reads a full set of commuting variables, only a pure Gaussian can achieve the exact minimum. The matrix optimization can still be difficult.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
