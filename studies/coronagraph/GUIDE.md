# Can letting some starlight through help hide a star?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#coronagraph) · [Full paper](../../docs/papers/coronagraph.pdf) · [Source](../../studies/coronagraph/paper.md) · [Lean](../../formal/Coronagraph.lean)

**49 · Astronomical optics** · Research draft awaiting independent review

A star can have bright spots anywhere on its surface. We let small amounts of the simplest light patterns through so they can cancel more complicated ones. For a planet at a chosen distance from the star, this spreads the remaining glare over several possible spot positions and cuts the worst leak.

## What we found

An ideal planet finder that mixes light waves before blocking them could pass about 1/34 as much worst-case starlight as the best filter that fully blocks the ten simplest patterns. Both keep half the planet light in the small-star limit.

## Why it matters

The calculation gives designers a benchmark for trading planet light against glare from stars with unknown bright patches. It also shows how much an underestimated stellar radius can hurt.

## Connection to the release

Independent of the math release. We use circular pupil harmonics, orthogonal projection and minimax bounds.

## Proof and calculations

We reduce all passive optical filters to a problem about five angular patterns in the small-star limit. A lower certificate using three spot radii matches the best constructed filter to within a few parts per million.

Rational bounds put the limiting ratio between 34.26 and 34.27. In a small finite example, if the actual radius was 20% larger than assumed, the comparison filter passed 4.57 times as much light at that same outer edge.

[Read the argument](../../studies/coronagraph/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the dual square identity, the residuals for quadratic projections and the quartic expansion. The optical reduction and numerical enclosure are separate.

* [Coronagraph.lean](../../formal/Coronagraph.lean) — `support`, `projection`, `projection2`, `quartic`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A circular aperture, one wavelength, a planet two diffraction units from the star and ideal coherent mode mixing. The ratio compares limiting geometric leakage coefficients. It is not a measured gain on a telescope.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
