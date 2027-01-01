# How much can a boundary twist move a neutral excitation?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#fluxgap) · [Full paper](../../docs/papers/fluxgap.pdf) · [Source](../../studies/fluxgap/paper.md) · [Lean](../../formal/Fluxgap.lean)

**08 · Quantum many-body physics · Significant · 16/20** · Research draft awaiting independent review

Sums of the first k levels have relative variation O(L⁻²) uniformly in k. The neutral first level is exponentially stable when it lies uniformly below the least combined cost of two opposite nonzero charges, even if other neutral levels are very close.

## What we found

In a finite-range, translation-invariant spin chain with integer charge symmetry and a unique uniformly gapped ground state on all long rings, a boundary twist can shift the first excitation in the ground state’s charge sector by order L⁻². This is the sharp general rate, even when a local probe can detect the excitation.

[Watanabe, §VI.B on insensitivity of the gap to a twisted boundary](https://arxiv.org/abs/1803.06558v3)

**Written proof · Examples only**

Finite charge sectors test the gap and local overlap. Independent calculations check the crossover for a bound particle. The general chain bounds and the charge threshold rely on written proofs.

## Why it matters

The ground state can be completely insensitive to the twist while two oppositely charged excitations move separately around the ring. A gap measurement in a fixed charge sector can then have a larger finite-size error.

**Potential impact 16/20** · Research 4/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

Identifies the sharp finite-size error for the first excitation in a conserved sector and gives conditions that restore exponential accuracy even at neutral crossings. The bounds concern one-dimensional systems with a uniform gap and unspecified constants.

The theorem replaces a reported exponential rate for a conserved-sector gap with a sharp algebraic bound and gives a finite-ring separation criterion that recovers exponential suppression.

## Connection to the release

A local change of coordinates measures the twist relative to the moving ground state. The proof uses a recent bound on the number of disturbed sites in a doubled spin chain.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

A periodic minimum of trial energies with bounded relative curvature has small slope. A separation above a low-energy group allows analytic continuation. Splitting a state across two copies limits the number of neutral levels below the opposite-charge threshold.

Complete charge blocks on three- through five-site rings check the first energies, local overlap and ordered shifts. Transfer matrices and independent seam diagonalization test the crossover for a localized particle.

[Read the argument](../../studies/fluxgap/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyFluxgap.periodicLipschitz and minimumLipschitz prove the scalar periodic slope estimate from quadratic upper supports. Further declarations check the contour ratio, linear-term bound and scalar charge cost. The operator, analytic and asymptotic claims remain written proofs.

* [Fluxgap.lean](../../formal/Fluxgap.lean) — `periodicLipschitz`, `minimumLipschitz`, `sharperLinear`, `contourRatio`, `twoCopyCost`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The example rules out the exponential rate in §VI.B of arXiv:1803.06558v3 under its same-sector and overlap conditions. It has lower charged states. The ground-state results and a positive limiting gap are compatible with this example.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
