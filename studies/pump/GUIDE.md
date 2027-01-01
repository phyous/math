# How many settings does a tiny pump need to steer flow around every loop?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pump) · [Full paper](../../docs/papers/pump.pdf) · [Source](../../studies/pump/paper.md) · [Lean](../../formal/Pump.lean)

**117 · Stochastic thermodynamics · Significant · 13/20** · Research draft awaiting independent review

Imagine a particle hopping between four places. Changing how easy each hop is can produce a steady flow around loops. If we must pick the barrier settings before we know which flow is wanted, the pattern of links determines how many settings to prepare.

## What we found

A four-state pump with every pair connected can produce all small loop currents with two preprogrammed settings. Freeze the three barriers touching one state and it needs three. We also describe which current sizes can actually be reached.

[Goel · Theorem 2.2](https://doi.org/10.5281/zenodo.25169472)

**Written proof · Partial check**

Exact ranks check small control programs. The construction for general networks concerns small loop currents under the allowed changes of transition rates.

## Why it matters

Counting the available current directions does not tell us how much can flow in one cycle. The reachable region can be bounded even when site rates have no fixed ceiling.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

With some pump controls frozen, counting all possible currents is insufficient. The new test finds how many preset controls can produce them. It guarantees only small currents unless rates can be arbitrarily high.

The controllable span and the unrestricted dimension have antecedents. The contribution here is the rank with frozen barriers at a fixed budget, attainment in one hold per setting and the exact reachable region when site rates have no upper bound.

## Connection to the release

Independent. We used detailed balance, incidence matrices and forest decompositions.

## Proof and calculations

We turn the control question into one about splitting links into groups with no loops. We prove how many independent flows are available under each budget and how to prepare backups for lost settings.

Exact ranks for 65,712 binary programs agree with the formula. Separate simulations of the changing probabilities test a triangle, a four-state pump and the effect of three locked barriers.

[Read the argument](../../studies/pump/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the three-state current identity, a full-rank four-state design and three-point recovery. The network theorem and dynamic reachability proof are separate.

* [Pump.lean](../../formal/Pump.lean) — `triangle`, `fullRank`, `recover`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model describes mean probability currents in a Markov network. The count guarantees small currents in every allowed direction. The full amplitude region assumes unrestricted rates.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
