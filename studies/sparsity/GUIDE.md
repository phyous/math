# Which graphs make orthogonality equations prime?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#sparsity) · [Full paper](../../docs/papers/sparsity.pdf) · [Source](../../studies/sparsity/paper.md) · [Lean](../../formal/Sparsity.lean)

**20 · Commutative algebra and graph theory · Significant · 14/20** · Research draft awaiting independent review

The forbidden graphs are the four-leaf star, K₂,₃ and the cube. Removing a spanning cycle from K₆,₆ in dimension five gives three components of maximum dimension. In the larger examples every top component obeys even the missing equations.

## What we found

Three forbidden subgraphs characterize primality over every field in dimension four. In every dimension from five on, a connected bipartite graph defeats the proposed test based only on complete bipartite subgraphs.

[Conca and Welker, Questions 9.2 and 9.3](https://msp.org/ant/2019/13-2/ant-v13-n2-p06-s.pdf#page=27)

**Written proof · Numerical test**

Exhaustive tests on all 65,536 small supports and 110,275 cycle matrices check the criteria and counts. Primality over all fields, normality, irreducibility and divisor classes use the written proof.

## Why it matters

The result answers two questions of Conca and Welker and gives an exact replacement test when each column omits at most two edges.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Answers two published questions on which graphs have prime ideals of orthogonality equations. The counterexamples identify rank obstructions missed by the older test. The exact replacement test still needs a restriction on missing edges.

Two explicit graph ideal questions get opposite answers, with a sharp counterexample family and a separate forest class-group calculation.

## Connection to the release

A rank-one matrix uses a complete bipartite subgraph. Matrices with higher rank can impose obstructions invisible to that test.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Deleting endpoints gives two constraints on a rank defect. Switching the two missing edges isolates the cube. Comparing two spaces of solutions converts the bipartite problem to ranks of matrices supported on graph edges.

All 65,536 four-by-four support masks, connected labeled cubic graphs through eight vertices, finite solution counts and 2,932 forests challenge the results.

[Read the argument](../../studies/sparsity/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Lean proves the cyclic rectangle inequality, rank comparisons and matching implications. The algebraic geometry, dimension computations and divisor arguments are written proofs.

* [Sparsity.lean](../../formal/Sparsity.lean) — `packing`, `cycleRectangle`, `cycleBadRank`, `perfectMatching`, `repair`, `crown`, `rankOneBudget`, `shift`, `defect`, `contraction`, `twiceProduct`, `middleProduct`, `bestRank`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The complete intersection characterization at four assumes maximum degree three. The partition formula requires at most two missing neighbors per right vertex. Two older sources were inaccessible.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
