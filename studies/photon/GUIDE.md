# How often will a light detector click?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#photon) · [Full paper](../../docs/papers/photon.pdf) · [Source](../../studies/photon/paper/paper.tex) · [Lean](../../formal/Photon.lean)

**09 · Quantum optics** · Research draft awaiting independent review

Two lights can give off the same average number of photons. One makes a detector click half the time. The other, in short bright bursts, makes it click only 9% of the time. In our thermal model, a second reading at four times the frequency gives the best possible two-reading prediction.

## Why it matters

With each average accurate to 0.001 photon, the predicted click rate is within 2.46 percentage points.

## Connection to the release

The frequency choice stands alone. We propose that how fast an older formula improves with perfect readings can express the Riemann hypothesis.

**[Riemann hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The proposed equivalence concerns the speed of convergence of an inversion formula with exact readings at more and more frequencies. It does not govern the calibration guarantee for the two-frequency design.

[Full source map](../source/APPLICATIONS.md#photon) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The paper gives upper bounds, indistinguishable mixtures and a separate inversion argument for exact data.

If each frequency has its own percentage error and the source can get arbitrarily hot, the guarantee disappears. At 0.1% calibration uncertainty we built two examples that can give the same readings at every multiple, yet click about 0.1% and 99.9% of the time. Rare hot flashes swamp the averages.

[Read the argument](../../studies/photon/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the equal-mean example, harmonic cancellation, derivative numerator and propagation of measurement error. The global optimization and convergence criteria require further arguments.

* [Photon.lean](../../formal/Photon.lean) — `hidden`, `cancellation`, `derivative`, `upper`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This assumes one ideal detector mode and the same mix of temperatures at each frequency. In a separate test with a temperature ceiling near 0.346 kelvin, readings at 5, 10, 15 and 20 GHz are as informative as the entire sequence of multiples. The model still needs a laboratory test.

Independent review of the argument, evidence and priority is pending.
