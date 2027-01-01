# How often can the same distance occur in the plane?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#richcircles) · [Full paper](../../docs/papers/richcircles.pdf) · [Source](../../studies/richcircles/paper.md) · [Lean](../../formal/Richcircles.lean)

**133 · Discrete geometry · Minor · 9/20** · Research draft awaiting independent review

We also bound how many incidences can lie on circles through at least k points. For m circles and n points with m = n^(3/2), a different choice of partition size quadruples the saving compared with inserting the same constant in the earlier formula.

## What we found

Among n points the count of pairs exactly one unit apart grows at most as a constant times n raised to the power 4/3 minus 10⁻³⁰. The saving in the exponent is a million times the one claimed in a December 30 manuscript, though it remains tiny.

[Solymosi, Rich unit circles and planar unit distances, Theorem 1.2 and Corollaries 1.3 and 12.3](https://arxiv.org/abs/2612.46499v1)

**Written proof · Partial check**

Exact polynomial tests support the incidence proof. The very small exponent change relies on asymptotic estimates at extremely large scales.

## Why it matters

A 2026 breakthrough showed that the classical exponent 4/3 could be reduced. Turning that discovery into stronger numerical powers tests where the proof still loses most of its strength.

**Potential impact 9/20** · Research 2/4 · Practice 0/4 · Advance 2/4 · Reach 1/4

This sharpens a recent claimed exponent saving on unit distances. The saving is still only one part in ten to the thirtieth, far from the proposed target. The work has no demonstrated finite-size gain.

The proof advances an explicit asymptotic exponent on a central open problem and makes no practical small-instance prediction.

## Connection to the release

Spectral filtering bounds the cost of remembering neighboring points. Spherical harmonics and ordered radii detect disagreement. A signed determinant turns local error bounds into a global contradiction by the product formula.

## Proof and calculations

A compressed description of the neighbors of each circle forces many two-step paths with controlled endpoint differences. Their rotations would produce a table whose determinant is too small simultaneously at all absolute values of a number field.

Exact arithmetic verifies all six spherical polynomials, 334 periodic breakpoints, 63 gap inequalities and the parameter budgets. Auxiliary tests include 90 graph risks, 15,354 clipping examples and two exact 36-row changes of basis.

[Read the argument](../../studies/richcircles/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Twelve declarations verify scalar filter, clipping, ordered-sample, paired-cut, adjacent-power and interval-selection lemmas over integers or after clearing denominators. The main theorem is not formalized.

* [Richcircles.lean](../../formal/Richcircles.lean) — `complete_square`, `spectral`, `incident`, `location`, `average`, `periodic`, `factor`, `ordered_draw`, `adjacent`, `unbalanced`, `paired`, `actual_bin`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These are asymptotic exponent gains. The threshold for the rich-circle estimate is enormous. The method remains far from the earlier manuscript’s target of 5/4.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
