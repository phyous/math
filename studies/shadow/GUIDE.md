# Could two planets cast the same spectral shadow?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shadow) · [Full paper](../../docs/papers/shadow.pdf) · [Source](../../studies/shadow/paper.md) · [Lean](../../formal/Shadow.lean)

**21 · Exoplanets** · Research draft awaiting independent review

A rotating star gives light from different strips of its surface slightly different colors. As a planet passes, the missing light can tell us what blocked each strip. In our model seven perfect measurements can distinguish three opaque bands from any translucent alternative. We built a pair that shows just how perfect the measurements might have to be.

## What we found

In our model, seven perfect spectra can distinguish three opaque bands from any translucent alternative. Yet two masks that differ by nearly half the opacity on average change the signal by less than one part in ten billion over the tested patch.

## Why it matters

A rotating star can reveal what blocks different strips of its surface. The calculation shows why even a mathematically unique ring pattern may be impossible to distinguish in a noisy spectrum.

## Connection to the release

Independent of the math release. The proof uses sign changes, a determinant calculation and polynomial bounds.

## Proof and calculations

The proof bounds how many times combinations of the star’s brightness profiles can change sign. We then construct two different shadows whose effects nearly cancel.

Across a patch of the star the masks differ in opacity by 48% of the full scale on average. Their missing light differs by less than 54 parts per trillion of the first mask’s signal. Exact bounds cover the whole interval. We checked 2,417 positions by a second integration method.

[Read the argument](../../studies/shadow/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the crucial polynomial factorization, brightness coefficient margins through order seven and an algebraic rescaling. The analytic uniqueness argument and error bound are separate.

* [Shadow.lean](../../formal/Shadow.lean) — `wronskianFactor`, `margins`, `rescale`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Assumes rigid rotation, a known brightness law and fully visible masks on one side of the star. The near-match is a constructed example over a range of positions. No ring detection is claimed.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
