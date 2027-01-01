# What magnetic excitation appears at the Haldane gap?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#magnon) · [Full paper](../../docs/papers/magnon.pdf) · [Source](../../studies/magnon/paper.md) · [Lean](../../formal/Magnon.lean)

**04 · Quantum many-body physics · Significant · 16/20** · Research draft awaiting independent review

The argument covers integer spins with an antiferromagnetic first neighbor and finite-range exchanges of alternating sign if all large rings have a simple ground state and a uniform gap. A cited computer-assisted result supplies that input in the spin-one nearest-neighbor case.

## What we found

In the infinite spin-one Heisenberg antiferromagnet, the lowest magnetic excitation occurs only at momentum π. It reaches the full gap as one spin-one triplet. Its energy rises quadratically nearby, and a single spin couples to it with positive weight.

[Teufel, Corollary 2.4(2) on the uniform spin-one ring gap](https://arxiv.org/abs/2612.37712)

**Written proof · Examples only**

Ten finite calculations and 13,020 exact heat coefficients check the mechanism. The magnetic minimum on the infinite chain follows from a written proof using the cited periodic gap result.

## Why it matters

A gap alone says little about what a local spin measurement will see. The proof guarantees a sharp spectral line near the minimum and shows how fast the corresponding correlation decays in imaginary time.

**Potential impact 16/20** · Research 4/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

The result links the Haldane gap to a visible spin signal and gives the curvature needed for scattering theory. It predicts different errors on even and odd rings. It leaves the size of the curvature and weight open.

This establishes the local spin signature and regular dispersion needed for the scattering theory of a strongly interacting quantum magnet.

## Connection to the release

The proof combines the recent ring-gap result with a local bound on the number of disturbances and an analytic description of momentum sectors.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Near the threshold, positive and negative parts of a real state cannot both give strong responses to nearby positive probes. Extra minima would force such responses. Positivity of the heat correlations then forces quadratic growth.

Ten small rings were diagonalized. A separate exact calculation checked 13,020 Taylor coefficients for comparisons of heat operators on short open chains.

[Read the argument](../../studies/magnon/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyMagnon.opposing proves the finite overlap obstruction. StudyMagnon.doubling and curvature verify the finite polynomial comparison and integer consequence for (19). The spectral assertions remain written proofs.

* [Magnon.lean](../../formal/Magnon.lean) — `opposing`, `doubling`, `curvature`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A spin-zero excitation could have the same minimum energy. The theorem gives no numerical curvature, residue or interval width and does not cover arbitrary interactions.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
