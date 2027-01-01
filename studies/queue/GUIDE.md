# If a switch has to be perfect whenever the forecast is right, what can a bad forecast cost?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#queue) · [Full paper](../../docs/papers/queue.pdf) · [Source](../../studies/queue/paper.md) · [Lean](../../formal/Queue.lean)

**26 · Communications · Significant · 16/20** · Research draft awaiting independent review

Imagine eight packets arriving before the switch can send one. The last is worth just a little more than the others. If a full batch of even better packets is about to arrive, sending that last one now is optimal. But reaching it means throwing away the first seven. What if the forecast is wrong? The question is the open problem in Section 5 of an April 2026 preprint by Hsieh and Liang. A later formalization by Google DeepMind reports that the four headline claims of that preprint's Section 4 fail as stated for queues with two or more places. Nothing in our proof uses them. On a long stream, where both totals grow without bound, the full queue-size factor needs packet values with no ceiling.

## What we found

We prove that with room for eight packets, any rule that is perfect whenever its forecast is right can lose nearly seven eighths of the value when it is wrong. We give such a rule that always keeps at least one eighth. The formula works for every queue size.

[Open question · Section 5](https://arxiv.org/abs/2604.26349)

## Why it matters

A designer can see the worst price of promising perfection. If packet values have a fixed ceiling, we also calculate how much extra loss must be allowed to get a stronger guarantee on long streams.

**Potential impact 16/20** · Research 3/4 · Practice 2/4 · Advance 4/4 · Reach 2/4

The proof sets an unavoidable price for acting on a perfect packet forecast and gives a rule that meets it. The largest losses need packets whose relative values have no upper limit.



## Connection to the release

Independent of the math release. We use a forecast-prefix exchange argument and count high-value transmissions.

## Proof and calculations

Two futures with identical first arrivals force the same costly decision. For the matching guarantee, the switch protects planned packets while the forecast holds. After a surprise it keeps the most valuable packets that fit and serves them in order. A packet it drops must be dropped in a slot where the queue is already full of high-value packets, and that is what pays for the loss.

We compared 1,048,576 pairs of actual and predicted streams with a separate optimizer. We included ties, surprises within a batch, two capacities and two ways of ending service.

[Read the argument](../../studies/queue/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We check the charging bounds for both endings, the tradeoff with an additive allowance and the loss forced by the first decision.

* [Queue.lean](../../formal/Queue.lean) — `prefixCount`, `component`, `clipped`, `frontier`, `forcedLoss`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The switch can discard waiting packets before service but cannot reorder them. The long-stream lower bound at the full queue-size factor requires unbounded values.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
