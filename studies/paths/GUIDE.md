# Can a rule win a thousand times and still lose?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#paths) · [Full paper](../../docs/papers/paths.pdf) · [Source](../../studies/paths/paper/paper.tex) · [Lean](../../formal/Paths.lean)

**153 · Discrete geometry · Minor · 9/20** · Research draft awaiting independent review

Draw a path across a square grid, making each line steeper than the last. We compared two rules for when you have to turn. Rule 3 gives more paths on every grid we counted from size 2 to 1,024. We found much larger grids where Rule 1 wins by a factor of more than 10¹⁵⁰. Then Rule 3 wins again. The two rules are our own choice and the two huge sizes were picked after an exploratory scan. The counting machinery is the work of Bureaux and Enriquez from 2016, who already tied the unrestricted count to the Riemann hypothesis.

**Equivalence · Exact certificate**

Enclosed sums certify reversals on two large grids. The infinite comparison is a separate question about these selected rules. No first crossing is identified. The score covers the reduction. It gives no credit for resolving the open statements.

## Why it matters

It is a concrete test of whether an apparently perfect numerical trend survives at larger scales.

**Potential impact 9/20** · Research 2/4 · Practice 0/4 · Advance 2/4 · Reach 1/4

Two large-grid reversals and infinite oscillations overturn a 1,024-grid trend. The two restrictions were chosen by the authors and the first crossover remains unknown.

The example proves a reversal between two counts at widely separated sizes. Its scale and the unknown first reversal limit the conclusion.

## Connection to the release

The reversals stand alone. A bound on the size of the lead across a family of games would be equivalent to generalized Riemann hypotheses.

**[Riemann hypotheses for Dirichlet functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The proposed equivalence compares a family of rules and all sufficiently large grids. A reversal in one particular game does not answer that question.

[Full source map](../source/APPLICATIONS.md#paths) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The paper gives the generating functions, endpoint bounds and large-grid interval calculations.

We counted short paths three ways. The estimates for the enormous grids use two integration methods and an explicit allowance for paths ending in the wrong place. Even after that correction, the winner at each highlighted size was clear.

[Read the argument](../../studies/paths/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Counts paths under both rules for grid sizes 1 through 5 and proves progress of each valid step. The large-grid bounds depend on the paper and interval arithmetic.

* [Paths.lean](../../formal/Paths.lean) — `small`, `progress`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Grid size means the number of squares along one side. For the huge grids we bounded the ratio of two counts. We have not determined the first grid where the lead changes, and the two highlighted sizes were selected after an exploratory scan. Every segment moves right, up or both.

Independent review of the argument, evidence and priority is pending.
