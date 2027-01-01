# At the point where traffic first slows down, how long does it take to settle?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#traffic) · [Full paper](../../docs/papers/traffic.pdf) · [Source](../../studies/traffic/paper.md) · [Lean](../../formal/Traffic.lean)

**123 · Traffic flow and statistical physics · Minor · 11/20** · Research draft awaiting independent review

Place cars randomly on a road made of squares. Cars can move either alone or in pairs. Below a certain density the road eventually clears. At that density the cars still approach full speed, but watching for twice as long gives only a modest improvement. Kujala and Lukka worked out the steady flow in 2002. Fukś measured how fast it is approached in 2004. We prove that rate and find the constant in front of it.

## What we found

In a traffic model where pairs of cars can move together, simulations by Fukś in 2004 suggested how fast the flow settles at the first slowdown. We prove that rate and find the exact size of the gap. Late in a run, halving it takes about four times the updates.

**Written proof · Examples only**

Short rings check the traffic rule and simulations illustrate the predicted law. The asymptotic amplitude relies on the written counting argument for this particular model.

## Why it matters

A short simulation can mistake a slow approach to steady flow for a lasting traffic jam. Our formula estimates that error and says how the required run time grows as the desired accuracy increases.

**Potential impact 11/20** · Research 2/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

The predicted inverse square-root relaxation now has an exact amplitude and crossover for paired moves. These supply a simulation benchmark for one ideal road rule with random initialization.



## Connection to the release

Independent. We used random walks, renewal theory and conservation of empty space.

## Proof and calculations

We track the empty spaces between cars. After a while most nearby cars belong to stable groups. Counting the shortages of space ahead of those groups turns the slowdown into a question about the largest value reached by a random walk. An exact count of the possible groups then gives the size of the gap.

We compared two descriptions of a traffic update on 16,369 short circular roads. We also simulated 20 roads of 32,768 sites each. At update 512 they gave a scaled gap of 0.268 with a sampling error of 0.013. The exact limit is 0.256.

[Read the argument](../../studies/traffic/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks how adjacent zero gaps travel, when a group can appear or vanish, the queue identities and a polynomial factorization. The probability limit has a written proof.

* [Traffic.lean](../../formal/Traffic.lean) — `travels`, `birth`, `death`, `support_step`, `queue`, `running_max`, `crossing`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A deterministic road model with random initial positions. We use published results of Kujala and Lukka for the exact transition density and for counting the final groups of cars. The decay law itself is derived here. Real driving behavior is outside the model.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
