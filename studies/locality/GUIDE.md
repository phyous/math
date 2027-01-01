# How much of a board can a fast win require?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#locality) · [Full paper](../../docs/papers/locality.pdf) · [Source](../../studies/locality/paper.md) · [Lean](../../formal/Locality.lean)

**72 · Combinatorial games and graph theory · Significant · 13/20** · Research draft awaiting independent review

The needed board can grow doubly exponentially even when every goal consists of just four sites. For connected graph targets the sharp universal radius after d claims is 2^(d−1)−1 for d at least three, improving 3^d. A shortest odd walk between branching vertices determines the winning time for three-edge paths in a triangle-free winning component.

## What we found

A strategy to win in five claims may need 133 available sites, even though no play uses more than five friendly marks. We find the exact worst-case size for every deadline. For the game of completing a three-edge path, we also find the fastest forced win on every finite graph.

[Duchêne and coauthors, Theorems 4.1 and 5.1 on graph games](https://arxiv.org/abs/2302.10972v3)

**Written proof · Examples only**

Direct play tests the formula on small graphs. The all-host argument uses the structure of path goals. The sharp general example lets goal size grow.

## Why it matters

Knowing which player wins leaves open both how quickly that player can force the result and how much of the board the strategy must cover.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

Gives exact time on every finite host for a path game and sharp general bounds on how large a winning strategy must be. The fixed four-site size estimate still has a gap.

The result quantifies finite support for simple stone-placing games and turns a winner classification for a graph game into an exact time formula.

## Connection to the release

Set-pair inequalities bound support size. Binary search with a cost for missing a target gives the distance bound. Graph double covers convert the distance estimate to an exact timing law.

## Proof and calculations

Shorten the strategy whenever one continuation can ignore the opening. Otherwise all chosen continuations share it. Searching for a distant goal through their shared sites costs one spare move each time a choice cannot belong to that goal. Lifting separate continuations to a bipartite graph handles odd cycles.

Direct play agrees with the path formula on 996 small connected graphs and ten larger cycles with a pendant edge. Independent finite checks cover the 133-site strategy, every single-site deletion, and the first impossible distances at five slack values. The four-site construction passed 3,968 defensive checks.

[Read the argument](../../studies/locality/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Twelve declarations prove the comparison budget and sharp upper and lower estimates for binary cut searches, plus the arithmetic for the support-size recurrence. They do not formalize the whole game argument.

* [Locality.lean](../../formal/Locality.lean) — `count`, `budget`, `interval`, `radius`, `complete_cost`, `interval_tight`, `radius_tight`, `overlap`, `attain`, `continue_labels`, `four_growth`, `successive_squares`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The deadline counts the winning player’s turns. Exact support-size examples allow goal sizes to grow with the deadline. For four-site goals the upper and lower bounds on logarithmic size have a remaining factor of order d / log d.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
