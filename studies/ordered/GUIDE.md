# How many bit flips remove an ordered pattern?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ordered) · [Full paper](../../docs/papers/ordered.pdf) · [Source](../../studies/ordered/paper.md) · [Lean](../../formal/Ordered.lean)

**09 · Combinatorics · Significant · 16/20** · Research draft awaiting independent review

Adjacent swaps isolate violations that cannot all be removed cheaply. A row projection algorithm bounds the repair cost. A separate argument gives the sharp square-root dependence on the maximum row span of a violation.

## What we found

The proposed cubic bound for the ordered two-by-two identity fails. Its removal exponent lies between four and six. Every two-row pattern whose columns have unequal bits admits polynomial removal.

[Lupini, The cubic removal question](https://doi.org/10.5281/zenodo.23618367)

**Written proof · Partial check**

Tests exact repairs on four-by-four matrices, projections, repeated signs, markers and a weighted span inequality. General proofs are in the paper.

## Why it matters

The number of small patterns controls how often a random test can detect that a large table needs substantial editing.

**Potential impact 16/20** · Research 4/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Settles the proposed cubic estimate, narrows the identity exponent from 3–16 to 4–6, and gives a repair method for arbitrary runs of opposite columns. The practical effect is limited by large sampling powers and the exact exponent is open.

The paper answers a proposed cubic estimate negatively, sharpens its span and marker comparisons, and establishes polynomial removal for arbitrary alternations of the two opposite columns.

## Connection to the release

A violation of the identity is a reversal of which row has a one before the other. A threshold can preserve a previous order without introducing a new reversal.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

A changing order tracks when two rows disagree in alternating directions. Missing columns can be fitted without disturbing that order. Reversing a permutation one swap at a time produces the lower examples.

The replay includes exact repair distances on all 65,536 four-by-four hosts, 4,316,352 projection tests, repeated-pattern constructions, marked samples and fractional span checks.

[Read the argument](../../studies/ordered/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Lean proves the greedy alternating count and the effect of inserting a stationary comparison. It checks the repeated-run threshold but leaves the global constructions and edit bounds to the paper.

* [Ordered.lean](../../formal/Ordered.lean) — `next_need`, `opposite`, `permitted`, `one_sign`, `flip_count`, `silent_flips`, `silent_freeness`, `run_survives`, `shortest_fails`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The exact identity exponent is open. Other patterns can require a column containing two equal bits, so this does not settle the smallest non-polynomial pattern.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
