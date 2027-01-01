# How much can a quantum walker’s clock slip?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#clockwalk) · [Full paper](../../docs/papers/clockwalk.pdf) · [Source](../../studies/clockwalk/paper.md) · [Lean](../../formal/Clockwalk.lean)

**106 · Quantum transport · Significant · 13/20** · Research draft awaiting independent review

Imagine a particle hopping along a line. You can choose a random time to look, hoping that every position is equally likely wherever it started. But the clock adds its own random error. An earlier manuscript by Quantum4242 (27 November 2026) shows how to cancel errors that shrink as the line grows. We find how much error a carefully chosen schedule can cancel exactly on a very long line. Past that limit the odds need not look uneven. On a line of n sites, a long enough spread of times misplaces less than one part in n of the probability.

## What we found

On many long chains, choosing when to look can give a quantum particle exactly equal odds at every site. We found a clock-error limit near 0.485 in the model’s time units. Above it no choice of times gives exactly equal odds. The odds can still be nearly equal.

**Written proof · Exact certificate**

Rational polynomial tests enclose the limiting noise threshold. The construction of attainable times still needs the spectral argument on the specified family of paths.

## Why it matters

It separates an error you can cancel exactly by changing the observation schedule from one that no schedule can cancel. An earlier guarantee covered only errors that shrink as the chain grows. This limit does not shrink.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

A constant jitter tolerance near 0.485 replaces a vanishing guarantee for exact uniformity. Attainability covers selected long paths, and near-uniformity can survive above the threshold.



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

Independent Gaussian timing errors of known size in an ideal chain. The limit concerns exactly equal odds, and a coarse measurement would see no change there. The upper bound holds for every sufficiently long chain. We prove attainability below it for many growing families, including chains with one fewer site than a prime or a power of two.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
