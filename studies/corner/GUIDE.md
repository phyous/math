# How accurately can a simple set of directions stand in for every possible rotation?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#corner) · [Full paper](../../docs/papers/corner.pdf) · [Source](../../studies/corner/paper.md) · [Lean](../../formal/Corner.lean)

**84 · Numerical integration** · Research draft awaiting independent review

Think of checking how a model looks from every possible angle. Some carefully chosen rotations can give exactly the same average as trying them all. We worked out the most complicated formulas you can average exactly when the samples come from one widely studied family of shapes.

## What we found

When we average over all 3D rotations using a common family of symmetric samples, we can get every degree-six formula right. Some degree-seven formulas always fail. We found the exact limits in higher dimensions too.

## Why it matters

For calculations that average over orientations, our test tells you when adding more samples of the same shapes can never fix the error. We also give exact sample recipes at each limit.

## Connection to the release

Independent. We used symmetric polynomials, Gaussian moments and rational certificates.

## Proof and calculations

We found test formulas that give a negative average over the whole sphere while staying nonnegative at every permitted sample. No positive weights can repair that mismatch. We then built rules that reach the last possible degree and showed how to transfer them to smaller dimensions.

Two different tests certify the signs on continuous intervals. Four exact weight calculations reach the stated limits. A tempting alternative to the last test fails at a point between two values that both look safe.

[Read the argument](../../studies/corner/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks all four separating polynomials by exact integer subdivision and all four endpoint constructions by positive integer moment identities. Projection, symmetry and the interpretation for rotations use written arguments.

* [Corner.lean](../../formal/Corner.lean) — `obstruction4`, `obstruction5`, `obstruction28`, `obstruction53`, `attain3`, `attain4`, `attain27`, `attain52`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Positive weights and points whose nonzero coordinates have equal magnitude apart from at most one exception. The rotation result uses polynomials in rotation matrix entries. We do not minimize sample counts.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
