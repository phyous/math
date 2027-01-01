# When does a short ring reveal the exact number of excitation levels?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#isolated) · [Full paper](../../docs/papers/isolated.pdf) · [Source](../../studies/isolated/paper.md) · [Lean](../../formal/Isolated.lean)

**16 · Quantum many-body physics · Significant · 14/20** · Research draft awaiting independent review

At the same allowed momentum, the errors shrink exponentially even through a crossing. Missing a minimum between grid points can still leave an error proportional to the inverse square of the ring length.

## What we found

In a finite-range translation-invariant spin chain with a unique ground state and a uniform gap on all large rings, a cluster isolated from two-excitation sums has the same number of levels on every sufficiently large ring at nearby allowed momenta. At each such momentum its energies and combined local spectral weights converge exponentially.

[Teufel, Theorem 2.1 on open-chain levels below the bulk gap](https://arxiv.org/abs/2612.48330)

**Written proof · Partial check**

Tests cover cuts, crossing bands and exact intervals for a bound pair. They check the mechanism and error scales. The general result uses the companion theorems and a written proof.

## Why it matters

Two almost coincident energy levels in a simulation can look like one. A small error in the momentum can also conceal a splitting.

**Potential impact 14/20** · Research 3/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

A finite simulation can recover the full number of isolated levels and their combined intensity even at crossings. The proof separates spectral error from momentum sampling but gives no numerical threshold for a specific chain.



## Connection to the release

The classification of excitation spectra by momentum identifies where separated excitations cannot occur. There a ring state missed by local measurements would have to split in two, contradicting the classification.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Cut a hypothetical extra state in two, then compare matrices of local measurements through an energy filter whose width shrinks as the ring grows.

The replay checks 21,777 cut cases and 1,025 momenta in a two-band example. A separate rational calculation encloses the bound-pair energy and weight on 27 odd rings.

[Read the argument](../../studies/isolated/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyIsolated.quotient checks the Rayleigh quotient comparison. Three identities check the boundary equations and energy difference for the interacting example. The spectral and locality arguments are written proofs.

* [Isolated.lean](../../formal/Isolated.lean) — `quotient`, `leftEdge`, `rightEdge`, `firstRatio`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This applies near an isolated positive level outside the two-excitation sums. It gives no numerical starting length and no separate intensities for individual crossing branches.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
