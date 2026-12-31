# Can perfect symmetry hide a star pattern?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#triangle) · [Full paper](../../docs/papers/triangle.pdf) · [Source](../../studies/triangle/paper.md) · [Lean](../../formal/Triangle.lean)

**23 · Optical interferometry** · Research draft awaiting independent review

Imagine placing three telescopes at the corners of an equilateral triangle, then changing its size and turning it every which way. We built two arrangements of eight bright spots that always give that triangle the very same readings. With exact measurements over a continuous range of sizes and angles, breaking the symmetry removes this ambiguity.

## What we found

Two different patterns of eight bright spots give the same readings to every equilateral telescope triangle. In the ideal model, any other shape can distinguish all compact images up to a shift or a half-turn.

## Why it matters

An array can measure many directions while retaining a blind spot from symmetry. We give a specific pair of test images that one unequal triangle distinguishes.

## Connection to the release

Independent of the math release. The argument tracks zeros of Fourier transforms under rotation and scaling.

## Proof and calculations

The proof follows the zeros in a family of cross sections through the image’s Fourier transform. An extra step treats the tricky case of two equally long sides.

We compared every pair and triple of points in the two images, including 512 ordered triples per image. With one unequal triangle the real parts of the signals differ by exactly 5/162.

[Read the argument](../../studies/triangle/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the bounded rotation sequence obstruction, the equilateral product identity and exact separation of the example on an unequal triangle. The complex analysis of image recovery is on paper.

* [Triangle.lean](../../formal/Triangle.lean) — `rotationObstruction`, `cycleProduct`, `unequalTriangle`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Requires exact pair and triple intensity correlations, a fixed compact image and continuous scale and angle coverage. No finite observing run is guaranteed to recover an image.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
