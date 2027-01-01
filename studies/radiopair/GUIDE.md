# Can two radio echoes arrive at exactly the same time?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#radiopair) · [Full paper](../../docs/papers/radiopair.pdf) · [Source](../../studies/radiopair/paper.md) · [Lean](../../formal/Radiopair.lean)

**186 · Radio astronomy · Minor · 9/20** · Research draft awaiting independent review

A radio wave can take two paths through a cloud of charged gas. One path takes longer through space but less time through the gas. We found a profile where the delays cancel exactly, even as the source moves through a range of positions.

## What we found

A specially shaped plasma lens can keep two merging radio images exactly tied in arrival time at one frequency across a whole interval of source positions. The rays still travel in different directions.

[Guo · chromatic delays](https://arxiv.org/abs/2611.38098)

**Written proof · Numerical test**

A model plasma lens gives a timing degeneracy at one frequency. Its behavior over a finite observing band is a separate prediction.

## Why it matters

Two paths can tie at an isolated position in ordinary lenses. A persistent tie has a different signature. In this example, shifting the frequency in either direction changes the relative phase the same way.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

A criterion and smooth example show two refracted rays can share delays across a whole source interval. The effect needs a special one-dimensional screen at one frequency.

The example keeps the two arrival times equal at a fixed frequency across a whole interval of source positions. Ordinary lenses can produce equality at an isolated position.

## Connection to the release

Independent of the math release. We use stationary phase, calculus and an explicit screen profile.

## Proof and calculations

Differentiate the phase difference along the source path and integrate back to the point where two images meet. The resulting condition fixes their midpoint. A smooth local electron profile realizes this condition for a whole interval.

At a central frequency of 1 GHz the predicted changes for one full cycle are 2.235 MHz down and 2.247 MHz up. Direct wave integration and the two-ray approximation agree to within 0.000019 in normalized field.

[Read the argument](../../studies/radiopair/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the exact equal-delay and unequal-phase identities, the frequency-offset split and the change under a shape perturbation. The limiting argument and numerical wave propagation are separate.

* [Radiopair.lean](../../formal/Radiopair.lean) — `cancellation`, `split`, `perturb`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A specially shaped cold plasma screen in one dimension. The timing equality is for the ray model at one channel. The direct wave check isolates one pair, and no astronomical detection is claimed.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
