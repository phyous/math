# How much does it cost to take measurements in parallel?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#antipodes) · [Full paper](../../docs/papers/antipodes.pdf) · [Source](../../studies/antipodes/paper.md) · [Lean](../../formal/Antipodes.lean)

**66 · Information theory · Significant · 14/20** · Research draft awaiting independent review

Each batch adds one to its own size as a factor. Multiply those factors and subtract one to get the largest dimension. With bounded sensitivity, the amount of noise the fewest yes-or-no answers can tolerate jumps as the dimension passes a power of two minus one.

## What we found

Ten measurements can improve on guessing zero for a ball of 1,023 dimensions if each responds to earlier answers. Two batches of five reach only 35 dimensions. Taking all ten at once reaches ten.

[Ullrich · sign measurements](https://arxiv.org/abs/2610.33781)

**Written proof · Partial check**

Finite sign histories test the batch construction. The proof concerns a strict gain over guessing the center, however small that gain may be.

## Why it matters

The formula gives the exact penalty for grouping measurements, even if the grouped instruments report real numbers and the sequential ones return only yes or no.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

The exact batch boundary and sharp noise scale go beyond earlier scalar counts. The guaranteed improvement over guessing zero may be arbitrarily small.

The exact batch penalty applies even to unrestricted continuous real readings. A separate estimate quantifies how much noise binary measurements can withstand.

## Connection to the release

The proof extends Ullrich’s antipodal argument to batches and applies recent sphere covering bounds by Schejter and Liu to noisy recovery.

## Proof and calculations

An antipodal coincidence theorem limits how much any simultaneous batch can resolve. Selecting successively smaller lists of directions gives a matching strategy. Comparing the energy in two groups of positive projections limits the accumulation of noise.

Tests 4,574 pairs of opposite inputs and 40,393 sign histories for 3,276 further inputs, including tied scores, zero and deliberately unbalanced projections. A reverse calculation checks how little noise would let the adversary reach each of 1,097,331 unhelpful outputs.

[Read the argument](../../studies/antipodes/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the recursion for each batch, selection and noise inequalities, and the arithmetic of the geometric obstruction. The covering and topological theorems are used on paper.

* [Antipodes.lean](../../formal/Antipodes.lean) — `batchBudget`, `selectChild`, `tournament`, `outerBall`, `obstruction`, `facet`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The goal is any strict improvement on the worst error of guessing zero. It can be very small. The noise bounds assume one sign per reading and a limit on how fast its value can change.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
