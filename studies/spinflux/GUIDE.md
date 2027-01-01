# How close is a finite spin ring to four equal entanglement spectra?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#spinflux) · [Full paper](../../docs/papers/spinflux.pdf) · [Source](../../studies/spinflux/paper.md) · [Lean](../../formal/Spinflux.lean)

**21 · Quantum magnetism · Significant · 14/20** · Research draft awaiting independent review

For a shorter arc of s sites, the error is at most half of exp(−0.074s), even with a rotation on the closing bond. On the ordinary ring a twist spread over 35 bonds already has strictly negative expectation.

## What we found

For a spin-one Heisenberg antiferromagnet cut into two arcs of at least 66 sites each, the entire ground-state entanglement spectrum lies within 0.003785 in total variation of a common list with four identical blocks. The bound decays exponentially with the shorter length.

[Two thermal purity certificates for the spin-one chain, §§6 and 10](https://github.com/phyous/math/blob/main/studies/triplets/paper.md)

**Written proof · Exact certificate**

The computation verifies error budgets and the local twist from two companion purity estimates. A short ring tests operator identities. Spectral and symmetry arguments require the written proof.

## Why it matters

A fourfold pattern reflects the half-integer edge degrees of freedom. A finite error lets a computation on one ring test this prediction without extrapolating from larger sizes.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Gives explicit error bounds for every entry of an entanglement spectrum together, including at a finite separation of 66 sites. Earlier results imply the qualitative pattern. The calculation is for one model with a small anisotropy range.

Known infinite-chain theorems imply the qualitative pattern. This method controls every eigenvalue together at explicit finite sizes, even with a rotation on the last bond, and gives a separate estimate for single-ion anisotropies.

## Connection to the release

The numerical application uses two thermal inputs from the companion Haldane gap calculation. A gap bound on its own would not give those inputs. The general criterion here can be applied whenever the two purity bounds and the symmetry tests hold.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

A projected moment at an odd length determines the charge at its even neighbors. A reflected copy of an entire block bounds the cost of inserting any observable there. Comparing the two complementary spectra with four different boundary rotations then forces a common list.

Exact arithmetic checks both input rows, three anisotropy ranges, the whole-spectrum error and the 35-bond estimate. A four-site model compares thermal derivatives against direct spin matrices.

[Read the argument](../../studies/spinflux/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudySpinflux.chargeMoment formalizes the scalar sign transfer and quartet proves the telescoping budget. The transfer representation, reflected integral, spectral comparison and limit are written arguments.

* [Spinflux.lean](../../formal/Spinflux.lean) — `gramPSD`, `moment`, `chargeMoment`, `quartet`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The error is absolute and concerns squared Schmidt coefficients. Relative accuracy on small entries does not follow. The independent finite criterion needs numerical inputs for the application to this Hamiltonian.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
