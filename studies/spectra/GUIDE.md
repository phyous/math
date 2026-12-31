# Which three lines in a quasar spectrum matter most?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#spectra) · [Full paper](../../docs/papers/spectra.pdf) · [Source](../../studies/spectra/paper.md) · [Lean](../../formal/Spectra.lean)

**46 · Astronomical spectroscopy** · Research draft awaiting independent review

Gas billions of light years away leaves dark lines in a quasar’s light. Changes in particle masses could shift them, and so could a drifting instrument. In a published list, we found three nearby lines that react very differently to a mass change. Comparing them can expose a shift that the instrument alone cannot explain.

## What we found

In a test of whether particle masses change over time, three lines matched the guarantee from eleven. Lose one particular line and the worst-case error rose from 0.98 to 23.72 parts per million under the same assumptions.

## Why it matters

This gives observers a way to choose which molecular lines to protect from blending and which calibration errors to reduce before taking more spectra.

## Connection to the release

Independent of the math release. We use slope bounds, interval intersections and a Lipschitz extension.

## Proof and calculations

We paired line differences to cancel the instrument’s tilt and constructed opposite mass histories that give identical data at every redshift. This shows that even a nonlinear estimator has the stated worst-case limit.

The exact calculation and a direct fit of the full calibration model agree on both error limits across nine redshifts. One published observation lacked a different line from the best trio. Restricting the design to its nine listed transitions gives 1.478 parts per million.

[Read the argument](../../studies/spectra/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks secant cancellation, interval inequalities and the algebra of two hidden histories with identical measurements. Exact numerical design checks are separate.

* [Spectra.lean](../../formal/Spectra.lean) — `secants`, `overlap`, `nullData`, `driftBudget`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A design calculation with published wavelengths and redshifts. We assume all selected lines are measurable, with specified velocity errors. We did not measure a mass change or demonstrate the required precision on a telescope.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
