# How much outside money makes a simple auction more efficient?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#subsidy) · [Full paper](../../docs/papers/subsidy.pdf) · [Source](../../studies/subsidy/paper.md) · [Lean](../../formal/Subsidy.lean)

**44 · Mechanism design · Significant · 14/20** · Research draft awaiting independent review

If the allowed expected deficit is optimal welfare times n to a fixed power α below one, the leading factor is 1−α times the self-financing loss. We also give the order for arbitrary subsidy levels.

## What we found

Even if bidders can pay one another, a self-financing rule can lose a factor of about log n divided by log log n in the worst case. We determine how this loss shrinks as outside funding grows.

[Zhang, Theorems 1 and 2 on signed payments](https://arxiv.org/abs/2612.30975v1)

**Written proof · Partial check**

Scaled calculations test the leading coefficient. Small auctions test compensation and redistribution. Uniform welfare bounds still use the proof and an earlier asymptotic result.

## Why it matters

Paying people who go without service can reveal information that rising prices alone would destroy. The source of those payments changes what this method can achieve.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

A tight subsidy curve shows that internal transfers alone still leave a logarithmic welfare loss divided by log log n. The bound uses worst-case downward-closed markets and two recent preprints.

This quantifies the outside funding needed to obtain the welfare gains associated with paying unserved bidders.

## Connection to the release

Dominant strategies tie the price of one loss to another. A random projection preserves a hard family of feasible groups while increasing the cost of learning through compensation.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

A bidder who can still lose after an offer separates potential winners may be owed a large payment even at value zero. A population with many zeros makes these promises expensive. A complementary auction reserves compensation for lower values.

Checks 75,332 threshold cases and 144 projections, and solves the three-bidder ascending auction exactly at 99 probabilities.

[Read the argument](../../studies/subsidy/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven proofs check the common winning price, a payment forced at zero, aggregation and funding bounds, and the gap in a small exact example.

* [Subsidy.lean](../../formal/Subsidy.lean) — `priceEquality`, `toZero`, `comparisonThroughThirdReport`, `dilutedCharge`, `mixtureSum`, `fundBound`, `exactGap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Bidders have one private value each and feasible groups can always drop members. The hardest distributions are constructed examples. The result uses two December preprints.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
