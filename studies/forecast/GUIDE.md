# How much of a shipment must you see before packing?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#forecast) · [Full paper](../../docs/papers/forecast.pdf) · [Source](../../studies/forecast/paper.md) · [Lean](../../formal/Forecast.lean)

**52 · Online algorithms and stochastic packing · Significant · 14/20** · Research draft awaiting independent review

For optimum M≥2 and sampled fraction 0<p<1, the worst expected excess with optimal decisions is of order 1+min(M,√(M(1−p)/p)). With random arrivals the upper bound is O(√M) for known length and O(√M log^(3/4)(2+M)) for unknown length.

## What we found

Pack a random fraction first, then accept the rest in any order. To make the average percentage of extra bins vanish, the sample fraction times the optimal bin count must grow without bound. This condition also suffices.

[Darmasubramanian et al., Theorem 1.3 and Appendix F (December 2026)](https://arxiv.org/abs/2612.34286v1)

**Written proof · Examples only**

Exhaustive short lists stress the packing strategy. The matching lower and upper rates use the rule that sampled items must be permanently packed first.

## Why it matters

A list can contain huge numbers of tiny items. The number of bins needed gives a different measure of how much information a preview provides.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The tight sampling threshold relates avoidable bins to optimal packing size and sample fraction. The sharp curve assumes irreversible sample-first packing. Efficient packing pays an extra logarithmic term.

The result identifies the sampling threshold for optimal online packing and quantifies the extra bins needed across sample sizes.

## Connection to the release

Sampling without replacement controls errors within each size range. Matching in a square controls errors in both time and size when the end of the stream is unknown.

## Proof and calculations

Sort the sample within size ranges and reserve slots for later items. Measure errors by total size. Two possible shipments can have identical volume and bin count but require different early decisions.

Checks 109,866 sample and arrival lists, 46,638 cases with gradually released slots, 242 exact bin fillings and eight exact sampling comparisons.

[Read the argument](../../studies/forecast/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven theorems check a bound for gradually released slots and prove which small item must share a particular bin in the near-complete-sample example.

* [Forecast.lean](../../formal/Forecast.lean) — `reach`, `rowSum`, `beforeRounding`, `roundingCost`, `releasedHall`, `noCarry`, `keyDecision`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The full curve assumes sampled items are packed first, with no later moves, and allows the list length to vary. The efficient algorithm has an additional logarithmic term. The random-order bounds may admit further improvements.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
