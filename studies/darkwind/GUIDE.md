# Could one detector weigh a dark matter particle?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#darkwind) · [Full paper](../../docs/papers/darkwind.pdf) · [Source](../../studies/darkwind/paper.md) · [Lean](../../formal/Darkwind.lean)

**63 · Dark matter detection** · Research draft awaiting independent review

A detector sees particles moving relative to it. Changing the assumed particle speeds can imitate a change in mass. The small extra motion from Earth’s spin gives us a second way to change the detector’s speed and test whether those explanations still agree.

## What we found

In an ideal experiment, different particle masses can look identical over a year of Earth’s orbit. We showed how including Earth’s daily spin can distinguish them, even if we don’t know how fast the particles are moving.

## Why it matters

The result isolates which part of the motion carries the mass information. In one simulation, changing a measured number by ten parts per million shifted the estimated mass by more than 1%.

## Connection to the release

Independent of the math release. We use recoil moments, harmonic polynomials and the maximum principle.

## Proof and calculations

Two different masses fitting the same data would put every detector velocity on a single sphere. We construct two smooth distributions that actually achieve the ambiguity on a sphere, then show why the tilted daily motion breaks it.

Nine synthetic measurements recover the mass, mean velocity and spread. A ten-part-per-million perturbation in one input moves a five-date mass estimate from 100 to 101.33 GeV. A low-energy cutoff hides a whole range of velocities.

[Read the argument](../../studies/darkwind/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the mass-sensitive combination, the ambiguity on a sphere and the algebra needed to recover the velocity spread. The geometric and analytic proofs are in the paper.

* [Darkwind.lean](../../formal/Darkwind.lean) — `sideband`, `sphericalWitness`, `tensor`, `fourth`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A hypothetical particle, a stationary velocity distribution, a single nuclear target and complete noiseless recoil spectra. A realistic low-energy cutoff can hide an entire range of velocities. No detection is claimed.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
