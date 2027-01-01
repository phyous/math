# What do we lose by counting only head-to-head votes?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ballotgap) · [Full paper](../../docs/papers/ballotgap.pdf) · [Source](../../studies/ballotgap/paper.md) · [Lean](../../formal/Ballotgap.lean)

**124 · Voting and optimization · Minor · 1/5** · Research draft awaiting independent review

A polynomial-time rule has a strict advantage for every fixed percentile above about 61.8034% and below two thirds. The improvement holds uniformly as the number of sites and voters grows.

## What we found

For travel at the 66th percentile, a lottery using complete ballots can guarantee less than 3.994 times the best possible distance. Any rule using only head-to-head counts faces a worst-case factor of at least four.

[Source comparison · voting rules](https://arxiv.org/abs/2612.20914)

## Why it matters

Two elections can agree on every pairwise count but differ in which voters support several comparisons at once. A site selection rule can use that extra information to improve its guarantee.

**Impact 1/5.** The lottery improvement is strict but small and depends on an unusual travel percentile and a large set of candidates.

The separation is strict but numerically small. The comparison uses an unusual percentile and a large candidate set.

## Connection to the release

Linear programming turns the voting problem into a weighted directed graph. A triangle count and the nonnegativity of variance constrain how often one voter can witness several eliminations.

## Proof and calculations

An extra lottery lets a random voter choose among surviving sites. A game close to the old bound would force frequent directed triangles, making the required overlaps of voter groups impossible.

An exact solver checked 4,427 games and 264,541 choices of rival and nearby voters. The triangle estimate passed 118,098 weighted graphs. The pairwise lower examples were reconstructed at 9, 27 and 81 sites.

[Read the argument](../../studies/ballotgap/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks four inequalities for weighted arcs, missing triangles, the second moment and the final positive gap. The graph construction, ballot arguments and game interpretation remain written proofs.

* [Ballotgap.lean](../../formal/Ballotgap.lean) — `unclosedArcs`, `missingTriangles`, `secondMoment`, `uniformGap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The exact optimum is open. The guarantee concerns the expected percentile distance of the winning site in a common metric. It makes no prediction about a typical election.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
