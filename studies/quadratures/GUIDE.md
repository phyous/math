# How much uncertainty is left when we know the correlations?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#quadratures) · [Full paper](../../docs/papers/quadratures.pdf) · [Source](../../studies/quadratures/paper.md) · [Lean](../../formal/Quadratures.lean)

**08 · Quantum information · Significant · 19/20** · Research draft awaiting independent review

A small part of a wave can sit very far from the rest. It carries much of the variance while adding little entropy. Adjusting all the packets together makes the correlations exact, even before taking the limit.

## What we found

Knowing how position and momentum vary together can raise the minimum uncertainty in their measurement outcomes. We derive the sharp increase and a rule for several coupled systems. The same limit can be approached even by a single pure quantum state.

[Equation 29 · Walborn and Cerf](https://arxiv.org/abs/2612.43831v1)

[Equation 29 · Walborn and Cerf](https://arxiv.org/abs/2612.43831v1)

## Why it matters

The ordinary uncertainty principle can miss information hidden in correlations. The bound also tells us how much information a receiver using a fixed Gaussian measurement can extract from an optimally chosen set of signals.

**Potential impact 19/20** · Research 4/4 · Practice 2/4 · Advance 4/4 · Reach 3/4

A sharp uncertainty bound settles a conjecture and gives a way to choose how to encode quantum signals across coupled measurements. Finding the best encoding can still require a difficult optimization.

Proves a December conjecture on position and momentum, extends it to coupled measurements and gives a Gaussian signaling rule at a fixed input covariance.

## Connection to the release

A recent theorem on three weighted measurements gives a second proof for one mode. Gaussian interpolation and a matrix multiplier allow many modes, joint readings and a prescribed covariance.

## Proof and calculations

Move from complex Gaussian coordinates to the actual measurement and track how fast entropy changes. A matrix bound handles several measurement settings together. A superposition of separated wave packets shows the bound is sharp.

Checks 288 moment matrices, nine entropy slopes and 1,200 measurement comparisons. A separate calculation tests 400 variance identities and 1,395 perturbations of a two-mode example. Five wave calculations hold the moments fixed.

[Read the argument](../../studies/quadratures/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a finite rational conditional Cauchy–Schwarz inequality for complex amplitudes, the loss from hidden coordinates, a supporting inequality and a one-mode covariance comparison. The entropy interpolation, matrix duality and pure-state construction are on paper.

* [Quadratures.lean](../../formal/Quadratures.lean) — `square`, `residual`, `finiteResidual`, `conditionalCauchy`, `hiddenLoss`, `supportBound`, `smallAxis`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The states have finite second moments. If one measurement reads a full set of commuting variables, only a pure Gaussian can achieve the exact minimum. The matrix optimization can still be difficult.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
