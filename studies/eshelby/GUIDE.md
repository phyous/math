# When does uniform strain force an inclusion to be an ellipsoid?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#eshelby) · [Full paper](../../docs/papers/eshelby.pdf) · [Source](../../studies/eshelby/paper.md) · [Lean](../../formal/Eshelby.lean)

**85 · Elasticity and geometric analysis · Significant · 13/20** · Research draft awaiting independent review

After rescaling to equal spread in all directions, the mismatch in any one direction is less than three times the average for a nonellipsoid. This prevents a small set of directions from hiding a different shape.

## What we found

For every orientation and every measured set of second moments, explicit new loading ranges force an ellipsoid. If the spread along the load is twice the common transverse spread and the axes align, the upper range starts at 0.673593 or earlier, compared with the general cutoff of 1.

[The strong Eshelby conjecture for inclusions that do not rotate · Mortazavi](https://arxiv.org/abs/2612.48237v1)

**Written proof · Partial check**

Interval calculations certify selected load boundaries. The general implication follows by an inequality involving the measured moments. It leaves an intermediate range unresolved.

## Why it matters

An embedded region that wants to change shape strains the surrounding solid. Knowing when a uniform internal response determines the region’s shape is a long-standing problem in elasticity.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Moment-dependent load ranges sharpen the ellipsoid test in every orientation, with a cutoff at most 0.674 in one aligned example. Intermediate loads and attainability remain open.

A difficult inverse problem now has explicit sufficient tests that require only the load and the inclusion’s second moments, with no prior estimate of its closeness to an ellipsoid.

## Connection to the release

A bound on the concentration of a directional distribution turns a geometric identity into explicit limits on the elastic loading. A scalar field error also bounds the volume difference from an ellipsoid.

## Proof and calculations

Project the body onto a plane and compare lengths of parallel sections with those of a ball at adjusted density. A second comparison with an equal-volume ball bounds the average over all directions. Together they control the exceptional loads.

Rational interval calculations enclose the optimized load boundaries at eight axial ratios. Direct volume and directional integrations agree for four boxes.

[Read the argument](../../studies/eshelby/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the rank inequality, cubic tangent bound, angular concentration, threshold comparison, orientation estimate and cubic tests in ordered rings.

* [Eshelby.lean](../../formal/Eshelby.lean) — `rankLoss`, `columnTangent`, `concentration`, `filledCap`, `tiltBalance`, `tails`, `cubicInterior`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A range of intermediate loads remains open. The table optimizes a necessary angular condition, and does not establish that any other shape actually achieves its bounds.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
