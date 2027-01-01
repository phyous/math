# How much revenue can a seller lose by pricing every item separately?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#loss) · [Full paper](../../docs/papers/loss.pdf) · [Source](../../studies/loss/paper.md) · [Lean](../../formal/Loss.lean)

**24 · Market design · Significant · 14/20** · Research draft awaiting independent review

The sharp ratio for m goods is log m minus log log log m minus Euler’s constant up to a vanishing error. When item values are independent draws from one law and bundling beats separate prices by a diverging factor, the extra return from any menu vanishes in units of separate revenue.

## What we found

For a single buyer, the worst revenue ratio grows like the natural logarithm of the item count. The correction also grows, as slowly as taking the logarithm three times. One price for everything can achieve this worst case to a vanishing absolute error.

[Giannakopoulos and Hahn, Proposition 4.3 and Section 6](https://arxiv.org/abs/2609.35711v3)

**Written proof · Partial check**

Equal-revenue examples test the lower bound. The universal upper bound over independent item laws uses a separate argument. The more general bundling comparison has extra hypotheses.

## Why it matters

A price list is easier to use than a menu of lotteries. The seller needs to know how far simple prices can fall short and when a single bundle can recover nearly everything.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Finds the worst loss to vanishing additive error, corrects an earlier estimate and characterizes when a single bundle recovers almost all the revenue. The estimates converge extremely slowly and require independent item values.

The result quantifies the exact asymptotic cost of separate pricing up to vanishing error and identifies when an unrestricted menu adds almost nothing to one posted bundle price.

## Connection to the release

Conditional probability, incentive constraints, concentration of sums and a local normal approximation turn a revenue comparison into a question about a small lower tail.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

The proof changes high item values into low reports one at a time. Truthful pricing then forces a revenue bound in terms of a rare lower quantile of what all the goods are worth. Exponential tilting evaluates that quantile.

Exact posterior and incentive checks on 6,504 joint outcomes, exact price calculations through 64 goods and an independent numerical inversion of the bundle distribution.

[Read the argument](../../studies/loss/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Ten proofs cover scalar revenue charging with negative residual allocations on finite grids and the optimal choice of one cap when its truncated mean matches separate revenue.

* [Loss.lean](../../formal/Loss.lean) — `affineSum`, `enoughLayers`, `allSold`, `diagonal`, `scalarCharge`, `expectedLayers`, `aggregate`, `signedScalarRevenue`, `capMotion`, `optimalCap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These are asymptotic statements for independent values that add across goods. Even the third logarithm changes slowly. The finer expansion concerns one bundle price. A single exceptional item can break the guarantee about the menu’s extra return.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
