# Can different early universes make the same high notes?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#induced) · [Full paper](../../docs/papers/induced.pdf) · [Source](../../studies/induced/paper.md) · [Lean](../../formal/Induced.lean)

**71 · Gravitational-wave cosmology** · Research draft awaiting independent review

A pair of early ripples produces waves up to the sum of their frequencies. If two proposed histories disagree, we can pinpoint the highest wave frequency where the disagreement must still appear. A rapidly alternating difference can nevertheless leave almost no trace at any practical precision.

## What we found

In an ideal early-universe model, just the upper half of the gravitational-wave frequency range determines the whole pattern of fluctuations that made the waves. Yet very different inputs can produce signals almost impossible to tell apart.

## Why it matters

The result separates missing information from the need for extraordinary precision. The same proof tells optical researchers when an ultrashort laser pulse is determined up to a sign.

## Connection to the release

Independent of the math release. We use Titchmarsh’s convolution theorem, complex analysis and a radiation-era transfer function.

## Proof and calculations

We prove that weighting a convolution by an analytic response that is nonzero at the edge cannot erase the first signal. This also gives a condition for recovering a complex laser pulse up to sign. A specific polynomial response breaks uniqueness under a weaker condition.

For two inputs differing up to 0.6 with shared cutoff 1, direct integration puts the edge of disagreement at 1.6. With 96 input oscillations the largest difference at eleven output frequencies is about four ten-billionths in normalized units.

[Read the argument](../../studies/induced/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the geometric factor, the difference of two spectra, the edge substitutions and the optical sign symmetries. The weighted convolution theorem is proved in the paper.

* [Induced.lean](../../formal/Induced.lean) — `geometry`, `boundary`, `pair`, `deficit`, `coefficient`, `optical`, `swap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An ideal radiation-era model with a compact spectrum and exact upper-band data. The optical result uses a known analytic response and complex measurements. Neither application promises stability in noise.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
