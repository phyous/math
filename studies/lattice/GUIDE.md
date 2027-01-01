# How much can one measurement tell us about the shape of a crystal grid?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#lattice) · [Full paper](../../docs/papers/lattice.pdf) · [Source](../../studies/lattice/paper.md) · [Lean](../../formal/Lattice.lean)

**196 · Mathematical crystallography · Minor · 9/20** · Research draft awaiting independent review

Distances between points stay the same in a mirror. We also measure how two energy sums respond when we stretch and shear the grid. Taking the signed area between their gradients gives a number that changes sign in the mirror.

## What we found

Two crystal grids can differ in shape by about 0.025 in the natural distance, yet a test designed to detect reflections differs by less than four parts in ten to the twenty-second at every cell size.

[Herrero et al. · Theorem A](https://arxiv.org/abs/2607.21505)

**Equivalence · Numerical test**

Finite grid and Fourier sums check the example. The rate equivalence for the limiting variance depends on the precise arithmetic family. The score covers the reduction. It gives no credit for resolving the open statements.

## Why it matters

Combining ideal measurements can recover a wide range of shape information in an average sense. For these particular grids, even choosing the next measurement after seeing the earlier results cannot defeat the error bound.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Two different grids agree to within four parts in 10²² at every cell size. This warns against relying on one statistic under worst-case noise. Other measurements can distinguish the grids.

Two reflected shapes nearly a fortieth of a unit apart have differences below four parts in ten to the twenty-second for every cell index. The negative result concerns noisy measurements of a specific statistic.

## Connection to the release

The spanning theorem is unconditional. The predicted variance rate of 8/9 for repeated index-two averaging is equivalent to the level-one Maass Ramanujan bound at 2, a special case of the proposed gln result.

**[Ramanujan’s bound for Maass forms](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)**

At the prime 2 the proposed bound on level-one Maass forms is equivalent to a limiting variance rate of 8/9 for repeated averaging. The proof that one measurement suffices for mean-square approximation uses established results.

[Full source map](../source/APPLICATIONS.md#lattice) · [What the statement audit checks](../source/README.md)

## Proof and calculations

Reflecting the grid cancels the part that ignores orientation. We bound what remains by tracking the oscillations of a periodic function at every cell size. A separate calculation shows the exponential rate is sharp.

We compared direct sums over grid points with a separate Fourier calculation and checked how the value changes under reflection and a change of grid basis.

[Read the argument](../../studies/lattice/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a local generating function, the oriented derivative identity and the finite-cell subtraction. The spectral spanning theorem uses written arguments.

* [Lattice.lean](../../formal/Lattice.lean) — `euler`, `bracket`, `three_levels`, `filter_values`, `no_zero`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Two-dimensional unit-area lattices with reflections kept distinct and a specific statistic. The error bound is worst case. Independent noise that averages away would give a different problem.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
