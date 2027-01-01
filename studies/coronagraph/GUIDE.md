# How much glare can an ideal planet finder block?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#coronagraph) · [Full paper](../../docs/papers/coronagraph.pdf) · [Source](../../studies/coronagraph/paper.md) · [Lean](../../formal/Coronagraph.lean)

**172 · Astronomical optics · Minor · 9/20** · Research draft awaiting independent review

The filters must keep at least half the planet light at every angle around a circle. At a stellar radius of 0.06 diffraction units, the optimized design passes about 6 parts in a quadrillion of the starlight. Exact rejection passes about 199. A planet ten billion times fainter than the star would contribute at least 50,000 parts in the same units.

## What we found

For a very small star with unknown bright patches, the new filter cuts worst-case glare by a factor of 2.23 compared with a design for a uniform star. The factor is 34.26 against a filter that blocks ten simple light patterns exactly.

[Guyon et al. · uniform star](https://arxiv.org/abs/astro-ph/0608506)

**Written proof · Partial check**

Rational bounds check an ideal stellar-disk design. The quoted reduction concerns worst-case brightness under the small-star approximation and specified optics.

## Why it matters

Both filters already leak much less starlight than the light of the example planet. The calculation gives a limit on one source of interference.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

An ideal filter cuts worst-case glare 2.23-fold compared with a design for a uniform star. Both already leak very little light in the example. The improvement concerns limiting glare, with no demonstrated gain in planet detection.

The improvement over a design for a uniform disk is about 2.23 in limiting worst-case leakage. A comparison only to exact rejection makes the gain look much larger. At the tested radii even that higher leakage is small against the stated planet example.

## Connection to the release

Independent of the math release. We use circular pupil harmonics, orthogonal projection and minimax bounds.

## Proof and calculations

We reduce all passive optical filters to a problem about five angular patterns in the small-star limit. A lower certificate using three spot radii matches the best constructed filter to within a few parts per million.

A rational calculation checks the uniform-disk design. An independent calculation encloses the optima for four nonzero stellar radii, checking every point on each disk and including bounds for omitted modes.

[Read the argument](../../studies/coronagraph/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the dual square identity, the residuals for quadratic projections and the quartic expansion. The optical reduction and numerical enclosure are separate.

* [Coronagraph.lean](../../formal/Coronagraph.lean) — `support`, `projection`, `projection2`, `quartic`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

One wavelength, a clear circular aperture, perfect alignment and ideal mixing of light. The factors compare the small-star limit. No improvement in detection rate has been established.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
