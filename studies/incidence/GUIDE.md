# How quickly can a random walk forget its starting table?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#incidence) · [Full paper](../../docs/papers/incidence.pdf) · [Source](../../studies/incidence/paper.md) · [Lean](../../formal/Incidence.lean)

**116 · Markov chains · Minor · 9/20** · Research draft awaiting independent review

Several mismatches can be repaired into the same table. Counting only the rows still visible in each random ordering improves the coefficient by a factor of 62.5 where both estimates apply. The best bound for the walk itself remains open.

## What we found

For a walk on partial contingency tables, tracking the rows still available cuts a relaxation bound from 6400 d¹¹ to 102.4 d¹¹ at the same cutoff. The exponent was known. Here d is ten plus the product of the two side lengths each increased by one.

[EcoDataLab, physical spectral chain and general cutoff inequalities](https://github.com/EcoDataLab/contingency-tables/blob/73c900bd702a2299ebc63c8c5db524fcbd61a863/docs/physical-spectral-chain.md)

**Written proof · Partial check**

The submission covers coefficient 154.521484. The sharper 102.4 uses the separate §8 proof. Neither is a running time for the complete sampling algorithm.

## Why it matters

A sampler can explore partial tables faster by allowing a temporary mismatch. Relaxation bounds control how many steps may be needed before information about the starting table fades.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Keeping track of available rows cuts a comparison coefficient to 102.4 at the existing eleventh power. The earlier work already implies this exponent. The best coefficient for the chain is unknown.

The estimate improves the numerical certificate for a fixed sampling chain and explains when knowing the two side lengths pays off.

## Connection to the release

This uses the variance decomposition for a random walk, a discrete sum by parts, counting under permutations and a quadratic bound on the cost of repairing a mismatch.

## Proof and calculations

A direct inequality on cumulative sums retains both negative corrections to the transport cost. An affine majorant and an average over row and column permutations supply the new coefficient and the shape-dependent estimate.

Exact elimination checks 4,340 inequalities on seven chains. A second computation checks all 28 coefficients in the polynomial proof and rejects two false simplifications.

[Read the argument](../../studies/incidence/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

The complete Lean submission proves 154.521484 d¹¹ and the first shape bound. Section 8 gives a separate mathematical proof, with integer checks, of 102.4 d¹¹.

* [Incidence.lean](../../formal/Incidence.lean) — `affine`, `triple`, `independent`, `cubicIdentity`, `rounded`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is an ideal auxiliary chain. The earlier literature already implies the eleventh power at this cutoff. Neither the bound nor the tests give the runtime of a complete sampler.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
