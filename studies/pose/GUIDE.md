# How many distances tell a robot where it is and which way it faces?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pose) · [Full paper](../../docs/papers/pose.pdf) · [Source](../../studies/pose/paper.md) · [Lean](../../formal/Pose.lean)

**64 · Robotics · Significant · 14/20** · Research draft awaiting independent review

Each tag measures its distance to one fixed point. A circle on both sides would make two opposite turns look alike when the centers line up. Stretch just the anchors into an ellipse and five readings separate the turns, even away from the center. Engineers who build moving platforms on legs already know that extra legs make bad poses rarer, so it is no surprise that a typical set of five fails somewhere and a typical set of six does not. What we add is that every set of four fails and that this special set of five never does.

## What we found

For a robot moving in a plane, four fixed pairs of tags and anchors always leave some poses ambiguous. Five distances can determine position and heading everywhere. Our layout pairs tags on a circle with anchors on an ellipse.

**Written proof · Partial check**

The replay tests a redundant design and a few exact poses. The proof of impossibility with four readings also needs the geometric dimension argument and a degeneracy analysis.

## Why it matters

A robot could take nine measurements and recover its position and heading even if two readings are completely wrong. We proved no fixed layout can give that guarantee with fewer readings.

**Potential impact 14/20** · Research 3/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

Five well-placed distances recover every planar position and heading. Every layout with four misses some. The matching design and impossibility proof settle the measurement count for perfectly calibrated equipment.



## Connection to the release

Independent. The proof uses planar geometry, elementary linear algebra and trigonometric interpolation.

## Proof and calculations

The squared distances follow a trigonometric curve with five coefficients. They give the heading first and the position next. A collision argument in seven coordinates rules out every four-reading alternative. Counting common readings gives the exact fault allowance.

All 126 ways of keeping five of nine pairs recover three test poses exactly. The replay also recovers a pose for all 36 ways of placing two wrong readings. With eight pairs it builds an ambiguity.

[Read the argument](../../studies/pose/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the polynomial identity for pairs of poses, the circle and ellipse formula, and a four-reading ambiguity. The universal lower bound also uses dimension and continuity arguments in the paper.

* [Pose.lean](../../formal/Pose.lean) — `secant`, `harmonics`, `four`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This counts distance readings in an ideal flat room. Exact recovery assumes precise geometry and exact good readings. We bound noise effects for the complete regular layout. Calibration errors can invalidate the guarantee over an unlimited area.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
