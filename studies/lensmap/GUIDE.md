# Can two paths of background sources reveal a whole map of hidden mass?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#lensmap) · [Full paper](../../docs/papers/lensmap.pdf) · [Source](../../studies/lensmap/paper.md) · [Lean](../../formal/Lensmap.lean)

**25 · Gravitational lensing** · Research draft awaiting independent review

Gravity makes different parts of a wave arrive at different times. Suppose we know the exact wave signal as a background source travels along two paths. We found that we can recover the mass in front of it if the graph of travel time across those paths bends like a bowl, even with a flat bottom.

## What we found

We show that two parallel paths can pin down the map if travel time curves upward across them. Allow even a tiny downward bend, and two different mass maps can give identical signals along as many straight paths as we choose.

## Why it matters

A cap on the amount of matter per square mile can still miss this ambiguity. A reconstruction also needs to account for how gravity stretches the wave in different directions.

## Connection to the release

Independent of the math release. We use travel-time distributions, exterior expansions and a refinement of an earlier switching construction.

## Proof and calculations

On each slice the observations give the widths of bands of equal or shorter travel time. Changing the mass while keeping those widths would force the same line segment to have two different slopes. We also constructed pairs of lenses with tiny downward bends where the two maps really are different.

Earlier work had already shown ambiguity along any finite list of straight paths. We checked that construction and extended it to very low surface density. We also found a false match using just seven samples, a warning that the positive result assumes continuous data.

[Read the argument](../../studies/lensmap/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the conflicting secant and exterior coefficient equations, the flat-direction matrix identity, the alternating cancellation and numerical margins. The analytic proofs are separate.

* [Lensmap.lean](../../formal/Lensmap.lean) — `switchFormula`, `vanishes`, `margins`, `commonSecant`, `exterior`, `flatDirection`, `transitionBounds`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Ideal calibrated signals at every frequency and one source distance. The ambiguous examples can require enormous lenses. We give no noise guarantee or estimate of how often the ambiguity occurs.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
