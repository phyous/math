# How many settings does a tiny pump need to steer flow around every loop?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pump) · [Full paper](../../docs/papers/pump.pdf) · [Source](../../studies/pump/paper.md) · [Lean](../../formal/Pump.lean)

**65 · Stochastic thermodynamics** · Research draft awaiting independent review

Imagine a particle hopping between four places. Changing how easy each hop is can produce a steady flow around loops. If we must pick the barrier settings before we know which flow is wanted, the pattern of links determines how many settings to prepare.

## What we found

We found an exact count from the wiring diagram. A pump with four states all connected to one another needs two preprogrammed barrier settings. Lock the three links to one hub and it needs three. The rule works for networks of any size.

## Why it matters

A designer can tell which barriers need separate controls before building the pump, then adjust site energies to choose the flow. We also give a way to keep that flexibility if some settings become unavailable.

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
