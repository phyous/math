# How much energy does it take to excite a ring of spin-one particles?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#triplets) · [Full paper](../../docs/papers/triplets.pdf) · [Source](../../studies/triplets/paper.md) · [Lean](../../formal/Triplets.lean)

**19 · Quantum magnetism · Significant · 14/20** · Research draft awaiting independent review

The total thermal weight outside the ground state limits how large the first excited weight can be. Trial states show that many other levels must receive some weight too. Counting the states made with two disturbances consumes more of this budget. We then follow that constraint as temperature falls.

## What we found

For every spin-one antiferromagnetic Heisenberg ring of at least 2,304 sites at unit coupling, the gap exceeds 0.392. The proof allows odd lengths and any rotation of the closing bond.

[Haldane gap comparison](https://bigospeedrun.com/other/haldane-gap)

**Written proof · Exact certificate**

Checks variational tables, pair minors, pressure steps and length windows with saved data. Sections 9–14 explain regeneration. The symmetry argument, upstream thermal estimates and infinite iteration require the cited proofs.

## Why it matters

The gap sets the minimum energy needed to excite the system. A larger lower bound also extends the range of energies for which a distant boundary has little influence on a local measurement.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Counting paired excitations closes about 54% of the distance from the previous 0.37 bound to the numerical estimate. The resulting energy window applies across all boundary rotations on long chains. The practical payoff is indirect.

Raises a public lower bound by 64.57% on the common domain and covers every spin rotation, using a method that exploits trial excited states. This is a quantitative improvement for one model.

## Connection to the release

This builds on OpenAI’s spin-chain proof, Lutz’s work on multiplicities and skudo492’s 0.37 certificate. We count pairs of excitations and use a trial’s energy variance to constrain two levels at once.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

A rotation argument gives the multiplicity of the first excitation on the even reference ring. We use variational bounds in disjoint spin and momentum sectors, then propagate a thermal estimate across sizes. The final step allows an arbitrary rotation of the closing bond.

Independent checks used explicit spin states, determinant expansions, 2,097,152 parameter boxes and a different contraction for 990 trial energies. The short replay uses saved contractions and earlier thermal estimates.

[Read the argument](../../studies/triplets/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyTriplets.cubeCap and dominant bound sums of cubes. StudyTriplets.convexBudget handles a convexity step under explicit hypotheses. The spectral argument and the 0.392 certificate are outside these Lean results.

* [Triplets.lean](../../formal/Triplets.lean) — `nonneg`, `singleCharge`, `tripleCharge`, `charge`, `cubeCap`, `dominant`, `weightPos`, `convexBudget`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The best numerical estimate for the infinite chain is near 0.41048. This lower bound leaves a gap to that estimate. For ordinary rings shorter than 2,304 sites we prove a weaker bound above 0.32.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
