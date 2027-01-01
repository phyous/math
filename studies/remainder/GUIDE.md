# Can a pattern of alternating signs hold for dozens of steps and then fail?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#remainder) · [Full paper](../../docs/papers/remainder.pdf) · [Source](../../studies/remainder/paper.md) · [Lean](../../formal/Remainder.lean)

**126 · Special functions · Minor · 11/20** · Research draft awaiting independent review

The approximation is a weighted average of simpler terms. Each term passes the test on its own. The mixture fails for every fixed number of correction terms once the underlying derivative order is large enough.

## What we found

A conjecture predicts alternating signs for derivatives of a function that measures an approximation error. At argument 100, for the order-100 polygamma function, the signs hold through derivative 32 and wrong at derivatives 33 and 34.

[Conjecture 12.1 · Qi](https://arxiv.org/abs/2612.47060v1)

**Written proof · Exact certificate**

A rational sign enclosure supplies a counterexample. Extending failure to large derivative orders for every fixed truncation takes a separate analytic argument.

## Why it matters

If the signs held at every order, this error measure could be written as a positive mixture of simple exponential decays. No such representation exists in these examples.

**Potential impact 11/20** · Research 2/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

A certified wrong derivative sign disproves the proposed extension, with failure at every fixed truncation for high enough order. Established low-order inequalities are unaffected.

Disproves a December conjecture at explicit finite indices and shows the failure persists at every fixed truncation for sufficiently high polygamma orders.

## Connection to the release

The transition from a question about infinitely many derivatives to four frequencies uses the Laplace transform of a positive measure.

## Proof and calculations

A positive mixture would give a nonnegative score at any four test frequencies. A choice of equally spaced frequencies forces that score below zero.

Integer bounds at two precisions enclose the derivatives. A separate rational certificate proves failure for all polygamma orders of at least 32 when no Bernoulli terms are kept.

[Read the argument](../../studies/remainder/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the four-frequency polynomial on each atom and on finite sums, the contradictory moment bounds, and a scalar error estimate. Analytic continuation and coefficient enclosures are separate arguments.

* [Remainder.lean](../../formal/Remainder.lean) — `fourFrequencies`, `positiveMomentSum`, `ruledOut`, `poleBudget`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The original paper’s proved inequalities for the low derivatives still hold. The new result refutes a proposed extension. The smallest failing order is unknown.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
