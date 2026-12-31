# How many people can a few messengers reach if each speaks only to direct neighbors?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#coverage) · [Full paper](../../docs/papers/coverage.pdf) · [Source](../../studies/coverage/paper.md) · [Lean](../../formal/Coverage.lean)

**88 · Network planning** · Research draft awaiting independent review

Suppose only a few people have time to pass a message on. They each tell all their direct contacts once. We let a planner see the whole contact list before choosing the messengers. Even in the hardest connected group of a given size, how far can the news travel?

## What we found

We give an exact guarantee for every network size and budget. In a connected group of 100, choosing 35 people well always reaches at least 85 including the messengers. Some networks make 86 impossible.

## Why it matters

The formula lets a planner set a minimum staffing level from group size alone. It also shows that the hardest networks at large budgets must contain many disjoint pairs of neighbors.

## Connection to the release

Independent of the math release. We use a decomposition of trees and an integer allocation argument.

## Proof and calculations

Keep just enough links to hold everyone together. We split this smaller network into pieces that each have a central person and short branches. Replacing the center with the people halfway along several branches can reach an extra person. The trick is to buy the cheapest of those improvements first.

We checked every tree shape from four to thirteen people and all 26,704 connected networks on six labeled people. We also checked 1,840 larger examples. At 100 people and 39 messengers, extending the earlier rule beyond its range would promise nine too many.

[Read the argument](../../studies/coverage/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We verify the integer budget comparison, the affordable number of replacements and the matching estimate.

* [Coverage.lean](../../formal/Coverage.lean) — `dichotomy`, `purchased`, `stability`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This extends an earlier formula valid up to 4 choices per 15 people. It assumes two-way links and lets the planner see the network before choosing.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
