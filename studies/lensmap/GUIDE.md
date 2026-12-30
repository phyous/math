# Can gravitational waves see every hidden lump of mass?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#lensmap) · [Full paper](../../docs/papers/lensmap.pdf) · [Source](../../studies/lensmap/paper.md) · [Lean](../../formal/Lensmap.lean)

**25 · Gravitational lensing** · Research draft awaiting independent review

Gravity bends different parts of a wave along different paths. A detector adds them up by travel time. We moved mass between eight patches of a model galaxy so that every arrival time gets exactly the same contribution from either map, along any of three parallel tracks.

## Why it matters

Waves can sense matter away from the visible images. But even a perfect wave signal can leave more than one possible map, so a different viewing direction can be more useful than a broader frequency range.

## Connection to the release

Independent of the math release. The mechanism is preservation of the area assigned to each travel time.

## Proof and calculations

A local rearrangement preserves the area of each travel-time band. In a separate construction, paired disks cancel along each prescribed track. A compact positive mass distribution realizes the required delays. An open two-dimensional set of source positions restores uniqueness under a stated calibration assumption.

Twelve travel-time histograms match exactly. Changing one sign spoils all twelve. Off the selected tracks two numerical grids give a nonzero integral of about 0.00012683.

[Read the argument](../../studies/lensmap/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the cancellation formula for any number of binary choices, the effect of a unit phase factor and numerical bounds for the physical example. The analytic lens construction is separate.

* [Lensmap.lean](../../formal/Lensmap.lean) — `switchFormula`, `vanishes`, `margins`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Exact scalar thin-lens result. The multiple-path examples are specially constructed for parallel tracks at one source distance. The result gives no estimate of their prevalence in actual galaxies.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
