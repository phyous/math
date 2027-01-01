# Can perfect symmetry hide a star pattern?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#triangle) · [Full paper](../../docs/papers/triangle.pdf) · [Source](../../studies/triangle/paper.md) · [Lean](../../formal/Triangle.lean)

**64 · Optical interferometry · Significant · 14/20** · Research draft awaiting independent review

Imagine placing three telescopes at the corners of an equilateral triangle, then changing its size and turning it every which way. We built two arrangements of eight bright spots that always give that triangle the very same readings. With exact measurements over a continuous range of sizes and angles, breaking the symmetry removes this ambiguity. For most shapes this follows from expansions like those of Lachaume (2003) and of Faraji and Broderick (2026). We settle every shape, including the ones where such expansions lose terms.

## What we found

Two patterns of eight bright spots look the same to every equilateral telescope triangle. Any other shape, used over a range of sizes and angles, can ideally tell compact images apart up to a shift or a half-turn. For most shapes that follows from known expansions.

**Written proof · Exact certificate**

The two finite images give an exact obstruction for equilateral measurements. Uniqueness for other shapes needs a separate proof using a continuum of scales.

## Why it matters

An array can measure many directions while retaining a blind spot from symmetry. We give a specific pair of test images that one unequal triangle distinguishes.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Exactly equilateral triangles lose universal image uniqueness, even with full triple products. The explicit indistinguishable skies guide geometry tests while the recovery theorem assumes continuous exact coverage.



## Connection to the release

Independent of the math release. The argument tracks zeros of Fourier transforms under rotation and scaling.

## Proof and calculations

We give two proofs. One follows the zeros in a family of cross sections through the image’s Fourier transform, with an extra step for two equally long sides. The other is much shorter. It takes the logarithm of a related transform and shows that it can only differ by a shift.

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
