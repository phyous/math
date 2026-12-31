# How bouncy can four balls be and still collide infinitely often in finite time?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#collapse) · [Full paper](../../docs/papers/collapse.pdf) · [Source](../../studies/collapse/paper.md) · [Lean](../../formal/Collapse.lean)

**58 · Granular mechanics** · Research draft awaiting independent review

Call the three neighboring pairs A, B and C. Alternate A and B a set number of times, then C and B just as many times. As we make these blocks longer, the allowed interval of rebound speeds shrinks. Doubling the block length eventually makes the interval about eight times narrower.

## What we found

Earlier simulations followed a family of four-ball collisions up to n = 125. We derived the exact range of bounciness that keeps each pattern going after small nudges, however long the pattern.

## Why it matters

An idealized granular simulator can get stuck processing endlessly faster impacts. These formulas give exact test cases for telling a real feature of the model from a numerical glitch.

## Connection to the release

Independent. We used impact mechanics, trigonometric recurrences and the evolution of areas under a linear map.

## Proof and calculations

We track the approach speeds and the gaps separately, then check that the third pair cannot jump the queue. This resolves the proposed upper edge for this family in equation 4.6 of Castorrini and Dolmaire, including both boundary cases.

Integer powers bracket both edges for block lengths 2 through 125. A separate simulation recovers 1,280 successive collisions for length 20 by always selecting the first pair to meet.

[Read the argument](../../studies/collapse/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the repeated collision matrix for every block length and the algebra behind the root and derivative tests. The stability and limiting arguments are written proofs.

* [Collapse.lean](../../formal/Collapse.lean) — `sweepFormula`, `blockDet`, `minors`, `rootSplit`, `sumPairs`, `derivative`, `traceTest`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Four equal balls move on a line with a fixed rebound fraction and instantaneous contacts. The result covers one family of impact orders. Other orders have different thresholds.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
