# How much can one measurement tell us about the shape of a crystal grid?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#lattice) · [Full paper](../../docs/papers/lattice.pdf) · [Source](../../studies/lattice/paper.md) · [Lean](../../formal/Lattice.lean)

**92 · Mathematical crystallography** · Research draft awaiting independent review

Distances between points stay the same in a mirror. We also measure how two energy sums respond when we stretch and shear the grid. Taking the signed area between their gradients gives a number that changes sign in the mirror.

## What we found

We found a test that can tell a crystal grid from its mirror image. Combining its averages over many cell sizes with a constant lets us approximate any shape statistic of finite variance in mean square.

[The Ramanujan connection](https://github.com/phyous/math/blob/main/studies/source/APPLICATIONS.md#lattice)

## Why it matters

One fixed test can reveal the slowest possible loss of shape information as cells are averaged. It also gives a precise way to test a prediction from number theory.

## Connection to the release

The spanning theorem is unconditional. The predicted variance rate of 8/9 for repeated index-two averaging is equivalent to the level-one Maass Ramanujan bound at 2, a special case of the proposed gln result.

**[Ramanujan’s bound for Maass forms](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)**

At the prime 2 the proposed bound on level-one Maass forms is equivalent to a limiting variance rate of 8/9 for repeated averaging. The proof that one measurement suffices for mean-square approximation uses established results.

[Full source map](../source/APPLICATIONS.md#lattice) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We remove the terms that explode on very thin cells. The remaining statistic picks up both mirror-symmetric and mirror-sensitive patterns. Repeating the cell averages can then isolate any part of the spectrum to arbitrary mean-square accuracy.

We compared direct sums over grid points with a separate Fourier calculation and checked how the value changes under reflection and a change of grid basis.

[Read the argument](../../studies/lattice/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a local generating function, the oriented derivative identity and the finite-cell subtraction. The spectral spanning theorem uses written arguments.

* [Lattice.lean](../../formal/Lattice.lean) — `euler`, `bracket`, `three_levels`, `filter_values`, `no_zero`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Ideal two-dimensional lattices of fixed area with reflections kept distinct. The approximation uses a growing collection of cell sizes. We give no guarantee of quick or stable recovery from noisy data.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
