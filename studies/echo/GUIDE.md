# How can 1,024 sensors all miss the same thing?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#echo) · [Full paper](../../docs/papers/echo.pdf) · [Source](../../studies/echo/paper/paper.tex) · [Lean](../../formal/Echo.lean)

**01 · Wave sensing** · Research draft awaiting independent review

We built a model where 1,024 different wave patterns all give the same reading at 1,024 separate spots. Mix the waves together and the sensors still agree. We found a way to tell the patterns apart by comparing readings just to either side of each spot.

[Where the release enters](https://github.com/phyous/math/blob/main/studies/source/APPLICATIONS.md#echo)

## Why it matters

Engineers can use this test case to catch a sensor layout that loses information even when every sensor works.

## Connection to the release

The proposed link between waves and number theory would let us rule out any extra pattern at that frequency. The test on the 1,024 known patterns stands on its own.

**[The eigenvalue ¼ correspondence](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648)**

We need the statement relating certain waves to finite representations, including the conductor condition. That would let us classify the patterns that could be missing from the sensor test.

[Full source map](../source/APPLICATIONS.md#echo) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The recovery argument and the conditional completeness test appear in the last three sections.

We verified over a million site and wave combinations. With noise set to 1% of one wave’s center reading, diagonal reconstruction gave 1.66% root mean square error. Using different directions at different sites could make it much worse.

[Read the argument](../../studies/echo/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves orthogonality of the ideal sign patterns for any number of coordinates and checks the numerical error allowance. The wave model and its spectral classification require the paper.

* [Echo.lean](../../formal/Echo.lean) — `orthogonal`, `ten`, `margin`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a special mathematical surface. The sensors measure signed wave amplitude and share a precise local orientation. Using both readings costs twice as many measurements as reading each center once.

Independent review of the argument, evidence and priority is pending.
