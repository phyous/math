# When does a laser signal reveal the pulse that made it?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#induced) · [Full paper](../../docs/papers/induced.pdf) · [Source](../../studies/induced/paper.md) · [Lean](../../formal/Induced.lean)

**166 · Ultrafast optics · Minor · 9/20** · Research draft awaiting independent review

The signal adds up products of the pulse with itself, weighted by the response of the apparatus. In principle two different pulses could give the same sum. We prove that an analytic weight that is nonzero at the edge cannot hide the first trace of a difference. The same theorem applies to gravitational waves from the early universe, where the upper half of the frequency range determines the source. Christian Balfagon announced that result on 28 December 2026, before us, together with a warning about stability. We add a written proof and an explicit example.

## What we found

An ultrashort laser pulse can be measured by mixing it with itself. We give a condition on the apparatus under which the full complex signal fixes the pulse up to its sign. It follows from a theorem we prove on convolutions with an analytic weight.

**Written proof · Examples only**

An exact ambiguous pair tests why a weaker apparatus condition fails. The recovery proof assumes a known response for a self-mixing pulse.

## Why it matters

Gerth and coauthors asked in 2013 which kinds of apparatus leave only this sign ambiguity. We answer part of that question. The condition also covers responses that do not split into one factor for each frequency.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

A new sufficient condition extends a pulse recovery test beyond product responses, but needs both phase and amplitude. The main gravitational-wave application was announced earlier, so it earns no additional credit here.

A prior announcement covers the principal result. The remaining extension addresses part of the problem under restrictive assumptions about the measured signal.

## Connection to the release

Independent of the math release. We use Titchmarsh’s convolution theorem, complex analysis and a radiation-era transfer function.

## Proof and calculations

We prove that weighting a convolution by an analytic response that is nonzero at the edge cannot erase the first signal. This also gives a condition for recovering a complex laser pulse up to sign. A specific polynomial response breaks uniqueness under a weaker condition.

A polynomial response that is nonzero almost everywhere gives identical signals for two different pulses in 39 test slices. In the wave model, inputs that differ up to 0.6 and reach 1 give signals that differ up to 1.6. Balfagon’s code tests the same edges and finds the same constant.

[Read the argument](../../studies/induced/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the geometric factor, the difference of two spectra, the edge substitutions and the optical sign symmetries. The weighted convolution theorem is proved in the paper.

* [Induced.lean](../../formal/Induced.lean) — `geometry`, `boundary`, `pair`, `deficit`, `coefficient`, `optical`, `swap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The pulse result needs a known analytic response and the full complex signal, amplitude and phase. Measuring only the intensity is not covered. The gravitational-wave result assumes an ideal radiation era, a compact spectrum and exact data. Neither application promises stability in noise.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
