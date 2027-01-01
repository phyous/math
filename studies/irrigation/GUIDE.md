# Can the cheapest network force arbitrarily long journeys?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#irrigation) · [Full paper](../../docs/papers/irrigation.pdf) · [Source](../../studies/irrigation/paper.md) · [Lean](../../formal/Irrigation.lean)

**07 · Branched optimal transport · Significant · 14/20** · Research draft awaiting independent review

With one source in dimension d≥2, every optimal plan has a finite exponential moment of length raised to d/(d−1), with a sufficiently small coefficient. One example defeats every higher power. For mixed sources we prove a finite moment of order 1+1/α.

## What we found

Yes. We found a bounded region with one source where every cheapest plan sends some flow on arbitrarily long journeys. We also prove a sharp bound on how rare those journeys must be.

[Prouff, Section 2.1 in Teplitskaya’s MDS 2026 collection](https://arxiv.org/abs/2611.03403v1)

**Written proof · Partial check**

The replay checks finite prefixes and alternative small trees. The uniform comparison against every topology and the passage to infinitely many sinks carry the theorem.

## Why it matters

Sharing a trunk saves cost in an irrigation network. It can be cheaper to send a tiny amount of flow all the way along that trunk than to give it a short route of its own.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Even in bounded terrain, every cheapest network can require arbitrarily long trips. That settles a long-standing question. A sharp bound now tells researchers how rare the long trips must be, though the example needs infinitely many destinations.

This gives a negative answer to the uniform-length question and proves the strongest possible power in an exponential tail bound for a single source.

## Connection to the release

Concavity rewards shared routes. A scale integral controls mixed flows, and Euclidean packing gives the sharp one-source exponent.

## Proof and calculations

Every competing tree that changes the order of the branches pays more at its first wrong split than it can save on the rest. A separate packing argument limits how often a long journey can carry a large share of the flow.

Checks 2,999,771 distances and 1,568 signed shortcuts. A separate certificate rules out all 10,394 alternative seven-sink topologies, allowing any branch locations.

[Read the argument](../../studies/irrigation/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Eight theorems verify the detour, scaling and cost inequalities that rule out a wrong split for data expressed in common integer units.

* [Irrigation.lean](../../formal/Irrigation.lean) — `excessHeight`, `slack512`, `ratioStep`, `ratioMany`, `expensiveDetour`, `wrongSegment`, `displaced`, `firstWrongSplit`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The example has countably many destinations with rapidly decreasing demands. It does not impose lower density on the target. The sharp bound for multiple sources remains unknown.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
