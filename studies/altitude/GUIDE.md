# How long a chain of contacts must a hypercube contain?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#altitude) · [Full paper](../../docs/papers/altitude.pdf) · [Source](../../studies/altitude/paper.md) · [Lean](../../formal/Altitude.lean)

**11 · Graph theory · Significant · 14/20** · Research draft awaiting independent review

The guarantee applies even after deleting vertices or edges, with average degree replacing dimension. It also holds for subgraphs of products of trees, and there is a deterministic polynomial-time search.

## What we found

If the edges of a cube of dimension d are used once each, in any order, we can always follow a path of at least d/20 edges in that order without revisiting a vertex.

[Growth question · Kulamarva](https://arxiv.org/abs/2612.43876)

[Kulamarva · linear growth question](https://arxiv.org/abs/2612.43876)

**Written proof · Examples only**

Walk enumeration tests the probability calculation in small cubes. Loop erasure and the two weighted estimates prove linear growth in every dimension.

## Why it matters

A recent counterexample ruled out the conjectured guarantee of d contacts. The new lower bound shows that a fixed fraction of d always survives.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

This settles the growth rate left open by a recent counterexample. The same argument works in products of forests. The earlier bound is stronger below 1,048,576 dimensions and the best constant remains unknown.

A recent counterexample ruled out a path of full dimension. The proof settles the remaining growth question for hypercubes and extends to every subgraph of a product of forests.

## Connection to the release

The number of downward moves from each distance level controls a weighted sum of squared visit probabilities in both chronological directions.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

A walker takes each available edge with a small probability. Looking forward and backward from a move bounds the chance that it sits inside a loop. Controlling those chances limits how much of the walk is lost when loops are removed.

Compares the two-pass formula with 32,185 walk outcomes across 93 edge orders, including 2,311 outcomes with loops. Checks the deterministic search on two cubes.

[Read the argument](../../studies/altitude/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six algebraic steps verify the probability update bounds, the weighted energy identity and the consequences of the two coupled inequalities.

* [Altitude.lean](../../formal/Altitude.lean) — `injection`, `peakChange`, `energyIdentity`, `radialLoss`, `coupled`, `farPeak`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The optimal fraction remains unknown. The earlier lower bound is stronger below 1,048,576 dimensions. Polynomial time is measured in the size of the explicitly given graph.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
