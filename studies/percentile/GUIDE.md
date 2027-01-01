# How much farther can a vote send people?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#percentile) · [Full paper](../../docs/papers/percentile.pdf) · [Source](../../studies/percentile/paper.md) · [Lean](../../formal/Percentile.lean)

**142 · Voting theory · Minor · 9/20** · Research draft awaiting independent review

We found the exact cutoffs between unbounded cost, a factor of five and a factor of three for any fixed shortlist and any nonincreasing rank scores. With four sites and two approvals the cutoffs are two thirds and seven ninths.

## What we found

For four sites and two approvals per voter, an eligible winner can be five times as far away as the best site at the 75th percentile. At the 80th percentile the worst factor drops to three.

[Source comparison · approval and veto](https://arxiv.org/abs/2507.17981)

**Written proof · Examples only**

Finite score vectors and geometric constructions test the extremes. The bound uses the specified percentile, number of sites and approval count.

## Why it matters

A public service choosing a site by rankings may care about travel for people far from the site. The guarantee changes with both the size of the shortlist and how many ranks receive points.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The exact cutoffs for a fixed number of sites let a planner check a vote’s worst-case travel guarantee. The factors were known in wider settings, and this applies to a particular set of eligible winners.

An exact guarantee for one rule under a specific distance objective. It gives a useful benchmark for choosing the approval count.

## Connection to the release

A fractional matching governs who can veto whom. Eliminating a variable from two capacity inequalities and constructing a metric with the required distances gives sharp thresholds.

## Proof and calculations

Two constraints on the fraction preferring a winner to a rival become sufficient after rotating the other candidates. A three-group metric example realizes the cost jump.

Exact checks covered 209 score vectors, 555 examples reaching a factor of five, and 22,189 small ballot profiles. The program uses all candidate subsets for matching and shortest paths for distances.

[Read the argument](../../studies/percentile/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the first capacity comparison, the pairwise support inequality and its tight masses, and one metric bound. Realization of all ballot types and the complete threshold theorem remain written arguments.

* [Percentile.lean](../../formal/Percentile.lean) — `firstCut`, `pairBound`, `tight`, `nearTop`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The result uses the full veto core and arbitrary electorate sizes. It permits ties in distance, independent of how voters order tied sites. It makes no prediction about the distances in a particular election.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
