# How much more heat can a rod pass in one direction than the other?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#diode) · [Full paper](../../docs/papers/diode.pdf) · [Source](../../studies/diode/paper.md) · [Lean](../../formal/Diode.lean)

**43 · Heat transfer** · Research draft awaiting independent review

Turn a layered rod around between a hot wall and a cold one. Each layer now operates at a different temperature. We designed four ideal materials that all conduct poorly in one orientation, giving more than 21 times as much heat flow in the other.

## What we found

If every material’s ability to conduct heat changes linearly with temperature, a layered rod passes at most three times as much heat one way as the other. With U-shaped curves, the best ratio grows like the square of the number of materials.

## Why it matters

The design tells researchers where each material’s conductivity should reach its minimum. It also shows why repeating the same layers cannot indefinitely increase the effect.

## Connection to the release

Independent. We use Fourier’s heat law, polynomial interpolation and integral inequalities.

## Proof and calculations

Assign each material the temperature ranges it experiences, even when it appears in several layers. A lower bound on the area under each conductivity curve limits the ratio. An explicit family of curves gives the matching growth rate.

The four-layer ratio lies between 21.402 and 21.403. All 23 different orders of the same layers give less than 8.339 in the designated direction. The paper supplies bounds for other numbers of materials.

[Read the argument](../../studies/diode/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the forward integral bound for arbitrary ordered rational partitions in the quadratic design, its reverse formula and a cubic inequality. The general degree theorem is on paper.

* [Diode.lean](../../formal/Diode.lean) — `square`, `forwardTail`, `forward`, `reverse`, `cubic`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An ideal one-dimensional model with perfect contacts. The designed materials need increasingly low conductivity minima. No physical performance has been measured.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
