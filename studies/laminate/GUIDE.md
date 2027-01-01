# How many layers keep a panel equally stiff in every direction?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#laminate) · [Full paper](../../docs/papers/laminate.pdf) · [Source](../../studies/laminate/paper.md) · [Lean](../../formal/Laminate.lean)

**164 · Composite structures · Minor · 9/20** · Research draft awaiting independent review

Fiber layers make a panel stronger in some directions than others. The order of those layers matters, because layers near the outside do more of the work when the panel bends. We found the shortest stack in a four-angle family that preserves the balance even when stiffness varies with depth according to a cubic curve.

## What we found

A mirrored panel needs 128 layers for exact balance under every cubic change of stiffness with depth in this model. If the outer edge is 10% stiffer following a quadratic curve, a carefully chosen 48-layer stack already comes within 0.2% of balance.

[Montemurro · higher-order isotropy](https://hal.science/hal-01152427v2)

**Finite result · Exact certificate**

Independent enumerations recover the exact balanced designs. The count assumes mirrored panels and the stated model for stiffness through the thickness.

## Why it matters

A requirement of exact balance more than doubles the minimum layer count here. The best 128-layer design still has eight places where fibers turn through a right angle.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

The exhaustive search sets a minimum of 128 layers for exact balance. In one example, a 48-layer design comes within 0.2%. Earlier work gives higher-order balance conditions, and the restricted designs still need strength tests.

Higher-order isotropy conditions already appear in Montemurro’s work. The result here is an exhaustive minimum within a restricted design class. Allowing 0.2% variation in the example metric makes 48 layers sufficient.

## Connection to the release

Independent. We use classical laminate theory and a partition into equal power sums.

## Proof and calculations

Equal bending response for the entire family of stiffness profiles requires equal sums of second and fourth powers of the layer positions. A complete search counts all partitions and tests the three possible pairings of opposite directions.

Two enumerations find 29,505 ways to group the layers at the exact minimum. A separate search minimizes the spread for thinner stacks, then checks the stiffness integrals with exact fractions.

[Read the argument](../../studies/laminate/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks all moments needed for the witness, the eight right angles, the two-ply run bound, and failure at the next even moment. The minimum comes from C++ enumeration. Replay requires a C++17 compiler.

* [Laminate.lean](../../formal/Laminate.lean) — `equal`, `transitions`, `truncation`, `triangular`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Equal-thickness mirrored layers with four specified directions, a generic anisotropic ply and a shared stiffness drift through cubic order. The design is a calculation. Its strength and manufacturability remain untested.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
