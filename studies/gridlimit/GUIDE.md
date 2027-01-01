# Can the 30-pair grid record be beaten?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#gridlimit) · [Full paper](../../docs/papers/gridlimit.pdf) · [Source](../../studies/gridlimit/paper.md) · [Lean](../../formal/Gridlimit.lean)

**73 · Algebraic rigidity · Significant · 13/20** · Research draft awaiting independent review

The test also tells how many pairs are needed to survive arbitrary losses. To guarantee a contradiction after any two pairs are lost, the starting pattern needs at least 34 pairs.

## What we found

Thirty pairs are necessary in the complete grid used in a proof about unit distances. Allowing a single missing pair lowers the minimum to 29. We give an exact test for every pattern of available pairs.

[Big O Speedrun, trusted statement of the unit-distance final grid](https://github.com/bigospeedrun/verifier/blob/main/challenges/other-unit-distance-grid/Statement.lean)

**Written proof · Partial check**

The scripts check individual labels and deletion counts. The field construction, rank formula and universal impossibility below 30 rely on the written argument.

## Why it matters

The best known grid uses 30 pairs. A count of unknowns suggested a limit, but a different argument might still have worked on fewer pairs. We rule out that possibility under the current rules.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

The proof rules out every smaller score under the grid rules. It also handles partial data and erasures. The result is limited to the last algebraic step of a unit-distance argument.

The field counterexamples settle optimality under the complete-grid rules. The count for incomplete grids is a separate extension.

## Connection to the release

The rank calculation adapts an idea from satellite positioning, where one must distinguish changes in position from clock errors.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Treat the products around closed paths as known. A rank calculation tells whether any particular label must then satisfy a polynomial equation. Below the threshold every label can remain transcendental.

Checks 28,770 individual labels in finite-field calculations and 168 separate tree partitions. A search over block sizes tests the first 300 deletion budgets.

[Read the argument](../../studies/gridlimit/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Thirteen statements verify the counting steps, including the minimum grid area given a dense witness, and the combination of deletion costs. The algebraic criterion is a written proof.

* [Gridlimit.lean](../../formal/Gridlimit.lean) — `copyMinimum`, `emptyMin`, `rigidBlocks`, `witness`, `bipartite`, `atLeastEleven`, `leastPairs`, `splitEleven`, `completeGrid`, `firstWitness`, `merge`, `collapse`, `robustCost`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The result concerns the final algebraic step. It leaves the exponent for counting unit distances unchanged. The competition requires a complete grid, so 29 is ineligible.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
