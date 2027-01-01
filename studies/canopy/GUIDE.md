# Can a growing network stay below twice the cheapest cost?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#canopy) · [Full paper](../../docs/papers/canopy.pdf) · [Source](../../studies/canopy/paper.md) · [Lean](../../formal/Canopy.lean)

**37 · Online network design · Significant · 14/20** · Research draft awaiting independent review

The guarantee holds after each terminal insertion in any fixed finite metric. The algorithm tracks the value of alternate connections serving at most four terminals each.

## What we found

Yes, if all possible junctions are known in advance. A deterministic algorithm stays within 1.9998 times the cheapest current network and limits the number of edges changed at each arrival by a fixed constant.

[Maharjan, Bhattarai, Sharma and Kulkarni, Theorem 4.1](https://arxiv.org/abs/2612.42804v2)

**Written proof · Examples only**

Small insertions test tree changes. The all-prefix proof needs every possible junction in advance and an extremely large update budget. No deletion guarantee follows.

## Why it matters

Connecting only the locations requested so far can cost almost twice the optimum. Using a junction early can help, but replacing an entire network on each arrival would defeat the point of a limit on changes.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Breaks the factor-two barrier with bounded changes on every insertion, showing known spare junctions help. The 1.9998 ratio needs a prohibitive update constant and excludes deletions.

The terminal-only factor of two can be beaten with a fixed number of edge changes per new request when extra junctions are available.

## Connection to the release

Graphic rank measures the overlap of possible savings. A binary tree decomposition and a matching argument provide a small set of connections to compare against.

## Proof and calculations

The argument counts how many connections each small tree can replace at each length. Two thresholds measure how much work is waiting and how much of the apparent saving survives later changes.

Checks 4,110 tree cuts and 872 arrival prefixes, including a separate stress test with shorter budgets.

[Read the argument](../../studies/canopy/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven proofs check the arithmetic of the marginal estimates, the bounds on waiting, the two thresholds and the final ratio.

* [Canopy.lean](../../formal/Canopy.lean) — `quietRank`, `earlierBoundary`, `slotBound`, `twoThresholds`, `coverBound`, `jointCharge`, `outputRatio`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The constant is much too large for deployment. The proof requires advance knowledge of all possible sites and does not cover deletions.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
