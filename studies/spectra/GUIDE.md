# Which three lines in a quasar spectrum matter most?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#spectra) · [Full paper](../../docs/papers/spectra.pdf) · [Source](../../studies/spectra/paper.md) · [Lean](../../formal/Spectra.lean)

**183 · Astronomical spectroscopy · Minor · 9/20** · Research draft awaiting independent review

Calibration errors can imitate a change in the ratio of the proton mass to the electron mass. On the old list just three lines match the guarantee from eleven. The later reference table offers other combinations. A separate quasar study used ten lines, nine from the original set.

## What we found

Dropping one line from a 2010 list of eleven hydrogen-deuteride lines raises the worst-case error from 0.98 to 23.72 parts per million. With a later list of 28 lines, the error stays at 0.65 with or without that line.

[Ubachs et al. · molecular data](https://arxiv.org/abs/1812.03628)

**Finite result · Exact certificate**

Exact optimization and direct fitting test a fixed list of lines. The error bounds use the specified calibration uncertainties and omit other instrumental effects.

## Why it matters

Choosing the best set of lines can protect a comparison of particle masses at two cosmic epochs. Which lines matter depends on the available list.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Three lines match an eleven-line calibration guarantee in a benchmark, giving a sparse observing design. The advantage of one key line disappears in a larger table and assumes specified measurable centroids.

The large jump is specific to eleven hydrogen-deuteride lines from Malec et al. (2010). With a later 28-line list, removing the same transition does not change the optimum.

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
