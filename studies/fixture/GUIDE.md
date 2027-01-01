# Can a league be fair in two different ways?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#fixture) · [Full paper](../../docs/papers/fixture.pdf) · [Source](../../studies/fixture/paper.md) · [Lean](../../formal/Fixture.lean)

**114 · Sports scheduling · Minor · 11/20** · Research draft awaiting independent review

A league wants to avoid long runs of home or away games. It also wants to spread out who faces a team right after a tough opponent. The score for the second goal counts how often a team plays one opponent immediately after another, including the wrap between seasons. We found a way to improve that score while keeping venue repeats at their minimum.

## What we found

We built a 20-team season with the fewest possible venue repeats and none in round 2 or the last round. It scores 896 for uneven opponent sequences, where lower is better. The best published score we found for such seasons was 1,172. We also proved that large leagues cannot perfect both measures.

**Written proof · Exact certificate**

The saved seasons give checkable improvements at four sizes. The asymptotic obstruction uses a separate counting argument. There is no field test of competitive balance.

## Why it matters

Organizers get a season they can use as a starting point. In large leagues, keeping venue repeats near their minimum forces the opponent-sequence score at least about 42% above perfect balance.

**Potential impact 11/20** · Research 2/4 · Practice 2/4 · Advance 3/4 · Reach 1/4

Break minimization forces asymptotic carry-over excess and the new 20-team schedule cuts the score from 1,172 to 896. The comparator is restricted and match outcomes are untested.



## Connection to the release

Independent. We use counting, circular order and an inequality for integer frequencies.

## Proof and calculations

Arrange the teams in a circle according to when they repeat a venue. Count how often consecutive opponents cross each half-circle split. A constraint on those crossings forces an imbalance even for very large leagues.

The four saved seasons improve on the 2022 table of Xue, Ma and Shigeno for seasons of this kind at 14, 16, 18 and 20 teams. Two counting programs agree and a separate enumeration checks 117,600 pairs of transitions. Lean checks the complete 20-team season.

[Read the argument](../../studies/fixture/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks every fixture, venue restriction, break count and carry-over score of the 20-team schedule. Also checks one intersection inequality. The cut and limiting arguments remain in the paper.

* [Fixture.lean](../../formal/Fixture.lean) — `roundRobin`, `breaks`, `carry`, `overlap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We compare only seasons with the fewest venue repeats and none in round 2 or the last round. Seasons with more venue repeats can score lower. Çavdaroğlu and Atan published a 20-team season in 2022 that scores 506 with 44 repeats, against our 18. Our proven lower limit at 20 teams is 484, far below 896, so the best possible score remains open. The 42% figure may not be the best possible either. A lower score does not demonstrate improved match outcomes.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
