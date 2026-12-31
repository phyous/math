# How few examples can a linear model train on without losing too much accuracy?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#selection) · [Full paper](../../docs/papers/selection.pdf) · [Source](../../studies/selection/paper.md) · [Lean](../../formal/Selection.lean)

**104 · Statistics** · Research draft awaiting independent review

Imagine you know the sale price of every home in town. You want to predict price from six features, such as size and age, but your linear model can train on only eight sales. You can pick those sales and give some more weight than others. How much does that limit cost you?

## What we found

Suppose the best linear model with six inputs scores 3 on a scale where lower error is better. Pick and reweight just eight examples and you can get as close to 5 as you like or do better. Some datasets force that gap.

[COLT 2025 · Question 2](https://proceedings.mlr.press/v291/hanneke25e.html)

## Why it matters

A team compressing a training set can now tell how much error is unavoidable in the worst case. The formula extends a guarantee that started at nine examples for six inputs and settles part of a question from COLT 2025.

## Connection to the release

Independent of the math release. We combine positive linear relations, an allocation over graph edges and rounding that respects the sample limit.

## Proof and calculations

We group examples whose errors can balance each other out. A graph shows which groups share information. We round a fractional plan to whole examples without ever exceeding the budget. One unusual four-dimensional arrangement needs a separate construction.

We tested all 32,768 graphs on six named points. In 60 cases a simple three-way choice failed and a larger mix worked. We also checked 15,401 ways to distribute the budget around a cycle and tried 80 ways to extend the exceptional configuration.

[Read the argument](../../studies/selection/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We verify six inequalities for the dimension reduction, graph rounding, exceptional four-dimensional fit and variance bound.

* [Selection.lean](../../formal/Selection.lean) — `pairCoverage`, `oddCycle`, `incident`, `gridBlock`, `anchorBudget`, `variance`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The selection sees all labels and can set positive training weights. The comparison uses squared error on the original dataset. It gives no guarantee on future examples or computation time.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
