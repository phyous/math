# How much does one sample tell an online selector?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#matroid) · [Full paper](../../docs/papers/matroid.pdf) · [Source](../../studies/matroid/paper.md) · [Lean](../../formal/Matroid.lean)

**19 · Online selection · Significant · 14/20** · Research draft awaiting independent review

Imagine testing a random share of the options in a group. How many independent choices do the tests reveal, and how much would one extra test help? Twelve successive estimates trade these quantities against each other as the share grows. These tests are part of the proof and consume no extra samples.

## What we found

With one practice draw per option, an online selector can guarantee at least 1/2,445 of the expected value available in hindsight under any matroid constraint. The guarantee rises by 20.19% even when the arrival order can depend on every draw and every random bit.

[skudo492, rank comparison and prior certificate](https://github.com/skudo492/matroid-prophet-rank/tree/8419ec81c938336eda4dc56df235e347ebc54617)

**Written proof · Exact certificate**

The external Lean package proves the full guarantee. Two rational calculations replay its bounds. The local Lean companion checks mesh algebra and comparisons.

## Why it matters

Consider a network designer who must accept or reject each offered link immediately and cannot form a cycle. One example of the value of each link must stand in for its unknown distribution.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Charging for the sample labels missing from an adaptive basis lets a rank estimate improve across twelve intervals. The guarantee rises by 20.19% over the previous full certificate for all finite matroids. It remains small, with no claim of efficient implementation.

Raises the certified fraction for all finite matroids by over 20% in the single-sample model with an informed adversary. A transferable estimate improves the conversion of rank increments to total rank. No runtime or operational gain has been measured.

## Connection to the release

The proof combines two recent ways to measure how much information a sample carries. One tracks independent choices and the other counts which explanations of the sample can be distinguished.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Every possible set chosen to span the tested options must avoid the initial density sample. Charging for that absence tightens the probability estimate. Comparing successive test rates then gives a stronger bound on the number of independent choices.

Separate calculations check all 768 updates and replay the previous public fraction. All 406 labeled five-element matroids pass 6,090 local growth checks. Increasing the local charge by 0.1% breaks 479 of them.

[Read the argument](../../studies/matroid/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

The pinned Lean 4.34.1 source proves the full theorem, including the sample model and 53n + 27 fair bits. The short companion proves the mesh identity, one propagation inequality and the final rational comparisons.

* [Matroid.lean](../../formal/Matroid.lean) — `mesh`, `propagate`, `fraction`, `gain`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Values must be independent and nonnegative. The guarantee compares expectations, remains small and makes no promise about computation time or any particular outcome.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
