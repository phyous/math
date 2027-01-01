# Can population changes reveal why people pair up?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pairing) · [Full paper](../../docs/papers/pairing.pdf) · [Source](../../studies/pairing/paper.md) · [Lean](../../formal/Pairing.lean)

**04 · Econometric identification · Significant · 19/20** · Research draft awaiting independent review

After choosing origins and a common unit, rich population variation identifies each type’s joint taste distribution. With smoothness and overlap, the optimal worst-case error from N preselected markets scales as N to the power −1/D for central distribution values, where D is the largest number of partner types.

## What we found

Across markets with the same underlying preferences, changes in type populations alone can reveal both what each match is worth and how private tastes vary. No transfers need to be observed.

[Fahli and Galichon, §6.2.2, pp. 29–30](https://arxiv.org/abs/2609.06277v2)

## Why it matters

The same matching table can be explained by different combinations of match values and personal tastes. The result specifies which comparisons separate them and how precisely.

**Potential impact 19/20** · Research 4/4 · Practice 2/4 · Advance 4/4 · Reach 3/4

Researchers can infer both the value of a match and how preferences vary, then calculate how many markets to compare. This works without observing payments. It needs stable preferences, varied populations and complete counts, including singles.

The result gives a population-only design for separating surplus from nonparametric private tastes and a sharp accuracy limit for finite market comparisons.

## Connection to the release

Convex duality, integration against monotone functions, an averaging contraction and linear programming convert changes in population into constraints on hidden tastes.

## Proof and calculations

Markets near one active type reveal a choice rule in hidden quantile coordinates. Integrating responses around rectangles fixes the utility units. A localized change to correlated preferences proves a matching lower bound for preselected markets.

Checks 100 changed markets, 2,793 discrete utility vectors and two linear programs. A separate simulation recovers central probabilities to within 0.002 on its finest grid of synthetic markets.

[Read the argument](../../studies/pairing/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the rational common-increment argument, a clearing bound, the alternating-average error recurrence and a utility-cut bound.

* [Pairing.lean](../../formal/Pairing.lean) — `additive_rat`, `rigid_increments`, `quantile_squeeze`, `alternating_sum`, `nested_cuts`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model assumes a connected graph with at least two allowed pairings, transferable utility, stable surplus and tastes, observable singles and population-level tables. The finite guarantee uses designed population mixes and uniform overlap. It does not cover sampling error from a finite group of people without a separate error model.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
