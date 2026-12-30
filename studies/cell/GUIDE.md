# How many sizes does a crystal simulation need?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#cell) · [Full paper](../../docs/papers/cell.pdf) · [Source](../../studies/cell/paper/paper.tex) · [Lean](../../formal/Cell.lean)

**12 · Materials science** · Research draft awaiting independent review

A simulation repeats one patch of a crystal. Suppose we want the copies to line up in a triangular grid without stretching the crystal by more than 1%. Of the sizes from 400 to 450 building blocks, the best single choice fits 40% of our model shapes. Five fit 92%. We checked every smaller list.

## Why it matters

A team can prepare five reusable simulation sizes to cover most of this set of shapes.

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

We allow the grid to rotate and match its area to the cell. The percentage describes a mathematical distribution of shapes. Real crystals may require a fixed orientation, atom count or composition.

Independent review of the argument, evidence and priority is pending.
