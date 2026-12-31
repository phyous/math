# How much accuracy can we lose by asking just one question?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#stump) · [Full paper](../../docs/papers/stump.pdf) · [Source](../../studies/stump/paper.md) · [Lean](../../formal/Stump.lean)

**68 · Interpretable machine learning** · Research draft awaiting independent review

Suppose you want two groups that a person can describe with one rule, like whether a reading exceeds a cutoff. Even if the computer chooses the best feature, the best cutoff and two new group centers, a few costly mistakes can be unavoidable.

## What we found

The best one-question split of a data set costs at most three times the best two-group fit under squared error. We proved that if you penalize large misses with fourth powers instead, the worst factor jumps to about 13.48.

## Why it matters

A single rule is easy to explain. If large mistakes are especially costly, even choosing the best feature and refitting both groups can leave a much larger penalty than squared error suggests.

## Connection to the release

Independent of the proposed math release. We use convexity and randomized feature cuts.

## Proof and calculations

We reduce all data sets and dimensions to an optimization over a few real numbers. We build examples that approach the resulting limit, including the cost of allowing both groups to choose new centers.

Exact polynomial bounds on 1,053 intervals place the fourth-power factor between 13.4802 and 13.4803. A separate five-feature example exceeds 13.47999 after allowing the centers to move.

[Read the argument](../../studies/stump/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the polynomial certificate behind the fourth-power upper bound over rational inputs. The sharp general reduction and growth law use written proofs.

* [Stump.lean](../../formal/Stump.lean) — `sq`, `remainder`, `bound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The ratios describe worst-case sums of powered coordinate errors across weighted data sets. They are not forecasts for a particular data set or for larger decision trees.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
