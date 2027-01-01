# Can a dim crescent reveal finer surface patterns than a half-lit planet?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#crescent) · [Full paper](../../docs/papers/crescent.pdf) · [Source](../../studies/crescent/paper.md) · [Lean](../../formal/Crescent.lean)

**139 · Astronomical imaging · Minor · 9/20** · Research draft awaiting independent review

Say all your telescope can measure is the total light from a planet. Seeing a big bright disk sounds ideal. But a bright patch and a dark patch can cancel out in the total. A thin crescent samples a narrower strip. We calculated when that extra detail is worth giving up most of the light. Cowan and colleagues noted in 2009 that crescents should show the finest detail, but that weak signal and glare from the star spoil this in practice. We put numbers on that tradeoff.

## What we found

In theory a thin crescent shows the finest detail, as Cowan and colleagues noted in 2009. We find its best width when only photon noise matters. At degree 32 it gives about 26 times the information of a half-lit view. A 1% background cuts that to about 6.

**Written proof · Numerical test**

Numerical integration checks the phase choice under specified photon and background noise. It assumes known viewing geometry and a static diffuse map.

## Why it matters

The formula gives an exposure benchmark for mapping a distant surface from its total brightness. We also show when background light erases the advantage in scaling.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

A phase prescription gives 26 times the ideal degree-32 information of a half-lit view and about 5.8 times after tuning for 1% background. It assumes freely chosen views of a static diffuse sphere.



## Connection to the release

Independent of gln. We use spherical harmonics, rotations and photon counting.

## Proof and calculations

First average over rotations so that no surface pattern gets an unfair advantage. We can then compare strips of different widths. Extremely narrow strips return too few photons. Wide ones blend too many markings together. The best width shrinks in proportion to the size of the markings.

We checked the optimum with rational arithmetic, then integrated finite examples another way. For patterns of degree 32, with features roughly six degrees across, and no background light, a crescent about 9.5 degrees wide gave 25.7 times the information of the half-lit view. With background at 1% of the half-lit signal it gave 3.4 times. A wider crescent of about 23 degrees gave 5.8.

[Read the argument](../../studies/crescent/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the peak bracket’s two truncated series signs, a series coefficient identity, the alternating tail ratio and the far-tail algebra.

* [Crescent.lean](../../formal/Crescent.lean) — `cauchyGap`, `besselFactor`, `alternatingRatio`, `farTail`, `bracket`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A static diffusely reflecting sphere, a point source, known geometry and freely chosen orientations. The sharp law assumes no background light and is asymptotic. Any fixed background removes the gain in scaling. A real orbit may miss the best views.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
