# Can two radio echoes arrive at exactly the same time?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#radiopair) · [Full paper](../../docs/papers/radiopair.pdf) · [Source](../../studies/radiopair/paper.md) · [Lean](../../formal/Radiopair.lean)

**30 · Radio astronomy** · Research draft awaiting independent review

A radio wave can take two paths through a cloud of charged gas. One path takes longer through space but less time through the gas. We found a profile where the delays cancel exactly, even as the source moves through a range of positions.

## What we found

We found a model cloud of charged gas that splits one radio wave into two bright paths with exactly equal arrival times at one frequency. The paths still interfere, leaving a curved pattern across nearby frequencies.

## Why it matters

A search that looks only for a delayed copy of a pulse could miss this pair. The calculation predicts a different signature to look for in finely spaced radio channels.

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
