# How much can a ban on lotteries cost a market?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#tradewelfare) · [Full paper](../../docs/papers/tradewelfare.pdf) · [Source](../../studies/tradewelfare/paper.md) · [Lean](../../formal/Tradewelfare.lean)

**57 · Mechanism design · Significant · 14/20** · Research draft awaiting independent review

The sharp fraction is explicit for every finite list of buyer type probabilities. A polynomial-time algorithm achieves it. Optimizing exactly is tractable for distinct scalar values and NP-hard when the list of product variants grows, even with only two positive values per buyer.

## What we found

With two equally likely seller costs shared across all variants, a deterministic Bayesian mechanism can guarantee three quarters of efficient gains. Larger finite markets approach that worst case. Smaller markets can have a better guarantee.

[Bayesian case · Conitzer](https://arxiv.org/abs/2610.08795v1)

[Conitzer, Open problem, §1](https://arxiv.org/abs/2610.08795v1)

**Written proof · Partial check**

The proof gives the guarantee at each fixed buyer prior. Three quarters is a sharp limiting guarantee in the equal-cost-probability case. The hardness result concerns Bayesian reporting.

## Why it matters

A random choice between two acceptable products can keep a more selective buyer from claiming a discount. That extra revenue can determine whether a separate large sale can take place.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

A matching worst-case construction quantifies the price of deterministic trade under a common seller cost. The guarantee applies to finite listed priors. It leaves the different dominant-strategy question open.

The result gives the exact price of deterministic trade for any finite prior in this model and settles the Bayesian variants of an open mechanism design problem.

## Connection to the release

The revenue threshold uses the vertex cover construction of Guruswami and coauthors for unit-demand pricing. A new seller financing constraint turns that pricing decision into a sharp welfare loss.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Pair the low-value and high-value sales that a family of price menus would have to miss. Two applications of Cauchy–Schwarz give the guarantee. In the hardest markets one large sale can proceed only if the other offers supply enough revenue.

Checks 47,520 finite scalar markets, including 347 comparisons with independent allocation searches, and large witnesses through 1,025 types. Separate tests cover graph contracts and profitable deviations.

[Read the argument](../../studies/tradewelfare/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the paired interval and efficiency inequalities, the exclusion of extra sales from payment bounds and a revenue cap for lists of low buyers. The incentive arguments and complexity reduction are on paper.

* [Tradewelfare.lean](../../formal/Tradewelfare.lean) — `quadratic`, `cauchy`, `paired_sum`, `finite_cap`, `efficiency`, `no_extra_sales`, `harmonic_cap`, `graph_revenue`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The costs are common across products, and the buyer and seller have independent private types with known probabilities. The fraction measures gains compared with no sale. It is a worst-case bound.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
