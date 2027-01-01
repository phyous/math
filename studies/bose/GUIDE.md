# Do the two biggest groups in a quantum gas grow together?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#bose) · [Full paper](../../docs/papers/bose.pdf) · [Source](../../studies/bose/paper.md) · [Lean](../../formal/Bose.lean)

**108 · Statistical physics · Significant · 13/20** · Research draft awaiting independent review

One way to group particles is to count how many share the same energy state. Another comes from all the ways identical particles can trade places in the calculation. Even if six particles share one state, they could trade places in two separate groups of three. Holzmann and Krauth showed in 1999 how the average number of long cycles follows from how full the states are. The gap between our two records comes from that relation. We add the joint law of the two records and their independence in the limit.

## What we found

In an ideal gas on growing curved surfaces, we compared the busiest excited state with the longest excited exchange cycle. The gap grows very slowly. They become independent only in the limit. In models of a size one can simulate they stay strongly correlated.

**Conditional extension · Partial check**

Small permutations check dependence in finite systems. The limiting law uses explicit spectral and geometric conditions. Additional arithmetic input extends the range of surfaces. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

Counting exchange cycles is one way to track groups of particles in a simulation. The theorem shows that the longest excited cycle and the busiest excited state are different records in the end. It gives no practical advice for simulations at sizes a computer can reach.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

The two excited-state records separate by a double logarithm and become independent, despite strong dependence in finite examples. This is an ideal gas on growing hyperbolic surfaces with spectral restrictions.



## Connection to the release

The result holds for a family of surfaces using established bounds. The proposed Selberg bound extends it to congruence surfaces with shorter loops, where unusually low energies might otherwise interfere.

**[Selberg’s eigenvalue conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)**

The proposed one-quarter bound, via Jacquet–Langlands transfer, excludes unusually low excited energies on a wider class of compact arithmetic surfaces. Controlling their combined contribution could also suffice.

[Full source map](../source/APPLICATIONS.md#bose) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We estimate how many states can hold a very large group. The chance that the same state sets both records shrinks. We then show that fixing the total particle count preserves that separation near condensation and above it.

We checked every permutation through seven particles and 64 pairs of thresholds. For seven particles one joint probability is 91.77%, while multiplying its two probabilities gives 89.79%. In a model with about 34,000 energy states the two records still had a correlation of 0.57. Independence only emerges in the limit.

[Read the argument](../../studies/bose/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the seven-particle fraction, a small-cycle recurrence, finite geometric moments and a probability identity. The spectral analysis, limit laws and transfer use written arguments.

* [Bose.lean](../../formal/Bose.lean) — `smallCycle`, `finiteJoint`, `jointError`, `finiteTail`, `overlapMoment`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An ideal, noninteracting gas at positive temperature on growing closed surfaces of curvature −1. Cycles refer to terms in a statistical calculation. Both records exclude the ground state. The independence is a limit law and the approach to it is very slow.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
