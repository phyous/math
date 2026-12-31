# Can a dim crescent reveal finer surface patterns than a half-lit planet?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#crescent) · [Full paper](../../docs/papers/crescent.pdf) · [Source](../../studies/crescent/paper.md) · [Lean](../../formal/Crescent.lean)

**80 · Astronomical imaging** · Research draft awaiting independent review

Say all your telescope can measure is the total light from a planet. Seeing a big bright disk sounds ideal. But a bright patch and a dark patch can cancel out in the total. A thin crescent samples a narrower strip. We calculated when that extra detail is worth giving up most of the light.

## What we found

In an ideal experiment we find exactly how fast the best crescent should narrow as the target detail gets finer. For degree 32, it gives about 26 times as much information per exposure as a half-lit view.

## Why it matters

The formula gives an exposure benchmark for mapping a distant surface from its total brightness. We also show when background light erases the advantage in scaling.

## Connection to the release

Independent of gln. We use spherical harmonics, rotations and photon counting.

## Proof and calculations

First average over rotations so that no surface pattern gets an unfair advantage. We can then compare strips of different widths. Extremely narrow strips return too few photons. Wide ones blend too many markings together. The best width shrinks in proportion to the size of the markings.

We checked the optimum with rational arithmetic, then integrated finite examples another way. For patterns of degree 32, a crescent about 9.5 degrees wide gave 25.7 times the information of the half-lit view in the model.

[Read the argument](../../studies/crescent/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the peak bracket’s two truncated series signs, a series coefficient identity, the alternating tail ratio and the far-tail algebra.

* [Crescent.lean](../../formal/Crescent.lean) — `cauchyGap`, `besselFactor`, `alternatingRatio`, `farTail`, `bracket`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A static diffusely reflecting sphere, a point source, known geometry and freely chosen orientations. The sharp law is asymptotic. A real orbit may miss the best views.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
