# Does a half twist change the odds of a path around a band?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#mobius) · [Full paper](../../docs/papers/mobius.pdf) · [Source](../../studies/mobius/paper.md) · [Lean](../../formal/Mobius.lean)

**15 · Statistical physics** · Research draft awaiting independent review

On a Möbius strip, following the edge brings you back after two trips around the band. A loop along its center can close after one. Pruessner and Moloney measured the odds by simulation in 2003 and had no formula. Our counting rule keeps track of both kinds of loop, even if several separate loops survive the random cuts. We prove it for every mesh size. The percentages for a fine mesh are not proved. They need the reflection rule.

## What we found

Join the ends of a square mesh after randomly cutting half the wires on average. If a standard but unproved rule about reflections holds, a loop gets around a half-twisted band 33.7% of the time on a fine mesh, compared with 36.4% for a plain cylinder.

## Why it matters

The calculation gives teams a way to check if their simulations handle a change of topology correctly, down to the rare cases with several separate loops.

## Connection to the release

Independent. The argument combines a planar connectivity model with a proposed reflection rule from conformal field theory.

## Proof and calculations

Cut open the strip, count planar connections, then close the ends in reverse order. This gives an exact finite formula. Predicting its limit needs a proposed sign rule for reflection, which remains open.

All 54,792 small configurations agree with direct path counts. A separate 400,000 simulations across four aspect ratios and two resolutions test the limiting predictions. On strips up to eleven rows wide, the lowest levels also carry the signs that the reflection rule predicts.

[Read the argument](../../studies/mobius/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the reflecting recurrence transform at arbitrary width. The geometry of the loops and the scaling hypothesis are outside the formal proof.

* [Mobius.lean](../../formal/Mobius.lean) — `support`, `eigen`, `symmetry`, `eigenSum`, `initial`, `transform`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The finite formula is exact for this model. The percentages are large-mesh predictions that depend on the reflection rule. Simulations and a check of the lowest levels support that rule but do not prove it.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
