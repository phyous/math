# How many points can a greedy matching leave behind?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#crossbar) · [Full paper](../../docs/papers/crossbar.pdf) · [Source](../../studies/crossbar/paper.md) · [Lean](../../formal/Crossbar.lean)

**107 · Computational geometry · Significant · 13/20** · Research draft awaiting independent review

With m existing segments, at most 2m points can remain if joining any two would create three mutually crossing segments. Known examples leave almost m points.

## What we found

If no three chosen segments may cross one another pairwise, a greedy rule that accepts every legal matching opportunity pairs at least half the arriving points.

[Source question · blocked points](https://arxiv.org/abs/2610.23130)

**Written proof · Examples only**

Exact geometry checks local configurations. The count of blocked endpoints gives the universal half guarantee and leaves the proposed two-thirds bound open.

## Why it matters

The earlier count of blocked points grew quadratically with the number of matches. The new linear bound guarantees a fixed share of points even when the arrival order is chosen against the rule.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

A linear bound on blocked points gives ordinary greedy matching a first constant guarantee here. It pairs at least half the points. The conjecture asks for two thirds, and a different algorithm already guarantees four fifths.

The upper bound drops from quadratic to linear. This gives a fixed fraction of points matched by any maximal solution under the stated crossing constraint.

## Connection to the release

A planar subdivision and a count of which exposed tips can arise from each direction replace a count of all possible supporting-line regions.

## Proof and calculations

Cut portions of the segments crossing a selected wall and extend exposed ends to restore convex cells. A triangular cell either saves a possible charge or contributes to an additional local count.

Exact rational geometry checked 1,032 oriented wall sides in 60 arrangements. A five-segment example needed the extra count. In a control allowing crossing triples, 12 segments blocked 37 points.

[Read the argument](../../studies/crossbar/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the finite injection count, summing local bounds, integrality and the half-matching guarantee. The geometric proof of each charge remains on paper.

* [Crossbar.lean](../../formal/Crossbar.lean) — `spareDirections`, `chamberBudget`, `linearBound`, `greedyHalf`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Points are in general position in the plane. At least two points must arrive. The conjectured two-thirds guarantee for this greedy rule remains open. A separate two-layer algorithm already guarantees four fifths.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
