# How can 1,024 sensors all miss the same thing?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#echo) · [Full paper](../../docs/papers/echo.pdf) · [Source](../../studies/echo/paper/paper.tex) · [Lean](../../formal/Echo.lean)

**201 · Wave sensing · Minor · 4/20** · Research draft awaiting independent review

We built a model where 1,024 different wave patterns all give the same reading at 1,024 separate spots. Mix the waves together and the sensors still agree. We found a way to tell the patterns apart by comparing readings just to either side of each spot.

**Conditional extension · Exact certificate**

The transform is tested on a constructed family of waves at symmetric sites. Identification with the full eigenspace requires another assumption. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

A sensor algorithm can be tested on a case where the symmetry and the correct answer are known in detail.

**Potential impact 4/20** · Research 1/4 · Practice 1/4 · Advance 1/4 · Reach 0/4

Paired readings separate 1,024 modes with condition number near 1.016 in an engineered symmetry test. Standard transforms suffice and even full eigenspace coverage is conditional.

This deliberately symmetric surface gives a conditioning benchmark for a known subspace. The claim that this exhausts the eigenspace is conditional on an Artin correspondence with matching conductor.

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

Engineered symmetry on one surface. The calculations concern a known family. Identifying it with the entire eigenspace requires a conductor-matched Artin correspondence.

Independent review of the argument, evidence and priority is pending.
