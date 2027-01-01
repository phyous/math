# Can one safety question cost as much as learning every count?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#starts) · [Full paper](../../docs/papers/starts.pdf) · [Source](../../studies/starts/paper.md) · [Lean](../../formal/Starts.lean)

**94 · Automata and query complexity · Significant · 13/20** · Research draft awaiting independent review

With n types and at most p starting items, set b to the ceiling of n divided by p. The threshold cost scales as n b log n divided by log(1+b). Reporting every exact count along a run has the same order through p = n. At p = n², exact reports reduce the order from n log n to n.

## What we found

Yes. In a hidden branching system, deciding whether any command sequence keeps one starting item’s descendants bounded takes as many experiments, up to constant factors, as learning every finite population count.

[Tang and Zhang, Theorem 9 and Appendices F–H (2026)](https://arxiv.org/abs/2612.48572v1)

**Written proof · Partial check**

Finite branching systems test the hidden-state constructions. The lower bound relies on the indistinguishability argument with a capped observation at a designated start.

## Why it matters

A tester can choose which types to initialize, but the number of items available per reset can limit what one experiment reveals.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

A single designated start can require as many capped experiments as full finite-count learning. This sets a testing budget for a fixed branching bound and leaves the all-start variant open.

The result settles the cost of a single bounded-run decision for every reset size and locates where exact population readings can start to save experiments.

## Connection to the release

An entropy estimate controls collisions of experiment signatures. Fourier inversion then bounds how fast the conditional count probabilities can change between consecutive integers.

## Proof and calculations

A bounded run must supply enough distinct successful tests. After too few experiments, many pairs of starting types still look identical. Even the likelihoods of two neighboring numbers of successes remain nearly indistinguishable.

Searches 73,490 reachable support configurations across 776 systems, checks 8,144 mixed traces, and enumerates adaptive transcripts from 28,561 hidden tables. Also tests recovery on two-type systems.

[Read the argument](../../studies/starts/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six proofs check uniqueness of the pooled target, the mixed trace formula and cancellation, conditional probability bounds, a characteristic-function identity and a local variation inequality.

* [Starts.lean](../../formal/Starts.lean) — `uniquePooled`, `mixedTrace`, `cancellation`, `posterior`, `characteristic`, `localVariation`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The maximum number of children is fixed and at least two. The decision concerns one specified type. The corresponding question about agreement of all schedules at every start remains open for intermediate caps.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
