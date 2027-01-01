# Does having as many jobs as machines improve a scheduling guarantee?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#square) · [Full paper](../../docs/papers/square.pdf) · [Source](../../studies/square/paper.md) · [Lean](../../formal/Square.lean)

**105 · Scheduling · Significant · 13/20** · Research draft awaiting independent review

With m machines and m jobs, a rule that never leaves both ends of an available operation idle has ratio at most 2 − 1/(m − 1/160). With unrestricted jobs the sharp ratio is 2 − 1/m.

## What we found

With as many jobs as machines, the worst completion-time ratio improves over the unrestricted guarantee by an amount proportional to the inverse square of the machine count.

[Tong, Xu and Dong · square instances](https://arxiv.org/abs/2612.32663)

**Written proof · Examples only**

Enumerated schedules test cut estimates. The written proof controls all square instances, with no claim of the best possible coefficient.

## Why it matters

The known upper bound guaranteed only an inverse-cube improvement. The new bound matches the order in the examples, even when operation lengths vary.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

For square open shops the guaranteed saving over the general bound improves from inverse cube to inverse square, matching the order of the examples. The leading constant and the best small schedules remain open.

The result closes an order-of-magnitude gap for square scheduling instances with arbitrary positive job lengths. Determining the leading constant is still open.

## Connection to the release

The proof extends the backward potential of Tong, Xu and Dong with a second moment estimate and a weighted convexity argument.

## Proof and calculations

A backward scan first limits how much work can occur early. If one group of intervals is busy on average, a weighted count forces almost all the complementary work to occur before that group fills up. The remaining capacity cannot support this pattern at the proposed ratio.

Checks 5,752 schedules and 17,250 cuts, including 900 cuts with a positive excess in the second moment estimate. All calculations use exact rational arithmetic.

[Read the argument](../../studies/square/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven algebraic lemmas check the prefix and two-strip estimates, late idleness, the common-machine count, the reciprocal-square tangent and two job balance steps.

* [Square.lean](../../formal/Square.lean) — `prefixProduct`, `twoStrips`, `lateCover`, `commonLoss`, `reciprocalTangent`, `earlyLate`, `jobBalance`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An operation must run uninterrupted, all work is available at the outset and no order is prescribed. Whether 1/160 can always be replaced by 1 remains open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
