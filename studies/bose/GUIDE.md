# Do the two biggest groups in a quantum gas grow together?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#bose) · [Full paper](../../docs/papers/bose.pdf) · [Source](../../studies/bose/paper.md) · [Lean](../../formal/Bose.lean)

**94 · Statistical physics** · Research draft awaiting independent review

One way to group particles is to count how many share the same energy state. Another comes from all the ways identical particles can trade places in the calculation. Even if six particles share one state, they could trade places in two separate groups of three.

## What we found

We compared the busiest excited state in a model gas with the longest exchange cycle among excited particles. The gap between their typical sizes grows very slowly. The fluctuations of the two records become independent.

## Why it matters

A simulation may count exchange cycles as a way to track groups of particles. Near condensation, using the longest excited cycle as a stand-in for the busiest excited state can systematically miss the mark.

## Connection to the release

The result holds for a family of surfaces using established bounds. The proposed Selberg bound extends it to congruence surfaces with shorter loops, where unusually low energies might otherwise interfere.

**[Selberg’s eigenvalue conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)**

The proposed one-quarter bound, via Jacquet–Langlands transfer, excludes unusually low excited energies on a wider class of compact arithmetic surfaces. Controlling their combined contribution could also suffice.

[Full source map](../source/APPLICATIONS.md#bose) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We estimate how many states can hold a very large group. The chance that the same state sets both records shrinks. We then show that fixing the total particle count preserves that separation near condensation and above it.

We checked every permutation through seven particles and 64 pairs of thresholds. For seven particles one joint probability is 91.77%, while multiplying its two probabilities gives 89.79%. Independence only emerges in the limit.

[Read the argument](../../studies/bose/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the seven-particle fraction, a small-cycle recurrence, finite geometric moments and a probability identity. The spectral analysis, limit laws and transfer use written arguments.

* [Bose.lean](../../formal/Bose.lean) — `smallCycle`, `finiteJoint`, `jointError`, `finiteTail`, `overlapMoment`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An ideal, noninteracting gas at positive temperature on growing closed surfaces of curvature −1. Cycles refer to terms in a statistical calculation. Both records exclude the ground state.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
