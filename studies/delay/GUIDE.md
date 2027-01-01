# Can perfect stellar spectra fix the expansion rate from a gravitational lens?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#delay) · [Full paper](../../docs/papers/delay.pdf) · [Source](../../studies/delay/paper.md) · [Lean](../../formal/Delay.lean)

**82 · Strong gravitational lensing and stellar dynamics · Significant · 13/20** · Research draft awaiting independent review

The sharp error law separates uncertainty in the stellar population, the absence of weakly bound stars and errors in the measured line profiles. For a quadratic energy law, four velocity readings at each of eight positions attain the predicted order at positive resolution.

## What we found

For a lens with five images, one unknown parameter in the distribution of stellar energies can hide a continuous range of Hubble constants. Every measured velocity profile, image map and delay on the five patches stays the same. With that distribution calibrated and stars populated to escape, ideal spectra at eight sky locations suffice.

[Does Spatially Resolved Stellar Spectroscopy Break the Mass-Sheet Degeneracy? · Cao and Xiao](https://doi.org/10.5281/zenodo.25721006)

**Written proof · Examples only**

A constructed lens illustrates the ambiguity. The stability claim uses exact image matching and specified stellar distributions. The paper gives no new observational estimate.

## Why it matters

A time delay gives a distance only after accounting for how gravity changes the travel time. The motions of stars in a foreground galaxy are used to supply that information.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

A sharp error law shows how stellar spectra at eight positions can fix the expansion rate or hide a lens ambiguity. It needs exact image correspondences, ideal spectra and a restricted tracer law for recovery.

The analysis separates what stellar spectroscopy can establish about a time-delay distance from what depends on a calibrated model of stellar energies.

## Connection to the release

Starting from the classical mass-sheet and source-position transformations, the proof separates the stellar measurements needed to fix the global scale and the constants on individual images. A change of the tracer law gives the exact ambiguity.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Use three angular combinations that remove the unwanted harmonic terms of the projected gravitational potential. An exact correction removes the leading contribution from the outer halo. In a separate construction, changing the depths of potential levels compensates for a change in the stellar energy law.

High-precision line integrals recover the Hubble ratio from a five-image model with a deliberately distorted reference. Exact rational arithmetic also checks a hidden profile exchange at 101 energies.

[Read the argument](../../studies/delay/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the image symmetry argument, arrival-time transformation, four-reading correction, luminosity cancellation and signed depth and projection identities.

* [Delay.lean](../../formal/Delay.lean) — `scalarRelabeling`, `fermatDifference`, `stencil`, `calibration`, `depthDifference`, `projectedStep`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The theorem uses an isolated thin lens, exact image correspondences, one variable knot and ideal intrinsic spectra. It imposes no equilibrium law on the remaining mass. The exact stellar ambiguity applies to the monitored apertures, and its size in real galaxies is unknown.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
