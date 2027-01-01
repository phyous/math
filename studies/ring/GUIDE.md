# Can two linked counts act like coin flips?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ring) · [Full paper](../../docs/papers/ring.pdf) · [Source](../../studies/ring/paper/paper.tex) · [Lean](../../formal/Ring.lean)

**206 · Combinatorics · Minor · 4/20** · Research draft awaiting independent review

Walk around a circular board. Count the routes home and the routes to the opposite side. Round each count to the nearest multiple of the board’s size plus one and look at what’s left, including the sign. The two leftovers always agree on odd versus even in our test. Yet their signs matched only 50.03% of the time.

**Conditional extension · Data replay**

The empirical frequency is a count for the chosen walk. The prediction for the limiting distribution is conditional. The parity identity alone does not give it. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

Counting points on curves gives a second way to check huge counts without listing all the routes.

**Potential impact 4/20** · Research 1/4 · Practice 0/4 · Advance 1/4 · Reach 0/4

Exact parity illustrates linked counts in a designed walk. The headline frequency prediction relies on an unproved joint distribution and has no general walk guarantee.

The walk is designed to realize a point count. The parity relation is exact. Predicting all 64 sign patterns requires the joint Sato–Tate law on the sixfold product.

## Connection to the release

The joint Sato–Tate claim would imply that all 64 sign patterns for six counts occur equally often in the long run.

**[Joint Sato–Tate distribution](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670)**

Each count is tied to a curve. Knowing the distribution for each curve separately would leave the correlations open. We need a law for the six curves together, plus the paper’s argument about their joint symmetry group.

[Full source map](../source/APPLICATIONS.md#ring) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The argument connects walks with six curves and checks why their joint symmetry group splits.

Using all 78,461 rows gives an eighth moment of 103.898. Restricting to the 78,068 rows without any zero gives 104.088. The program checks both conventions. The survey cannot establish a limiting distribution.

[Read the argument](../../studies/ring/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Computes all six remainders at prime 149 by counting paths and by a separate character sum. It also verifies the opposite-site identity. The limiting frequencies remain conditional.

* [Ring.lean](../../formal/Ring.lean) — `six`, `curves`, `opposite`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A constructed walk. Parity is exact. The prediction of equal frequencies for the 64 strict sign patterns assumes the joint Sato–Tate law for the six curves. The individual laws alone do not suffice.

Independent review of the argument, evidence and priority is pending.
