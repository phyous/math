# Can a noisy yes or no beat a fixed list of numerical readings?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#critical) · [Full paper](../../docs/papers/critical.pdf) · [Source](../../studies/critical/paper.md) · [Lean](../../formal/Critical.lean)

**55 · Information theory · Significant · 14/20** · Research draft awaiting independent review

Imagine trying to locate a point inside a ball. Some triples are too spread out for one estimate to work even though each pair can share an estimate. The method asks questions that eliminate many such groups regardless of the answer.

## What we found

With the same limit on noise, choosing each question after the previous answer can beat even a fixed list that returns numbers. At the critical noise level the fixed list grows faster than any exponential in the dimension. An adaptive list needs at most an exponential number of yes-or-no answers.

[Wang · adaptive measurements](https://doi.org/10.5281/zenodo.25249810)

**Written proof · Examples only**

Exact decision trees check finite instances. The strict difference in growth rates needs both the adaptive construction and the fixed-measurement lower bound.

## Why it matters

This answers a question about the cost of adapting to earlier measurements. For every fixed positive noise ratio up to the critical value, the proposed procedure improves the exponential growth rate.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

At the critical noise level, adapting each yes-or-no question changes how fast the required number of tests grows. This settles a comparison between two measurement strategies, but the calculations can be prohibitive.

At the noise threshold, adaptation changes the growth of the required number of readings from faster than any exponential to exponential. This holds even for binary answers.

## Connection to the release

The analysis combines Yao–Yao partitions with a distribution on enclosing-ball witnesses and a bound for zonoid trimmed regions. It uses Wang’s fixed-query theorem for the comparison.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Weight small sets that cannot share an estimate. A geometric partition or an argument using averages finds two large groups far enough apart that a single sign must rule one out. Repeat until a common estimate fits.

Constructs sign trees on 109 finite sets, checks tilts and 432 small trimmed regions, and tests sign-cube obstructions in dimensions 512, 1,024 and 2,048.

[Read the argument](../../studies/critical/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the algebra of the tilts and the geometric margins, the sign and counting steps and the support estimate. The measure partitions and the limiting results are on paper.

* [Critical.lean](../../formal/Critical.lean) — `tiltMoment`, `lift`, `gain`, `margin`, `support`, `netSign`, `progress`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The queries may use arbitrary functions with a fixed sensitivity limit. Noise is bounded on every reading. The proof counts readings and can require an impractical amount of computation. It leaves the exact rate open at fixed positive noise.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
