# Can we map a star’s spots when the whole star looks like a single point of light?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#starbands) · [Full paper](../../docs/papers/starbands.pdf) · [Source](../../studies/starbands/paper.md) · [Lean](../../formal/Starbands.lean)

**102 · Stellar astronomy** · Research draft awaiting independent review

A distant star looks like a single point. A dark spot makes it dimmer as it comes into view, but several different spots can produce the same change in brightness. When the equator spins faster, each latitude leaves its own timing signal. Two colors can weight the edge of the star differently enough to separate those signals.

## What we found

A star’s equator can rotate faster than its poles. We found a spot pattern that stays hidden in one color even as the surface shifts. Two suitable filters reveal every part of the model map that varies with longitude.

[Earlier work on stellar maps](https://arxiv.org/abs/2102.00007)

## Why it matters

A small change in how brightness fades at the edge of a star can decide whether an entire pattern is visible. The result tells us when a second color adds information and when that information may be too faint to measure.

## Connection to the release

Independent of the math release. We use the latitude dependence of stellar rotation, polynomial identities and a grazing-angle expansion.

## Proof and calculations

We work from the fastest variations down. In one color, we can write down the patterns that cancel on opposite sides of the equator. A second filter breaks that cancellation. Some more detailed models of fading at the edge also break it with one filter.

We counted the missing patterns exactly for maps through degree 22. At 36 sampled latitudes, a hidden pattern gave a signal smaller than 0.000000000000003 in model units. In the second filter it reached 0.032.

[Read the argument](../../studies/starbands/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the two-filter separation, a hidden degree-six pattern, the real mode count and the inclination identity. The integral and singularity proofs are separate.

* [Starbands.lean](../../formal/Starbands.lean) — `twoFilters`, `degreeSix`, `countReal`, `recoverTilt`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A spherical star with a finite map carried by steady differential rotation. The filters must share a calibrated map. Latitude-only patterns stay constant in time. No inference about the resolution of real observations.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
