# Do two ways of scanning the same circles see the same changes?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ford) · [Full paper](../../docs/papers/ford.pdf) · [Source](../../studies/ford/paper.md) · [Lean](../../formal/Ford.lean)

**157 · Number theory · Minor · 9/20** · Research draft awaiting independent review

Every fraction marks the center line of a circle. Fractions with larger denominators get smaller circles. Move a horizontal scan closer to the bottom and new circles come into view. We compared how the two readings change as we repeat that move. In December 2026 Verjovsky conjectured how large the readings themselves are on average. We do not prove that. Looking at changes damps the smallest circles, which makes our question easier. Combining the lines another way would give another correlation.

## What we found

We measured how much of a line falls inside a pattern of circles. A second reading, designed by Verjovsky, combines four lines. As both scans move, their changes have a limiting correlation of exactly one sixth. That value comes from his recipe, not the circles.

**Equivalence · Partial check**

Direct sections check finite scans. The equivalence concerns a mean square of differences. It does not resolve the conjecture for the original readings. The score covers the reduction. It gives no credit for resolving the open statements.

## Why it matters

We can predict how the readings vary together. That also puts a number on the minimum fluctuation in each signal. Verjovsky’s conjecture about the exact size of those fluctuations stays open.

**Potential impact 9/20** · Research 2/4 · Practice 0/4 · Advance 2/4 · Reach 1/4

A correlation of one sixth comes from the measurement rule. The proof works only after differencing nearby scans, which removes the hardest frequencies in the original conjecture.



## Connection to the release

The one-sixth limit needs no new assumption. For much wider spacing, a bound on the average squared change in either reading is equivalent to the ordinary Riemann hypothesis, a case covered by the release. Romero and an rStation paper gave related tests in late 2026.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

**[The ordinary Riemann hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

For a step of X divided by log X, a bound on the average squared difference in either observable is equivalent to the ordinary Riemann hypothesis. The one-sixth correlation in a shorter range and the lower bounds use no zero conjecture.

[Full source map](../source/APPLICATIONS.md#ford) · [What the statement audit checks](../source/README.md)

## Proof and calculations

Each denominator introduces its own repeating contribution. Some describe the same rhythm, so we combined them before comparing the two scans. The two measurements give very different weights to the same rhythms. Tracking those weights gives the one-sixth limit.

We compared two calculations. The first adds up the segments inside the circles. The second adds up repeating patterns. At a spacing of 12 the predicted correlation was 0.1182. The shorter scan gave 0.0801 and the longer one gave 0.1173. The one-sixth limit takes a growing spacing too.

[Read the argument](../../studies/ford/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks six algebraic statements, including the frequency weights, matrix constants and normalization behind one sixth. The convergence and zeta arguments are written proofs.

* [Ford.lean](../../formal/Ford.lean) — `filterTable`, `noFurtherTerms`, `covariance`, `normalized`, `dilationZeros`, `spacing`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We study changes between nearby scans, which is easier than the readings themselves. We change the inverse square root of the scan height. Both the scan range and the spacing grow under a stated limit. The full conjecture for single readings remains open here.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
