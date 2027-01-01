# If a switch has to be perfect whenever the forecast is right, what can a bad forecast cost?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#queue) · [Full paper](../../docs/papers/queue.pdf) · [Source](../../studies/queue/paper.md) · [Lean](../../formal/Queue.lean)

**94 · Communications · Significant · 13/20** · Research draft awaiting independent review

Imagine eight packets arriving before the switch can send one. The last is worth just a little more than the others. If a full batch of even better packets is about to arrive, sending that last one now is optimal. But reaching it means throwing away the first seven. What if the forecast is wrong? The question is the open problem in Section 5 of an April 2026 preprint by Hsieh and Liang. A later formalization by Google DeepMind reports that the four headline claims of that preprint's Section 4 fail as stated for queues with two or more places. Nothing in our proof uses them. For a queue that can clear, a fixed ceiling on packet values reduces the worst loss as both totals grow.

## What we found

An eight-place switch that must be perfect on a correct forecast can lose nearly seven eighths of the value when the forecast fails. Even a tiny relative error can cost nearly seven fifteenths if packets can move to different slots. Our policy meets both limits when the queue can clear.

[Hsieh and Liang, §5](https://arxiv.org/abs/2604.26349v1)

**Written proof · Examples only**

An exhaustive optimizer checks short streams. Separate searches test whether any future can rescue a forecast and force a loss by moving a batch. The policy guarantee for all streams needs the proof.

## Why it matters

A designer can see the worst price of promising perfection. With a fixed ceiling on packet values we also calculate exactly how much extra loss to allow for stronger long-stream guarantees.

**Potential impact 13/20** · Research 3/4 · Practice 2/4 · Advance 3/4 · Reach 1/4

The switch can test when to stop trusting a forecast. We give matching loss bounds even as relative error falls to zero. The sharp limit assumes movable arrival times and a final clearing period. The fallback uses a known guarantee.



## Connection to the release

Independent of the December math release. A computation on marginal values identifies the point when no continuation can justify the predicted packet set.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Two futures with identical first arrivals force the same costly decision. The matching policy tests whether any future could still make the predicted set optimal. It keeps valuable alternatives available until the test succeeds. After the first failure it permanently keeps the most valuable packets that fit and serves them in order. The ordinary guarantee for that last step with a final drain is due to Kesselman and coauthors. Our lower bound with a small error moves an entire group of packets earlier, when the switch still has cheap packets at the front.

An independent optimizer checked 1,048,576 predicted and actual pairs. Separate searches tested 22,540 decisions about possible future arrivals, 2,500 pairs with movable packet identities and two probes that force a loss even at vanishing relative prediction error.

[Read the argument](../../studies/queue/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Twelve lemmas check capacity counts, the comparison of marginal values, the additive allowance, a randomized transfer and the losses from a shifted batch and two fixed-position probes. The online strategy and construction of a witnessing future are written proofs.

* [Queue.lean](../../formal/Queue.lean) — `component`, `clipped`, `frontier`, `forcedLoss`, `carryCuts`, `oneThreshold`, `backlog`, `probes`, `normalizedLoss`, `mixture`, `missed`, `jump`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The switch may discard packets before service and must keep the others in order. The sharp relative-error result lets packets change arrival times. We have a separate lower bound when times must match.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
