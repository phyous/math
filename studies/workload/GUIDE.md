# When can every job finish as soon as the busiest machine could?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#workload) · [Full paper](../../docs/papers/workload.pdf) · [Source](../../studies/workload/paper.md) · [Lean](../../formal/Workload.lean)

**15 · Open-shop scheduling · Significant · 4/5** · Research draft awaiting independent review

For each fixed positive ε and sufficiently large m, a maximum machine load of at least (2+ε)m times the longest operation suffices. Examples fail just below 2m−2 times that length. Previous work proved 23m sufficient and announced 6m.

## What we found

For large shops, the critical workload on the busiest machine is about twice the machine count times the longest operation. Above that scale by any fixed percentage, a schedule can finish in exactly the time needed by that machine.

[Cherniavskii et al., pp. 1–4 and Theorem 1 (November 2026)](https://arxiv.org/abs/2611.38982v1)

## Why it matters

A job may visit machines in any order, but it cannot occupy two at once. Even a little idle time on a fully loaded machine breaks the target.

**Impact 4/5.** A matching leading constant resolves how much load rules out inefficiency in large open shops. The exact threshold for smaller shops remains unknown.

The proof identifies the leading constant in Woeginger’s sufficient-load question for general open shops.

## Connection to the release

A weighted matching assigns operations to positions and job cells. Extra weighted counts control how changes at one machine affect the options left at another.

## Proof and calculations

The construction groups operations of nearly equal length, assigns each job separated time intervals and saves some intervals for repairs. An exchange can fill a gap while moving just two existing assignments.

Exact checks cover 561 grid averages, 39,270 grids with gaps and a small matching experiment. A separate finite search replays 15 schedules with 12,960 operations and 150 exchanges.

[Read the argument](../../studies/workload/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven theorems count the permitted exchanges given the density bounds and check that a chosen exchange adds exactly the missing operation and position to the matching.

* [Workload.lean](../../formal/Workload.lean) — `membership`, `distinctPaths`, `oneDiagonal`, `diagonalLoss`, `pathCount`, `augmentation`, `admissiblePaths`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

No explicit machine cutoff or exact finite threshold. The randomized algorithm has expected polynomial time for rational inputs in the stated regime, with potentially very large constants.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
