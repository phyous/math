# How close must weak lensing measurements get to rule out a second expansion rate?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#sheargap) · [Full paper](../../docs/papers/sheargap.pdf) · [Source](../../studies/sheargap/paper.md) · [Lean](../../formal/Sheargap.lean)

**135 · Time-delay cosmography · Minor · 9/20** · Research draft awaiting independent review

The benchmark requires at least 37.6387 angular mass units when coverage starts at 15 stellar radii and 16.8895 units when it starts at 29. In a different experiment with the reference lens fixed, the surviving ambiguity can shrink as the tenth or eleventh power of a narrow gap in coverage.

## What we found

In a benchmark with two Hubble constants 8.47% apart, the dividing line for exact shear coverage extending to infinity is about 14.83136 stellar radii. Starting closer rules out the pair. Starting farther out allows smooth examples. One pair agrees from radius 16 outward even with 27% of its projected mass in that region.

[Galaxy-Halo Mass Witnesses with Finite Time Delays and Identical Stellar Spectra · H. C. Jung, §6](https://doi.org/10.5281/zenodo.25727334)

**Written proof · Exact certificate**

Intervals enclose the benchmark boundary, including the continuous radii. It is a statement about one idealized lens with shear known out to infinity.

## Why it matters

Gravity changes the arrival times of images of a distant source. Weak lensing farther out can test how much hidden mass is available to mimic a change in the inferred cosmic expansion rate.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

An exact exclusion radius of 14.83136 replaces a feasible radius of 29 and tells us how far inward a shear survey would have to reach. The threshold applies to one spherical lens with perfect continuous data.

For one published three-image lens benchmark the analysis gives the exact coverage needed to exclude a second Hubble constant, even with unrestricted shared matter beyond the first measured radius.

## Connection to the release

Positive measures and polynomial moment inequalities turn the physics of a lens into bounds that cover every nonincreasing spherical mass profile in the stated class.

## Proof and calculations

Continuous exterior shear fixes the density there and the total angular mass. Write the remaining matter as positive mixtures of filled balls. Bounds on every possible radius identify the least mass and the first feasible gap. A separate shell expansion gives the sharp powers when coverage approaches the stars.

Interval arithmetic verifies twelve nonlinear systems and inequalities over all radii. A separate smooth example solves fifteen equations and matches the shear throughout the observed part of the halo.

[Read the argument](../../studies/sheargap/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the delay and flux algebra, elimination of the unknown source position, the change of variables for exceptional responses, the cusp identity and four pointwise moment bounds.

* [Sheargap.lean](../../formal/Sheargap.lean) — `delayScaling`, `eliminatePosition`, `fluxRemainder`, `pivot`, `cuspBalance`, `sq`, `lowerTen`, `upperTen`, `lowerNine`, `upperNine`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The threshold is specific to a spherical three-image benchmark, its prescribed local image transformations, one fixed delay and exact continuous shear. The stellar potential is held fixed. No survey data or equilibrium law for the remaining matter enter the test.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
