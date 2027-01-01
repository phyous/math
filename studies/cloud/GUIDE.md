# Can a growing cloud of knotted vortices stay smooth?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#cloud) · [Full paper](../../docs/papers/cloud.pdf) · [Source](../../studies/cloud/paper.md) · [Lean](../../formal/Cloud.lean)

**74 · Random waves · Significant · 13/20** · Research draft awaiting independent review

The older sufficient test eventually fails for every fixed positive strength. Its largest passing strength shrinks like the inverse fourth root of the logarithm. The proof estimates pressure during the first decay and bounds the remaining random stress at every scale.

## What we found

With probability one, a large enough cutoff gives a smooth flow for all time even as the wave strength grows like the square root of the logarithm of its radius, with a small enough coefficient. A positive density of regions keeps its knotted flow patterns for a time growing like the logarithm of the radius.

[Enciso, Peralta-Salas and Romaniega, §§3–6 on random knotted fields](https://arxiv.org/abs/2006.15033)

**Written proof · Partial check**

Spherical moments test local statistics. The almost-sure regularity claim uses concentration over a particular random ensemble and a cutoff depending on the sample.

## Why it matters

A random field can contain arbitrarily complex knots and very large local speeds. Cutting it down to a finite region disturbs the balance that would otherwise let it decay by diffusion alone.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

Links the abundance of knotted random waves to smooth finite-energy evolution and shows how far a nonlinear test misses the regular regime. The proof gives an asymptotic guarantee for a specific ensemble.

Finite-energy random initial flows retain spatially abundant topology even at amplitudes where a known sufficient smallness test fails.

## Connection to the release

Gaussian extremes determine the size of the fastest waves. Spatial averaging, a small-data theorem for viscous flow and persistence of hyperbolic orbits then apply to the same sample.

## Proof and calculations

A local energy estimate controls the effect of the highest velocities. The mean stress cancels under pressure projection. Averaging the remaining fluctuations over nested cubes gives a small flow after the original wave decays.

Exact sphere moments check the one-point covariance. Two calculations agree on the variance at 15 radii. Another Fourier calculation tests 108 contributions to the local pressure calculation.

[Read the argument](../../studies/cloud/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven algebraic proofs check the spectral weight, spin overlap, moments, local test and polynomial bounds behind the variance estimate.

* [Cloud.lean](../../formal/Cloud.lean) — `spectralWeight`, `spinOverlap`, `sphericalMoments`, `pairAverage`, `localTest`, `windowPolynomial`, `angularBound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The cutoff shape is fixed. The radius needed varies with the random sample. The knots describe the velocity and vorticity at each instant. The theorem does not track an individual fluid particle or locate a threshold for blowup.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
