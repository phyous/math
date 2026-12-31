# How much extra energy could shrink three cosmic rulers?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#horizons) · [Full paper](../../docs/papers/horizons.pdf) · [Source](../../studies/horizons/paper.md) · [Lean](../../formal/Horizons.lean)

**41 · Cosmology** · Research draft awaiting independent review

The early universe left patterns whose sizes help us work out how fast it grew. A faster expansion can shrink these patterns. We tried to shrink three together while adding as little energy as possible when the universe became transparent.

## What we found

To shrink three early-universe lengths by 7%, a simplified calculation needs at least 22.3% of the total energy in a new component. When we let the gas react, a model with 14.35% achieved the same reductions.

## Why it matters

A common simplification can rule out expansion histories too early. We also checked what a telescope would see. This example fails the observed angular size test and leaves the Hubble tension unresolved.

## Connection to the release

Independent of the math release. We use conservation laws, integral comparison and numerical cosmology.

## Proof and calculations

When the fraction of free electrons is held fixed, any competing history below the proposed minimum can cross the reference history at most once. It cannot then match both weighted averages. We repeated the calculation with a model that lets electrons bind to atoms as expansion changes.

CAMB calculations at three table resolutions match all three target reductions to within one part in a million. In that example the predicted angle of the sound pattern is 6.95% too small compared with the reference. The example fails that extra test.

[Read the argument](../../studies/horizons/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the weighted single-crossing comparison for finite rational sums and checks the squared-length identity. The continuum proof and CAMB calculations are separate.

* [Horizons.lean](../../formal/Horizons.lean) — `wedge`, `singleCross`, `strictBound`, `target`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The sharp bound is conditional on frozen ionization and a conserved component with bounded pressure. The lower-share example uses CAMB background calculations. Neither value is a measurement or a fit to the sky.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
