# Which moving lights deserve a second look?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#roman) · [Full paper](../../docs/papers/roman.pdf) · [Source](../../studies/roman/paper/paper.tex) · [Lean](../../formal/Roman.lean)

**19 · Observational astronomy** · Research draft awaiting independent review

Nine moving points of light had no convincing match to a known orbit in our search. In all 98 exposures we checked, the light moved in the predicted direction. We also examined 25 other tracks from a second time window, pairs of stars, changes in brightness and galaxy shapes.

## Why it matters

Observers can prioritize the next images needed to establish an orbit or identify a known object.

## Connection to the release

These are observations and catalogue comparisons. No theorem from the release enters the analysis.

## Evidence

The report collects the original position tests, detector readouts, short-arc fits, changing stars and cluster signals. The full image archive is linked separately.

Thirty-five of 36 shifted controls recovered no tracks. We also checked positions when whole visits were removed and looked for motion during each exposure. Two of the final selection rules were chosen after inspecting the data.

[Read the argument](../../studies/roman/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Recomputes the nine-object shortlist and two detector counts from compact copies of the published tables. It cannot establish a new object or an orbit.

* [Roman.lean](../../formal/Roman.lean) — `shortlist`, `readouts`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An unmatched track might belong to a known object with an uncertain orbit. These are follow-up candidates. None of the tests establishes discovery priority.

Independent review of the argument, evidence and priority is pending.

[Original explainer](https://phyous.github.io/roman-1400/) · [Source snapshot](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6)
