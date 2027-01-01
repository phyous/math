# How few wires can a two-layer Walsh transform use?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#tilts) · [Full paper](../../docs/papers/tilts.pdf) · [Source](../../studies/tilts/paper.md) · [Lean](../../formal/Tilts.lean)

**30 · Circuit complexity · Significant · 14/20** · Research draft awaiting independent review

With one schedule the best exponent certified by the formula is about 1.377310. A second schedule improves it to about 1.377017. For both formulas the analysis leaves less than a trillionth of uncertainty.

## What we found

An integer circuit computes the Walsh–Hadamard transform on N inputs with at most a constant times N to the power 1.377017273549 wires. Letting two groups of coordinates move at different speeds beats a limit of the previous method.

[Lixi Ye, Depth–Size Tradeoffs for the Walsh–Hadamard Transform, §18](https://arxiv.org/abs/2612.27217v2)

**Written proof · Exact certificate**

Independent arithmetic bounds the proposed schedules. Two interval calculations check the limits of the cost formulas. The circuit proof and analytic reductions use the manuscript.

## Why it matters

The transform combines inputs with plus and minus signs. How much wiring can be saved when the hardware has just two layers? The answer depends on which intermediate sums can be shared.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

The gain in the wire exponent is small. The proof also locates the limit of two cost formulas and shows how a second schedule beats the first limit. A further substantial gain would require changing the estimate or construction.

The gain in the wire exponent is small. The proof also locates the limit of two cost formulas and shows how a second schedule beats the first limit. A further substantial gain would require changing the estimate or construction.

## Connection to the release

Ye proposed using several schedules and had developed a way to route partial matches. We transfer that idea to the transform and use a bound on each schedule to tell when further tuning has stopped helping.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Choose an integer circuit for each range of relative input and output costs. Extract a common target size, then rebalance the circuits as the transform grows. A separate optimization locates the limits of both estimates.

Two calculations bound the construction costs independently. Interval arithmetic checks all rectangles in two proofs of the limits. The routing, extraction and passage to arbitrary sizes need the paper.

[Read the argument](../../studies/tilts/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Lean checks twelve steps, including the split into two speeds, the error bound on each rectangle and an inequality used in rebalancing. The full circuit and interval proofs remain separate.

* [Tilts.lean](../../formal/Tilts.lean) — `step`, `pointwiseSquare`, `pointwise`, `cone`, `segment`, `productChord`, `chordError`, `lowerChord`, `box`, `twoSpeed`, `childPotential`, `exitTotal`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The result concerns the number of connections for powers of two with no restriction on the width of the middle layer. The two limits apply to the estimates in the paper. The best possible circuit is still unknown.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
