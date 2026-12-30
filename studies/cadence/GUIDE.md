# When should a telescope take three pictures?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#cadence) · [Full paper](../../docs/papers/cadence.pdf) · [Source](../../studies/cadence/paper/paper.tex) · [Lean](../../formal/Cadence.lean)

**03 · Exoplanet surveys** · Research draft awaiting independent review

A planet can pass in front of its star between photos, day after day. We found that if you have to reuse the same three times every day, leaving gaps of 4, 8 and 12 hours can beat spacing them evenly. In a long survey with very short transits, it ties for the best possible schedule in our model.

## Why it matters

Uneven visits can catch planets that keep passing between photos. In a simulated year, varying the times each day worked even better.

## Connection to the release

The schedule stands on its own. A separate comparison between two repeating plans gives a proposed way to express a generalized Riemann hypothesis.

**[Riemann hypotheses for even Dirichlet characters](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The number-theory test compares two visits every five days and then generalizes to other repeating schedules. It uses a fixed distribution of planet frequencies. The three-visit schedule and the catalogue comparison are separate calculations.

[Full source map](../source/APPLICATIONS.md#cadence) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The main text derives the scheduling limit. The final section tests how catalogue uncertainties change the ranking.

Most planets tied. The uneven plan helped 75 and hurt 124. Removing the nine biggest gains erased the average improvement. Changing the period and duration inputs within their reported error ranges for just 33 planets also flipped the result. We proved 32 changes cannot do that under the same assumptions.

[Read the argument](../../studies/cadence/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Computes the exact limiting coefficients for the two schedules from a stated finite average, checks every triple on a four-hour grid and proves the gap identity. The long-survey limit and catalogue tests are separate.

* [Cadence.lean](../../formal/Cadence.lean) — `schedules`, `grid`, `gapIdentity`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We simulated instantaneous visits, ideal visibility and random starting phases using NASA Exoplanet Archive data. The error test deliberately picks the unluckiest combination for each planet. It measures sensitivity. Actual detections also depend on weather, visibility and signal strength.

Independent review of the argument, evidence and priority is pending.
