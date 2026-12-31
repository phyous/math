# How fast can a machine take a step without ringing afterward?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shaping) · [Full paper](../../docs/papers/shaping.pdf) · [Source](../../studies/shaping/paper.md) · [Lean](../../formal/Shaping.lean)

**37 · Vibration control** · Research draft awaiting independent review

If a platform shakes after a move, a second well-timed push can cancel the vibration from the first. We asked how quickly a controller could cancel several different vibrations at once, including small errors in their predicted frequencies.

## What we found

We found the fastest way to split a command into smaller delayed copies for a family of vibration patterns. For four harmonics, nine copies cancel all four vibrations and their first-order sensitivity to frequency errors.

## Why it matters

The four-mode command adds 23.2% less delay than combining the four individual filters in sequence. The proof rules out any faster choice of nonnegative delays and weights in that model.

## Connection to the release

Independent. The proof uses residues, trigonometric moments and polynomial factorization.

## Proof and calculations

A nonnegative test function vanishes only at selected times. Every shortest solution must place its pushes there. A polynomial then fixes every weight, and a negative weight tells us the proposed shortest duration cannot work.

For four harmonics the optimal command takes 1.6 fundamental periods, compared with 2.083 for four filters in series. A second numerical integration checks 72 values and the sign rule passes 810 progression cases.

[Read the argument](../../studies/shaping/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the four-harmonic polynomial, both cancellation moments, uniqueness from the folded equations and a positivity identity. The lower bound for continuous delays uses a contour integral in the paper.

* [Shaping.lean](../../formal/Shaping.lean) — `factor`, `cancel`, `unique`, `cut`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The result assumes linear motion and modes paired around a common frequency center, with matching decay rates within each pair. The gain is in command delay. A physical machine could have other speed limits.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
