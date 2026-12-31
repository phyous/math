# Can two extra sensors reveal everything a cone of sensors misses?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#conecenters) · [Full paper](../../docs/papers/conecenters.pdf) · [Source](../../studies/conecenters/paper.md) · [Lean](../../formal/Conecenters.lean)

**93 · Wave imaging** · Research draft awaiting independent review

Each receiver averages a signal over expanding spheres. On this cone, two kinds of patterns can cancel out of every reading. At one added sensor the first kind becomes visible. A second sensor then detects the other kind. If the object fits in a known ball, even one carefully placed sensor at the edge can suffice.

## What we found

We found a cone of receivers with a blind spot. Adding either of two sensors still leaves something invisible. Adding both rules out every hidden object. This contradicts one direction of a published conjecture as printed.

[Conjecture 3.3 · p. 1047](https://content.ems.press/assets/public/full-texts/serials/jst/7/4/15151/online/10.4171-jst-185.pdf#page=9)

## Why it matters

The rule tells us where a new receiver supplies missing information and where extra receivers merely repeat the same measurement.

## Connection to the release

Independent of the math release. We build on Greilhuber’s 2025 theorem about harmonic functions on quadratic cones.

## Proof and calculations

Greilhuber’s theorem leaves two angular patterns. We show exactly when the readings at two new positions separate them, then build compact examples for placements that fail. With a radius limit, the frequency content of a hidden object gives extra information.

We checked polynomial ranks through degree 16 and integrated angular patterns directly. We tested successful sensor pairs, failed placements and the case where the sensor sits right on the support boundary.

[Read the argument](../../studies/conecenters/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks two-row elimination, Taylor constants, the transfer matrix determinant and norm, and the numerical bounds. The analytic proof uses Greilhuber’s theorem separately.

* [Conecenters.lean](../../formal/Conecenters.lean) — `eliminate`, `ratioDifference`, `determinant`, `squaredNorm`, `margins`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Ideal spherical averages at all radii. The cone must satisfy a precise condition on the angular patterns it misses. The estimate covers only those patterns, with frequency weighting.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
