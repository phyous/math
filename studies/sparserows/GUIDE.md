# Can a larger table make it faster to find every shortest route?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#sparserows) · [Full paper](../../docs/papers/sparserows.pdf) · [Source](../../studies/sparserows/paper.md) · [Lean](../../formal/Sparserows.lean)

**47 · Algorithms · Significant · 15/20** · Research draft awaiting independent review

A new bound for the cost of sparse multiplication lets the algorithm lengthen one table dimension and reduce two other parameters together. This saves work on the table, the visits to its addresses and both kinds of correction.

## What we found

For directed graphs on n vertices, the worst-case exponent for finding all shortest distances falls from just above 2.85320838 to 2.8508883801. The algorithm handles negative integer weights when no cycle has negative total weight.

[Joseph Bebel, shared-row algorithm for deterministic integer APSP](https://github.com/bigospeedrun/verifier/tree/39b3e04ab534491b3eee0b3f69ad699f553306d1/submissions/apsp/josephbebel-apsp-shared-rows)

## Why it matters

Shortest-path algorithms combine many route calculations. Packing these together saves work, but the algorithm also has to remove contributions from unrelated routes. Both costs must come down together.

**Potential impact 15/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 3/4

Improves deterministic integer all-pairs shortest paths and gives min-plus witnesses at the same exponent. Seven product estimates and a schedule change make the saving possible. There is no measured crossover.

The result lowers a contested exponent for directed all-pairs shortest paths by tightening the cost of the sparse product and proving that the gain survives the recursive algorithm.

## Connection to the release

A theorem about the rank of a tensor turns the cost of multiplying tables into a question about distances. A weighted center and one matrix multiplication bound then control those distances together.

## Proof and calculations

One geometric inequality handles seven sparse products. A coordinated parameter change then lowers 28 costs by exactly 0.00232 while keeping the recursive schedules fixed.

Rational arithmetic checks every one of 16,384 binary basis coefficients, all seven price bounds, the moment estimates and the 28 charges. Three perturbed certificates are rejected.

[Read the argument](../../studies/sparserows/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

The standalone proof checks seven integer certificates and the rate change. A separate build checked the full signed word RAM statement using the shared-row machine construction.

* [Sparserows.lean](../../formal/Sparserows.lean) — `ledgerP`, `ledgerF1a`, `ledgerF1b`, `ledgerF2a`, `ledgerF2b`, `ledgerF3a`, `ledgerF4b`, `shift`, `rate`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The result is asymptotic on a signed word RAM with polynomially bounded integer weights. A practical crossover size is unknown. No claim is made for arbitrary real weights.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
