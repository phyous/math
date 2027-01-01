# How much of a correlation table can we keep when we switch to ranks?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shrink) · [Full paper](../../docs/papers/shrink.pdf) · [Source](../../studies/shrink/paper.md) · [Lean](../../formal/Shrink.lean)

**53 · Dependence modeling · Significant · 14/20** · Research draft awaiting independent review

Rank here has two meanings. A person’s rank is their place in a sorted list. Matrix rank counts the independent directions behind the table. Only the second meaning determines where the guarantee changes.

## What we found

For a table of n variables, the fraction of each off-diagonal entry we can always keep as a rank correlation approaches 3 divided by the natural logarithm of n, in relative terms. With six underlying factors, half is always possible and that guarantee becomes sharp.

[Shrinkage · Wang and Zhang, §4](https://arxiv.org/abs/2609.16278v2)

**Written proof · Partial check**

Finite assignments and a symmetric frame test the constructions. The retention rate for every dimension is a worst-case asymptotic statement.

## Why it matters

A table can pass the usual matrix tests and still describe ranks that no joint population can have. The result measures how far a worst-case target must change to become possible.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The sharp Spearman retention law closes the factor-three gap and identifies the rank transition. It gives a worst-case asymptotic design limit without a small-table sampler.

Gives a sharp worst-case rate for the shrinkage question in a December revision, including how the rate changes with the number of factors.

## Connection to the release

A new sharp estimate for sign correlations suggested how to group extreme coordinates. Random bins and conditional means extend that idea to ranks and to inputs with a fixed number of factors.

## Proof and calculations

Repeated measurements in many directions bound the fraction from above. To match it, group the variables at random, set aside groups containing extreme values and restore the required one-variable distributions without changing cross moments.

Checks all 124,800 small assignments in the bin experiment, the exact frame of 364 directions and an independent obstruction with 450 copies of each direction.

[Read the argument](../../studies/shrink/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a variance update, the bound on the deleted quadratic energy, an objective loss estimate and the contradiction at 90 percent retention for a finite example. The probability estimates and asymptotic argument are on paper.

* [Shrink.lean](../../formal/Shrink.lean) — `addVariance`, `binEstimate`, `noNineTenths`, `scoreLoss`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These are worst-case guarantees. The large-table formula gives a limiting ratio, so plugging in a small table does not give a safe rule. The proof does not give a fast sampler for a chosen matrix.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
