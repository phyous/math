# How many sizes does a crystal simulation need?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#cell) · [Full paper](../../docs/papers/cell.pdf) · [Source](../../studies/cell/paper/paper.tex) · [Lean](../../formal/Cell.lean)

**196 · Materials science · Minor · 9/20** · Research draft awaiting independent review

A simulation repeats one patch of a crystal. Suppose we want the copies to line up in a triangular grid without stretching the crystal by more than 1%. Of the sizes from 400 to 450 building blocks, the best single choice fits 40% of our model shapes. Five fit 92%. We checked every smaller list.

**Conditional extension · Exact certificate**

Enumeration establishes coverage for the fixed size range and target distribution. The large-scale estimate depends on further arithmetic input. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

This identifies the best five sizes for a specified distribution. For a square starting lattice all five fail, while size 418 works.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Proves five sizes cover 91.96 percent of a specified shape distribution versus 87.27 percent with four. The optimum depends on the chosen lattice, one-percent tolerance and narrow size window.

The five sizes are optimal for one target, shape distribution, distortion limit and search window. At the square parent the winning list fails and size 418 works. The separate scaling bound is conditional and its priority remains unchecked.

## Connection to the release

The list was checked directly. Ramanujan and Riemann bounds would tell us how many prime sizes are needed as the tolerance tightens.

**[Ramanujan bounds and Riemann hypotheses](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37637)**

We restrict the large-scale question to prime cell sizes. The bound needs control of Hecke eigenvalues and zeros of certain L-functions. The finite test covering 400 to 450 allows both prime and composite sizes.

[Full source map](../source/APPLICATIONS.md#cell) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The proof uses upper and lower area enclosures. The larger-budget scaling argument has additional assumptions.

We tried all 2,349,060 five-size lists, plus every shorter list. The best four cover about 87.3%. Two independently coded searches agreed on 5,100 individual tests. A square starting cell works at 418 with just 0.138% stretch.

[Read the argument](../../studies/cell/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the 90% cutoff using the supplied integer area enclosures and elementary bounds on π. The geometric enclosure algorithm is a separate computation.

* [Cell.lean](../../formal/Cell.lean) — `certificate`, `threshold`, `subsets`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A triangular target, a specific distribution of shapes up to height three, 1% stretch and sizes 400 through 450. Priority for the separate conditional estimate at larger sizes remains unchecked.

Independent review of the argument, evidence and priority is pending.
