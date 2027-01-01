# How few results can prove a team lost?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#verdict) · [Full paper](../../docs/papers/verdict.pdf) · [Source](../../studies/verdict/paper.md) · [Lean](../../formal/Verdict.lean)

**127 · Computational social choice · Minor · 11/20** · Research draft awaiting independent review

If a contender finished at or above the average, a shortest proof can always use a single rival or the average of all rivals except one. A scan of the table decides which wins. Below the mean it is enough to reveal just over half the contender’s games as losses.

## What we found

In a five-team league, proving that one particular rival finished ahead can require 401 results. A group of three can prove the loss with 301, and we can tell when that is the shortest possible proof.

[Source question · disclosure costs](https://arxiv.org/abs/2608.23446)

**Written proof · Examples only**

Small tournaments check the algorithm. The proof uses the common number of decisive games per pair. The corresponding one-game Copeland case follows as a corollary.

## Why it matters

A league or voting system can justify a loss with the fewest possible disclosures even when different rivals might finish ahead in different completions.

**Potential impact 11/20** · Research 2/4 · Practice 2/4 · Advance 3/4 · Reach 1/4

An exact formula resolves a minimum-disclosure question for uniform tournaments. The working assumptions exclude ties within games, partial seasons and unequal schedules. Real disclosure costs remain untested.

The best certificate depends on how results are recorded. This count is specific to equal schedules and individually disclosable binary results.

## Connection to the release

Hall’s marriage theorem describes when every undisclosed game can be assigned without forcing a rival ahead. A counting inequality then reduces exponentially many potential groups to a linear list.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

The cut criterion reduces a loss to a group score. Accounting exactly for the results that both hurt the loser and help this group rules out the need to search intermediate group sizes.

An exhaustive check examined 1,424,798 partial tables across 1,336 losses, including secondary disclosure costs. Larger samples compared the formula with a search over all rival groups.

[Read the argument](../../studies/verdict/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks how overlapping results enter the count, the replacement of a coalition by one rival, the formula when one rival is excluded and a restriction on omitted defeats. The matching argument and algorithm remain written proofs.

* [Verdict.lean](../../formal/Verdict.lean) — `countOverlap`, `replaceByOne`, `complement`, `omittedLoss`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Each pair plays the same number of games, with one winner per game. Unreported results are free to vary independently. Revealing complete ranked ballots is a different problem.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
