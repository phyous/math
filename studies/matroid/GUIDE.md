# How much can one practice draw tell an online selector?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#matroid) · [Full paper](../../docs/papers/matroid.pdf) · [Source](../../studies/matroid/paper.md) · [Lean](../../formal/Matroid.lean)

**57 · Online selection · Significant · 14/20** · Research draft awaiting independent review

Several explanations of a random sample can be indistinguishable. Counting only how they differ on the bits that reveal information makes the guarantee stronger. A second estimate adds hypothetical observations to bound the cost of missed items.

## What we found

With one practice draw per option, a selector can guarantee at least 1/17,970 of the expected value obtained with full hindsight. This raises the previous guarantee by 15.02 percent, even when the arrival order can depend on every draw and every random bit.

[Priyam Awasthi, previous one-sample proof and 1/20669 certificate](https://github.com/priyam-awasthi/matroid-prophet-20669/tree/024ab44d5bf6503bb16478b0b13a23ef60d17880/Submission/Sampled)

## Why it matters

An online selector may have to choose links before knowing which other links will arrive. The method handles any matroid constraint, including a rule against forming cycles.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

A way to count only distinguishable hypotheses raises a universal one-sample guarantee by 15.02%. The guarantee remains small and makes no promise about policy runtime.

The guarantee improves for every finite matroid in the single-sample benchmark while keeping the same number of practice draws and random bits.

## Connection to the release

The calculation combines an elementary comparison of probability distributions with matroid rank, relative entropy and a count of distinct subsets.

## Proof and calculations

The proof compares two binary experiments, counts the surviving patterns, treats tiny groups separately and bounds an expectation by increasing an auxiliary sampling probability.

Integer tests check all 65,536 four-bit families. The overload test enumerates 98,610 mask enlargements. A separate rational calculation verifies the new fraction.

[Read the argument](../../studies/matroid/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

The standalone proof covers the projection inequality for arbitrary binary codebooks. A separate pinned Lean 4.34.1 package proves the full one-sample theorem with 53n + 27 fair bits.

* [Matroid.lean](../../formal/Matroid.lean) — `one`, `boundTotal`, `projection`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The values must be independent and nonnegative. The fraction is a worst-case guarantee, remains small and gives no bound on computation time.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
