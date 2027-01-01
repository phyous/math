# Could two planets cast the same spectral shadow?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shadow) · [Full paper](../../docs/papers/shadow.pdf) · [Source](../../studies/shadow/paper.md) · [Lean](../../formal/Shadow.lean)

**179 · Exoplanets · Minor · 9/20** · Research draft awaiting independent review

A rotating star gives light from different strips of its surface slightly different colors. As a planet passes, the missing light can tell us what blocked each strip. In our model seven perfect measurements can distinguish three opaque bands from any translucent alternative. We built a pair that shows just how perfect the measurements might have to be.

## What we found

In our model, seven perfect spectra can distinguish three opaque bands from any translucent alternative. Yet two masks that differ by nearly half the opacity on average change the signal by less than one part in ten billion over the tested patch.

[De Mooij et al. · Doppler measurements](https://arxiv.org/abs/1709.00680)

**Written proof · Examples only**

A pair of synthetic masks tests instability at high precision. Uniqueness is an exact-data statement with a prescribed stellar brightness profile.

## Why it matters

For any number of opaque bands, one extra perfect profile distinguishes them from all partially transparent alternatives. Small measurement errors can still hide large changes in the shape.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The profile count now covers any number of opaque bands, using known moment methods. Tiny measurement errors can still hide large differences in opacity, and the model requires a known brightness law and full visibility.

The count uses the classical theory of Chebyshev systems and bounded-density moments. The restriction to three intervals was unnecessary. The revised proof gives all finite counts and sharp error exponents for resolved profiles.

## Connection to the release

Independent of the math release. The proof uses sign changes, a determinant calculation and polynomial bounds.

## Proof and calculations

The brightness functions form a classical Chebyshev system at every order. A determinant with a controlled sign distinguishes masks and also bounds how much opacity difference can escape detection.

Across a patch of the star the masks differ in opacity by 48% of the full scale on average. Their missing light differs by less than 54 parts per trillion of the first mask’s signal. Exact bounds cover the whole interval. We checked 2,417 positions by a second integration method.

[Read the argument](../../studies/shadow/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks identities and coefficient margins in the original calculation through order seven. The unlimited count and error exponents are proved in the manuscript.

* [Shadow.lean](../../formal/Shadow.lean) — `wronskianFactor`, `margins`, `rescale`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Assumes rigid rotation, a known brightness law and fully visible masks on one side of the star. The near-match is a constructed example over a range of positions. No ring detection is claimed.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
