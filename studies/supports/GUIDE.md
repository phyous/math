# How far off center can a load sit if two supports fail?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#supports) · [Full paper](../../docs/papers/supports.pdf) · [Source](../../studies/supports/paper.md) · [Lean](../../formal/Supports.lean)

**189 · Mechanical design · Minor · 9/20** · Research draft awaiting independent review

To hold a load off center, the supports on that side have to push harder. Once those hit their limits, moving the load another inch can make balance impossible. We can now work out the safe region for every pair of missing supports at once.

## What we found

Eight evenly spaced supports can hold a load 35.35% of the way from center to rim even if any two fail. That’s optimal if each can carry half the load. With five degrees of placement error, the guarantee drops to about 28%.

**Written proof · Examples only**

Force combinations check specified regular layouts. The sharp upper bound needs an averaging argument and assumes forces can be reassigned after failure.

## Why it matters

The calculation gives a tolerance for misplacing the supports in this ideal load-sharing model. It assumes their forces can be adjusted after a failure.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

For eight supports the optimum survives two failures with a load 35.35% of the way to the rim. This gives a design tolerance by a short averaging argument, assuming forces can be redistributed after a failure.

Equal spacing is uniquely optimal for movable vertical supports with a half-load cap and a positive guaranteed radius. The formula is a short consequence of averaging for this ideal static model.

## Connection to the release

Independent of the proposed math release. We use convex geometry and trigonometry.

## Proof and calculations

We look in every direction and work out which failures hurt most. Averaging the resulting constraints gives a sharp upper bound and a penalty for uneven spacing.

A separate calculation builds the possible force combinations for each failure set. It checks exact distances on a hexagon, two different limiting directions for sixteen supports and an error test on 128 uneven layouts.

[Read the argument](../../studies/supports/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks projection bounds for any rational list with reciprocal integer force caps and an algebraic identity for the eight-contact example. The placement theorems use written proofs.

* [Supports.lean](../../formal/Supports.lean) — `front`, `back`, `cap`, `octagon`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A rigid circular platform with independently adjustable vertical forces in static balance. The general formula for other force limits requires a density condition.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
