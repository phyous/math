# Can one neutrino flavor map a layered planet?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#chords) · [Full paper](../../docs/papers/chords.pdf) · [Source](../../studies/chords/paper.md) · [Lean](../../formal/Chords.lean)

**69 · Neutrino tomography · Significant · 13/20** · Research draft awaiting independent review

The optimal exponent for radial profiles of bounded variation is 2/9. The result also covers three-dimensional fields with all boundary chords, using a band of energies for square-integrable fields and finitely many channels for a smooth class. The surface loss is explicit.

## What we found

In an ideal coherent model, electron-neutrino survival alone determines any bounded radial matter profile from one surface detector, all arrival angles and enough separate energy bands. Jumps are allowed. For profiles of bounded variation, the worst possible density error falls only as the two-ninths power of the probability error in solid angle.

[Ilmavirta, Coherent Quantum Tomography, Problem 2.1 and §3.1](https://arxiv.org/abs/1507.00558)

**Written proof · Examples only**

Exact evolution through synthetic layers tests the exponents. The proof requires a coherent radial model, known mixing and access to all incidence angles.

## Why it matters

A detector sees probabilities and loses quantum phases. It was unclear when one flavor would suffice without assuming a known outer layer or fitting a few preset shells.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

A one-flavor result answers a restricted form of an inverse problem for radial potentials. It does not handle general matter distributions. The severe conditioning and ideal data assumptions leave experimental use open.

This resolves a flavor-only case of coherent quantum tomography and quantifies the worst possible loss of spatial resolution at an unknown surface.

## Connection to the release

Fourier slices remove phase wrapping. Abel inversion handles radial jumps. A weighted line estimate and compact analytic families extend finite-channel recovery to smooth three-dimensional fields.

## Proof and calculations

An extreme oscillation isolates an ordinary line integral modulo a phase. Across lines that ambiguity disappears. Two channel averages separate the leading grazing response from the unknown matter term, allowing inversion at the surface even with radial jumps.

Exact layer propagation in floating point gives powers of 0.5000 for the field distance and 2.2499 for the solid-angle signal. A separate three-state computation checks 96 phase insertions on nonsymmetric paths.

[Read the argument](../../studies/chords/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Eight lemmas check frequency separation and coefficient algebra, the integer gap, two-state skewness, the endpoint factor, two-channel cancellation and localization.

* [Chords.lean](../../formal/Chords.lean) — `projectionGap`, `extremeCoefficient`, `twoStateSkew`, `endpointFactor`, `cancelMatter`, `localKernel`, `extremeAssignment`, `orderedChannels`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a deterministic information bound under known mixing, asymmetric extreme electron fractions and, for finite channels, nonzero third central moment. It requires coherent pure-flavor preparation, ideal angular coverage and no angular blur. The number of channels and error constants may be impractical.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
