# How much energy does it take to excite a ring of spin-one particles?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#triplets) · [Full paper](../../docs/papers/triplets.pdf) · [Source](../../studies/triplets/paper.md) · [Lean](../../formal/Triplets.lean)

**11 · Quantum magnetism · Significant · 14/20** · Research draft awaiting independent review

Suppose a thermal measurement leaves a small amount of weight outside the lowest state. If one competitor could carry all that weight, the inferred gap might be small. Excitation trials in many momentum sectors force some weight to be spread across orthogonal states.

## What we found

A computer-assisted proof gives a gap above 0.266 for every periodic spin-one antiferromagnetic Heisenberg ring with at least two sites and unit coupling. At 132 sites or more the same bound allows any spin rotation on the closing bond.

[Haldane gap comparison](https://bigospeedrun.com/other/haldane-gap)

**Written proof · Exact certificate**

Checks trial bounds, dyadic windows and all 128 short rows with supplied data. Independent spin calculations test small cases. Sections 9–11 describe full regeneration. Symmetry and propagation need the proof.

## Why it matters

A gap limits low-energy excitations. The stronger bound applies even to odd rings and remains uniform as the twist changes.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Raises the claimed bound by 72.4% on the common range and closes all shorter periodic lengths. The proof also controls rotated seams, an input for studies of spin response. It concerns one model and leaves the exact gap open.

Raises a public lower bound by 64.57% on the common domain and covers every spin rotation, using a method that exploits trial excited states. This is a quantitative improvement for one model.

## Connection to the release

This study builds on OpenAI’s September 2026 spin-chain proof and later four-twist estimates. The new bound uses trial states for excitations to control the thermal weight of any single competitor.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Spin symmetry gives three equal weights for each selected sector. Reserving their minimum contributions bounds how much weight remains available to any unknown competitor. Two finite calculations then start an iteration in length and inverse temperature.

We regenerated the thermal and trial data. Independent checks covered short rings and 78 large-ring residues. The replay below verifies the supplied numbers. See §§9–11 for regeneration.

[Read the argument](../../studies/triplets/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyTriplets.cubeCap and dominant prove the cubic estimate. StudyTriplets.convexBudget extends the grouping argument given two convexity inequalities. The spectral proof, trial calculations and propagation remain separate.

* [Triplets.lean](../../formal/Triplets.lean) — `nonneg`, `singleCharge`, `tripleCharge`, `charge`, `cubeCap`, `dominant`, `weightPos`, `convexBudget`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The numerical estimate for the infinite chain is about 0.41048. We give a lower bound. Our short-ring calculation leaves twisted rings below 132 sites open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
