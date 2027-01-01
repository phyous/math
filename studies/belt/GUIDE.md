# How much hidden mass could Gaia miss in a thin shell?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#belt) · [Full paper](../../docs/papers/belt.pdf) · [Source](../../studies/belt/paper.md) · [Lean](../../formal/Belt.lean)

**132 · Solar system gravity · Minor · 9/20** · Research draft awaiting independent review

A weighted combination of responses at four radii retains at least 99.98% of the best worst-case linear sensitivity in the numerical model. On the same data, applying a 16-layer fit to an inner-edge shell gives only 85.3% coverage at a published trial mass. Correcting that fit for all radii yields a limit of 4.53 × 10²¹ kg.

## What we found

A new analysis of 183,497 Gaia transits gives a nominal 95% limit of about 2.97 × 10²¹ kg of extra spherical mass between 1.5 and 3.5 astronomical units. It allows any radial distribution, even a single shell at either edge. Broader calibration and gravity fits raise the limit to 5.24 × 10²¹ kg.

[Tsai, Constraints on the Radial Distribution of Dark Matter from Gaia DR4 Asteroid Orbits, equation (8) and Supplement S8.4](https://arxiv.org/abs/2612.31722v1)

**Reanalysis · Data replay**

The archived transit analysis checks the profile bound under five choices of model. The inferred mass limit is sensitive to calibration and is not a detection.

## Why it matters

A thin shell attracts an asteroid only on the portion of its orbit outside the shell. A test calibrated on thick layers can miss a concentrated mass near an edge.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Extends a finite-bin gravity test to arbitrarily thin shells with a measured gain on Gaia data. It gives a reusable bound, but the inferred mass limit shifts substantially with the calibration and force model.

This real-data test extends a finite-layer limit to every nonnegative radial mass distribution and measures how nuisance forces and timing errors alter it.

## Connection to the release

Orbital variations and cubic bounds turn each trial statistic into a response over all radii. Convex optimization finds a nearly optimal test and spherical probability gives an error guarantee.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

A time integral describes each shell's effect. Bounds on the signed weight of every partially crossed interval cover all shell locations. An independent probability argument allows the true profile to lie outside the fitted columns.

Reconstructs the scores in five models and checks all 6,998 intervals per model using the supplied tables. The optional full run starts from the archived transits, refits 3,437 orbits and repeats the analysis with half-size integration steps.

[Read the argument](../../studies/belt/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves finite inequalities for cubic interpolation, arbitrary partial crossings of a radial interval, the upper-limit reduction for finite mass mixtures and a ceiling on linear sensitivity.

* [Belt.lean](../../formal/Belt.lean) — `bernstein_lower`, `strip_envelope`, `coverage_reduction`, `primal_ceiling`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These conditional limits assume a spherical field, simple exterior densities, a fixed orbit approximation and a specified noise model. Unknown calibration effects can shift the answer. There is no detection or identification of dark matter.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
