# Can a league be fair in two different ways?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#fixture) · [Full paper](../../docs/papers/fixture.pdf) · [Source](../../studies/fixture/paper.md) · [Lean](../../formal/Fixture.lean)

**31 · Sports scheduling** · Research draft awaiting independent review

A league wants to avoid long runs of home or away games. It also wants to spread out who faces a team right after a tough opponent. We found a way to improve that second measure while keeping the first at its best possible value.

## What we found

We built a 20-team season with the minimum 18 repeats of a home or away assignment. It also cuts a published score for uneven opponent sequences from 1,172 to 896. We proved there is a limit to improving both measures at once.

## Why it matters

Organizers get a season they can use as a starting point. In large leagues, keeping venue repeats near their minimum forces the opponent-sequence score at least about 42% above perfect balance.

## Connection to the release

Independent. We use counting, circular order and an inequality for integer frequencies.

## Proof and calculations

Arrange the teams in a circle according to when they repeat a venue. Count how often consecutive opponents cross each half-circle split. A constraint on those crossings forces an imbalance even for very large leagues.

The four saved seasons improve the published comparison at 14, 16, 18 and 20 teams. Two counting programs agree and a separate enumeration checks 117,600 pairs of transitions. Lean checks the complete 20-team season.

[Read the argument](../../studies/fixture/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks every fixture, venue restriction, break count and carry-over score of the 20-team schedule. Also checks one intersection inequality. The cut and limiting arguments remain in the paper.

* [Fixture.lean](../../formal/Fixture.lean) — `roundRobin`, `breaks`, `carry`, `overlap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The score counts how often a team plays one opponent immediately after another, including the wrap between seasons. It measures schedule balance. A lower score does not demonstrate improved match outcomes. The best possible score for 20 teams remains open here.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
