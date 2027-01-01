# Can a radio signal miss a 766-meter shift in the sky?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#plasma) · [Full paper](../../docs/papers/plasma.pdf) · [Source](../../studies/plasma/paper.md) · [Lean](../../formal/Plasma.lean)

**168 · Ionospheric sounding · Minor · 9/20** · Research draft awaiting independent review

A radio beam passing through charged gas bends and slows. In our models, one of the heights where the beam meets a particular refractive radius moves by 766 meters. Even so, every beam through the gas agrees in direction, phase and travel time at one frequency. The first change in delay as we vary the frequency tells the models apart.

## What we found

We built two model atmospheres that give the same radio measurements at one frequency. The same optical condition occurs 766 meters higher in one of them. We proved how changes with frequency can reveal the difference.

[Gosse and Runborg · signed moments](https://arxiv.org/abs/0809.3714)

**Written proof · Examples only**

Synthetic profiles exhibit a timing ambiguity at one frequency. The extra inference uses the chosen atmospheric law and the assumed viewing geometry.

## Why it matters

A survey could measure how delay changes with frequency to distinguish layers that a more precise single-frequency timing measurement would still confuse.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

A model atmosphere can hide a 766-meter displacement even with exact timing. The remedy adapts an existing technique to frequency measurements under spherical symmetry with no magnetic field.

Gosse and Runborg give the signed-moment machinery, and EDGE-Public applies a similar threshold argument to lenses. The contribution here is the plasma measurement model and an explicit ambiguous pair.

## Connection to the release

Independent of the math release. We use geometric optics, moment inversion and rational functions.

## Proof and calculations

Successive frequency measurements in the limit give increasingly detailed weighted counts of the heights a ray crosses. We prove exactly how many derivatives determine the crossings, then construct a continuous family of alternative profiles when one derivative is missing.

The two synthetic atmospheres have identical timing at the reference frequency. For one shallow ray, a one-percent shift gives a first-order difference of about 45 trillionths of a second. We checked the reconstruction with 59 exact examples and integrated the two ray paths directly.

[Read the argument](../../studies/plasma/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the three-layer reconstruction, the sign of the separating moment through a factorization, and the three-variable Vandermonde determinant. The analytic inversion and ray integrations are separate.

* [Plasma.lean](../../formal/Plasma.lean) — `gap`, `recover`, `separate`, `moment2`, `determinant`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Synthetic model, spherical symmetry, no magnetic field and continuous angular coverage. The small signal is a first-order estimate at fixed ray parameter. Noise and real atmospheric structure may swamp it.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
