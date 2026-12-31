# At the point where traffic first slows down, how long does it take to settle?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#traffic) · [Full paper](../../docs/papers/traffic.pdf) · [Source](../../studies/traffic/paper.md) · [Lean](../../formal/Traffic.lean)

**90 · Traffic flow and statistical physics** · Research draft awaiting independent review

Place cars randomly on a road made of squares. Cars can move either alone or in pairs. Below a certain density the road eventually clears. At that density the cars still approach full speed, but watching for twice as long gives only a modest improvement.

## What we found

In a model where pairs of cars can move together, simulations in 2004 suggested a pattern at the first slowdown. We proved it. Late in the run, halving the gap to steady traffic flow takes about four times as many updates.

## Why it matters

A short simulation can mistake a slow approach to steady flow for a lasting traffic jam. Our formula estimates that error and says how the required run time grows as the desired accuracy increases.

## Connection to the release

Independent. We used random walks, renewal theory and conservation of empty space.

## Proof and calculations

We track the empty spaces between cars. After a while most nearby cars belong to stable groups. Counting the shortages of space ahead of those groups turns the slowdown into a question about the largest value reached by a random walk.

We compared two descriptions of a traffic update on 16,369 short circular roads. We also simulated 20 roads of 32,768 sites each. At update 512 they gave a scaled gap of 0.268, close to the 0.259 estimated from the random walk.

[Read the argument](../../studies/traffic/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks how adjacent zero gaps travel, when a group can appear or vanish, the queue identities and a polynomial factorization. The probability limit has a written proof.

* [Traffic.lean](../../formal/Traffic.lean) — `travels`, `birth`, `death`, `support_step`, `queue`, `running_max`, `crossing`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A deterministic road model with random initial positions. We use the published steady flow result for the exact transition density. The decay law in terms of group statistics is derived here. Real driving behavior is outside the model.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
