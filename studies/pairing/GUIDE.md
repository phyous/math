# Can population changes reveal why people pair up?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pairing) · [Full paper](../../docs/papers/pairing.pdf) · [Source](../../studies/pairing/paper.md) · [Lean](../../formal/Pairing.lean)

**34 · Econometric identification · Significant · 14/20** · Research draft awaiting independent review

After choosing origins and a common unit, rich population variation identifies each type’s joint taste distribution. With smoothness and overlap, the optimal worst-case error from N preselected markets scales as N to the power −1/D for central distribution values, where D is the largest number of partner types.

## What we found

When exact population shares are known across sufficiently varied markets with common preferences, the pattern of matches and singles can identify both match values and differences in private tastes, up to a normalization. No payment data are required.

[Fahli and Galichon, §6.2.2, pp. 29–30](https://arxiv.org/abs/2609.06277v2)

**Written proof · Examples only**

Identification uses exact population shares across linked markets. The market-count calculation controls deterministic coverage of the design. Sampling error and changing preferences would require new analysis.

## Why it matters

The same matching table can be explained by different combinations of match values and personal tastes. The result specifies which comparisons separate them and how precisely.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The proof gives conditions for learning preferences without transfer data, extending identification results for matching markets. It needs common preferences across markets and complete population shares. It gives no guarantee for noisy surveys.

The result gives a population-only design for separating surplus from nonparametric private tastes and a sharp accuracy limit for finite market comparisons.

## Connection to the release

Convex duality, integration against monotone functions, an averaging contraction and linear programming convert changes in population into constraints on hidden tastes.

## Proof and calculations

Markets near one active type reveal a choice rule in hidden quantile coordinates. Integrating responses around rectangles fixes the utility units. A localized change to correlated preferences proves a matching lower bound for preselected markets.

Tests of small linear programs and synthetic markets check selected comparisons. The finest grid recovers central probabilities within 0.002 in the simulation. These examples do not measure the worst-case rate or sampling error.

[Read the argument](../../studies/pairing/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the rational common-increment argument, a clearing bound, the alternating-average error recurrence and a utility-cut bound.

* [Pairing.lean](../../formal/Pairing.lean) — `additive_rat`, `rigid_increments`, `quantile_squeeze`, `alternating_sum`, `nested_cuts`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model assumes a connected graph with at least two allowed pairings, transferable utility, stable surplus and tastes, observable singles and population-level tables. The finite guarantee uses designed population mixes and uniform overlap. It does not cover sampling error from a finite group of people without a separate error model.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
