# When should a telescope take three pictures?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#cadence) · [Full paper](../../docs/papers/cadence.pdf) · [Source](../../studies/cadence/paper/paper.tex) · [Lean](../../formal/Cadence.lean)

**165 · Exoplanet surveys · Minor · 9/20** · Research draft awaiting independent review

A daily schedule can pass over the same brief transit again and again. In a simulation, the uneven schedule missed 0.7996% on average, compared with 0.9124% for even spacing and 0.3100% with visits randomized within eight-hour blocks.

[Zhang and Cui · Eq. 3](https://github.com/DelicateNorman/three-window-escape/blob/a93a2e64252e4ce3324f5e05d9590cb5e62a6e59/proof.pdf)

**Equivalence · Model simulation**

The schedule comparison simulates a fixed planet catalogue. The number-theory equivalence concerns a separate limiting question. Changing a few systems can reverse the mean gain. The score covers the reduction. It gives no credit for resolving the open statements.

## Why it matters

With a fixed schedule, the best possible leading coefficient is 7/24. Random times are outside that restriction and can avoid repeated misses.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

The sharp endpoint classifies optimal fixed triples within a known miss formula. A 3,477-planet simulation favors random blocks over those triples, and small input changes can reverse the fixed-schedule comparison.

Zhang and Cui had the limiting formula, the gap-excess calculation and the evenly spaced value first. Soga studied the moving-window optimum. The contribution retained here is the lower endpoint for triples that stay fixed and exactly which triples attain it.

## Connection to the release

The schedule stands on its own. A separate comparison between two repeating plans gives a proposed way to express a generalized Riemann hypothesis.

**[Riemann hypotheses for even Dirichlet characters](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The number-theory test compares two visits every five days and then generalizes to other repeating schedules. It uses a fixed distribution of planet frequencies. The three-visit schedule and the catalogue comparison are separate calculations.

[Full source map](../source/APPLICATIONS.md#cadence) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The proof evaluates the earlier gap formula over fixed schedules. To attain the minimum, two visits must be half a day apart and the third must meet an arithmetic condition.

Most planets tied. The uneven plan helped 75 and hurt 124. Removing the nine biggest gains erased the average improvement. Changing the period and duration inputs within their reported error ranges for just 33 planets also flipped the result. We proved 32 changes cannot do that under the same assumptions.

[Read the argument](../../studies/cadence/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Computes the exact limiting coefficients for the two schedules from a stated finite average, checks every triple on a four-hour grid and proves the gap identity. The long-survey limit and catalogue tests are separate.

* [Cadence.lean](../../formal/Cadence.lean) — `schedules`, `grid`, `gapIdentity`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We simulated instantaneous visits, ideal visibility and random starting phases using NASA Exoplanet Archive data. The error test deliberately picks the unluckiest combination for each planet. It measures sensitivity. Actual detections also depend on weather, visibility and signal strength.

Independent review of the argument, evidence and priority is pending.
