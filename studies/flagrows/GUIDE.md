# Can we cancel false matches before correcting the shortest paths?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#flagrows) · [Full paper](../../docs/papers/flagrows.pdf) · [Source](../../studies/flagrows/paper.md) · [Lean](../../formal/Flagrows.lean)

**123 · Algorithms · Minor · 12/20** · Research draft awaiting independent review

The extra labels fit on the output side of the multiplication. A counting argument shows why they need no larger bound on the number of rows accessible from each input. This makes the cancellation affordable.

## What we found

For directed graphs with polynomially bounded integer weights and no negative cycle, the claimed deterministic time exponent for computing all shortest distances falls from 2.8508883801 to 2.8490655.

[Earlier shared-row proof and the six child solvers used here](https://github.com/phyous/apsp-28508883801-lean/tree/9f4eeb0772dae14d3840a7ec983886d1714d89a6)

**Written proof · Exact certificate**

The certificate checks 39 cost inequalities for the new exponent. Finite tests check signed corrections. The full algorithm and runtime have a written proof.

## Why it matters

Grouping shortest-path queries in the same table lets one multiplication do more work. It can also mix up routes meant for different queries. Correcting all the mistakes separately can wipe out the gain.

**Potential impact 12/20** · Research 2/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

The new way to cancel false matches improves the time exponent by 0.0018228801. This is a technical gain on the same shortest-path problem. The proof gives no practical speed estimate.

Moving signed cancellation to shared sparse outputs gives a different top-level algorithm and saves 0.0018228801 in the exponent. The cost improvement is small and has no measured application. This is the same shortest-path problem as the preceding bound.

## Connection to the release

Borrow a trick from integer 3SUM. Attach extra labels, add and subtract several products, then correct only the matches that survive.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Three kinds of incorrect matches need separate estimates. Smaller problems are cut along three dimensions so they fit six previously proved routines. A final cost calculation leaves a strict margin below the claimed exponent.

Rational bounds cover all 39 correction endpoints and tails. Direct counts agreed at 4,608 test points. An independent check recovered 18,679 records across all 720 permutations of six bits.

[Read the argument](../../studies/flagrows/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyFlagrows.codedRows, exhausted and survivor check the row count, cancellation and a displacement bound. The probabilistic estimates, geometry and algorithm rely on the written proof.

* [Flagrows.lean](../../formal/Flagrows.lean) — `codedRows`, `diagonal`, `exhausted`, `rounding`, `survivor`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The gain is asymptotic. The full result depends on the cited tensor bounds and child algorithms. It has no full Lean verification or demonstrated practical speedup.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
