# Can dust in our galaxy look exactly like light from the early universe?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#dustscreen) · [Full paper](../../docs/papers/dustscreen.pdf) · [Source](../../studies/dustscreen/paper.md) · [Lean](../../formal/Dustscreen.lean)

**192 · Cosmic microwave background · Minor · 9/20** · Research draft awaiting independent review

Dust grains emit polarized light. Light from different clouds can cancel at one frequency and add up at another. In the worst case their sum looks exactly like the same polarization from the early universe in every measured band.

## What we found

Four dust clouds in our model can imitate the same tiny signal from the early universe at four microwave frequencies. With the dust limit we chose, they can hide about 7.665 nanokelvin even if we know their total brightness.

[Zhang and Cui · dust ambiguity](https://github.com/DelicateNorman/cmb-dust-ambiguity/blob/6cecdb4bce74e2cfb8988e6237192c0d30ff92ab/proof.md)

**Written proof · Exact certificate**

Bounds cover the specified frequency and error cases. The degeneracy uses a prescribed class of synthetic dust clouds.

## Why it matters

An extra frequency can help less than expected. In this test, adding 270 GHz reduces the ideal uncertainty to 2.722 nanokelvin, but barely helps at all with a 5 nanokelvin error allowance per channel.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

A fifth band cuts a known dust ambiguity from 7.665 to at most 2.722 nanokelvin ideally, yet adds almost no guarantee at 5 nanokelvin error. This is a specified adversarial foreground budget.

Zhang and Cui gave the finite-channel ambiguity and the dual bound. This calculation supplies tight numerical enclosures for specified microwave bands with a varying emissivity index.

## Connection to the release

Zhang and Cui developed the ambiguity and bound. This benchmark lets temperature and emissivity vary together.

## Proof and calculations

We construct two signals that give the same readings, even with the same total dust brightness. A weighted combination of the readings shows no larger error is necessary. The two bounds meet to within half a thousandth of a nanokelvin.

The replay checks nine combinations of channel sets and error limits. It bounds the whole allowed range of dust temperatures and spectra. With a 5 nanokelvin allowance the guaranteed gain from adding 270 GHz is under 0.0005 nanokelvin.

[Read the argument](../../studies/dustscreen/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the indistinguishable pair, weight normalization and curvature constants. The continuous bounds use a separate Python interval calculation.

* [Dustscreen.lean](../../formal/Dustscreen.lean) — `hidden`, `ambiguous`, `unitGain`, `curvature`, `linearBound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A stress test using nominal frequencies, a specified range of dust properties and no other foregrounds. It measures a worst case and does not estimate contamination in an actual sky map.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
