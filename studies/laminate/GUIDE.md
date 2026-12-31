# How many layers keep a panel equally stiff in every direction?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#laminate) · [Full paper](../../docs/papers/laminate.pdf) · [Source](../../studies/laminate/paper.md) · [Lean](../../formal/Laminate.lean)

**47 · Composite structures** · Research draft awaiting independent review

Fiber layers make a panel stronger in some directions than others. The order of those layers matters, because layers near the outside do more of the work when the panel bends. We found the shortest stack in a four-angle family that preserves the balance even when stiffness varies with depth according to a cubic curve.

## What we found

We found a 128-ply design that keeps this balance under a family of stiffness changes through the panel. Our exhaustive search found no shorter design in the class. Without those changes, 48 plies suffice.

## Why it matters

Designers get an exact layer order and a tradeoff. Every shortest design requires at least eight interfaces where fibers turn 90 degrees. Ours reaches that minimum.

## Connection to the release

Independent. We use classical laminate theory and a partition into equal power sums.

## Proof and calculations

Equal bending response for the entire family of stiffness profiles requires equal sums of second and fourth powers of the layer positions. A complete search counts all partitions and tests the three possible pairings of opposite directions.

The search found 29,505 partitions at 128 layers. Only one can achieve eight right-angle transitions. A direct integration over 97 directions confirmed equal response for the new stack and exposed a difference in the 48-layer comparison.

[Read the argument](../../studies/laminate/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks all moments needed for the witness, the eight right angles, the two-ply run bound, and failure at the next even moment. The minimum comes from C++ enumeration. Replay requires a C++17 compiler.

* [Laminate.lean](../../formal/Laminate.lean) — `equal`, `transitions`, `truncation`, `triangular`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Equal-thickness mirrored layers with four specified directions, a generic anisotropic ply and a shared stiffness drift through cubic order. The design is a calculation. Its strength and manufacturability remain untested.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
