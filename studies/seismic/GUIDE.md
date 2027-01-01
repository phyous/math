# What if an earthquake is included in its own warning sign?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#seismic) · [Full paper](../../docs/papers/seismic.pdf) · [Source](../../studies/seismic/paper.md) · [Lean](../../formal/Seismic.lean)

**07 · Statistical seismology · Significant · 14/20** · Research draft awaiting independent review

With only earlier events, the rule flagged about 66 of 80. We found a separate association in Indonesia and a way to correct a bias in how scores are compared when large events restart the count.

## What we found

An apparent warning sign flagged nearly 79 of the 80 largest earthquakes across four regions when we included each earthquake in its own score. Shuffling the earthquakes and recalculating the scores gave almost the same result.

[Event windows · Sarkar and Biswas](https://arxiv.org/abs/2601.08356v3)

[Large earthquakes follow highly unequal ones · Sarkar and Biswas](https://arxiv.org/abs/2601.08356v3)

**Reanalysis · Data replay**

The reset program includes the current event in its output row. The replay tests both alignments. We cannot tell which transformations produced the published figures.

## Why it matters

To test a possible warning sign, we need to know what was observable before each earthquake. Even a single row of overlap can make a signal look convincing on randomly ordered data.

**Potential impact 14/20** · Research 3/4 · Practice 3/4 · Advance 3/4 · Reach 2/4

A row alignment changes the mean score from 0.529 to 0.822 in four regions. Reshuffling and recomputing the scores exposes the timing effect. The audit offers a concrete check for forecast tests and leaves the original figure pipeline unresolved.

Shows how near-perfect coverage of extreme events can arise without time information and derives an exact correction for comparisons within reset cycles.

## Connection to the release

Lorenz curves describe concentrated energy release. A symmetry of the event lists between resets gives an exact baseline for a common test of rank discrimination.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Add the current event to an ordered energy list. Then exchange whole stretches of earlier events to find the average ranking score under random ordering.

Replays both alignments on 87,986 earthquakes in eight regions, simulates independent magnitudes, shuffles and recomputes the scores, and checks all 5,040 orderings of seven marks.

[Read the argument](../../studies/seismic/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks how a large new energy changes the Gini index, the seven-event transition, and the counting bounds for comparisons grouped by exchange of histories. The chronology argument and the catalog analysis are outside Lean.

* [Seismic.lean](../../formal/Seismic.lean) — `giniChange`, `increasing`, `jointLimit`, `separated`, `comparison`, `neutral`, `sharp`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The public reset program reports scores that include the current event. We could not establish which processing produced the published figures. This study gives no operational earthquake warning.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
