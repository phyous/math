# How much can a quantum walker’s clock slip?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#clockwalk) · [Full paper](../../docs/papers/clockwalk.pdf) · [Source](../../studies/clockwalk/paper.md) · [Lean](../../formal/Clockwalk.lean)

**78 · Quantum transport** · Research draft awaiting independent review

Imagine a particle hopping along a line. You can choose a random time to look, hoping that every position is equally likely wherever it started. But the clock adds its own random error. We calculated how much of that error even a carefully chosen schedule can tolerate as the line gets longer.

## What we found

On a long chain, choosing when to look can give each site equal odds. We found a clock-error limit near 0.485 in the model’s time units. Above it even the best choice of observation times fails.

## Why it matters

It separates a problem you can fix by changing the observation schedule from one that requires a better clock. We also prove when random schedules can approach the limit.

## Connection to the release

Independent of gln. We use the spectrum of a chain, correlations of random signs and elementary facts about roots of unity.

## Proof and calculations

Timing errors wash out the interference between wave patterns. For the desired probabilities to survive, the clock would have to generate specific correlations between those patterns. Above the limit those correlations contradict an elementary property of squared lengths. Below it, we construct the needed correlations using groups of random signs and turn them into observation schedules for a growing class of chains.

Two exact polynomial tests put the limiting standard deviation between 0.484846237 and 0.484846238. At 322 sites we separately verified a conservative finite guarantee using 1,008 choices of modes. A shortcut left 16 zero or repeated columns in a test that requires every remaining column to be distinct and nonzero.

[Read the argument](../../studies/clockwalk/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks both sides of the nine-decimal bracket using integer polynomials, the phase identity, the rounding correction and two finite coverage counts. The limiting theorem is a written proof.

* [Clockwalk.lean](../../formal/Clockwalk.lean) — `lowerEndpoint`, `upperEndpoint`, `phase`, `rounding`, `coverage`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Independent Gaussian timing errors in an ideal chain. The upper bound holds for every sufficiently long chain. We prove attainability below it for many growing families, including chains with one fewer site than a prime or a power of two.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
