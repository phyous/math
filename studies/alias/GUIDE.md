# What does it cost to spot a drift that a regular clock hides?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#alias) · [Full paper](../../docs/papers/alias.pdf) · [Source](../../studies/alias/paper.md) · [Lean](../../formal/Alias.lean)

**115 · Statistical physics · Significant · 13/20** · Research draft awaiting independent review

Watching a spinning wheel under a flashing light can make it seem still. A particle that jumps randomly around a ring can fool a sensor in much the same way. Singer and Spilerman advised in 1976 to add a reading at a time that is not a multiple of the interval. We prove how the number of readings needed to spot a strong drift grows, with one interval and with two, as more jumps happen between readings. This covers every ring where a single interval can work at all. We also work out which sets of jumps can hide a drift completely. In the eight-stop example the second interval is 5.63% longer than the first.

## What we found

Readings at a fixed interval can hide a drift around a ring. Adding a second interval is an old remedy. We find what each choice costs. On an eight-stop ring with a 3-to-1 bias, 60 trillion regular readings can’t settle it. With two intervals 360 million can.

**Written proof · Partial check**

The Poisson calculation checks a diagnostic under two time intervals. The sampling guarantees use a homogeneous ring and tight control of timing and errors.

## Why it matters

When a sensor has a minimum delay, varying the time between readings can reveal a current with far fewer readings. That advice goes back at least to 1976. The new part is a proven count of what it saves, even against schedules that adapt as they go.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

The second lag was known, but a sharp sampling analysis cuts a proven requirement above 60 trillion to a sufficient 360 million in one example. This assumes a homogeneous ring, precise timing and a rate ceiling.



## Connection to the release

Independent. We used random walks, Fourier analysis, probability bounds and classical rational approximation.

## Proof and calculations

At the first observation delay, the most visible part of the signal completes a whole cycle. A probability bound then rules out reliable detection at a specified sample size. A second, slightly longer delay keeps at least one of two observable averages away from zero.

An independent calculation combines two Poisson jump counts. It gives a probability distance of about 2.27 × 10⁻⁸ at the first interval. The second produces a measurable sine average of about 0.001418.

[Read the argument](../../studies/alias/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the two-phase identity, the last arithmetic steps of the sample bounds and the exact cycle-radius calculation. The statistical proof is separate.

* [Alias.lean](../../formal/Alias.lean) — `geometry`, `generates`, `maximal`, `sharpBound`, `shifted`, `experiment`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We proved bounds for an ideal homogeneous ring with exact timing, a known rate ceiling and error at most one in three for each hypothesis. The 60 trillion and 360 million are loose bounds for one example. The real gap is wider.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
