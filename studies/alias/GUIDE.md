# Can a clock make a strongly driven particle look like it is in equilibrium?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#alias) · [Full paper](../../docs/papers/alias.pdf) · [Source](../../studies/alias/paper.md) · [Lean](../../formal/Alias.lean)

**38 · Statistical physics** · Research draft awaiting independent review

Watching a spinning wheel under a flashing light can make it seem still. A particle that jumps randomly around a ring can fool a sensor in much the same way. Changing the interval between pictures brings out a signal that is almost invisible at the original interval.

## What we found

On an eight-stop ring, a 3-to-1 bias can hide from 60 trillion readings at a fixed interval. In our example, taking half the readings 5.63% farther apart makes 360 million enough to spot the drift.

## Why it matters

When a sensor has a minimum delay, varying the time between readings can reveal a current far sooner than repeating the same measurement.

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

We proved bounds for an ideal homogeneous ring with exact timing, a known rate ceiling and error at most one in three for each hypothesis. The numbers are bounds for one specified example.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
