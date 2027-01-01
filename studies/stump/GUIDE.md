# How much accuracy can we lose by asking just one question?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#stump) · [Full paper](../../docs/papers/stump.pdf) · [Source](../../studies/stump/paper.md) · [Lean](../../formal/Stump.lean)

**52 · Interpretable machine learning · Significant · 14/20** · Research draft awaiting independent review

Suppose you want two groups that a person can describe with one rule, like whether a reading exceeds a cutoff. Even if the computer chooses the best feature, the best cutoff and two new group centers, a few costly mistakes can be unavoidable. Gamlath, Jia, Polak and Svensson bounded this price in 2021 for every power and any number of groups. With more groups the rule becomes a short list of questions. Their bounds leave the exact number open. We find it for two groups.

## What we found

The best one-question split of a data set costs at most three times the best two-group fit under squared error, as Esfandiari and colleagues proved in 2021. With fourth powers we find a worst factor of about 13.48. Cost sums coordinate powers, with no outer root.

**Written proof · Exact certificate**

Interval bounds certify the fourth-power constant. The optimization argument treats a single threshold and weighted additive losses across coordinates.

## Why it matters

A single rule is easy to explain. If large mistakes are especially costly, even choosing the best feature and refitting both groups can leave a much larger penalty than squared error suggests.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The sharp two-cluster threshold cost changes behavior above squared loss, with a certified fourth-power factor above 13.48. This covers one split and additive coordinate powers.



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
