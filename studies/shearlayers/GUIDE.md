# Can one earthquake signal reveal the order of rock layers?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shearlayers) · [Full paper](../../docs/papers/shearlayers.pdf) · [Source](../../studies/shearlayers/paper.md) · [Lean](../../formal/Shearlayers.lean)

**53 · Seismology** · Research draft awaiting independent review

Imagine that each layer splits a passing wave into fast and slow copies. The next layer splits both again. If we know the incoming direction, we can undo these steps one by one from a single two-component recording. For delays measured in whole ticks, we found the exact number of frequencies that guarantees success.

## What we found

In a model where rock layers split a wave into two pulses, seven frequency measurements suffice when their delays add up to at most seven clock ticks. No choice of six made in advance can guarantee the right answer.

## Why it matters

Seismologists can use the examples to see whether software recovers the order of layers when the original pulse shape is unknown. They also show exactly when collecting more frequencies can resolve a false match.

## Connection to the release

Independent of the math release. We use projectors, exponential sums and polynomial interpolation.

## Proof and calculations

A polynomial determinant counts the frequencies at which two stacks could agree. We then construct two physical stacks for every shorter fixed design using a factorization of a nonnegative trigonometric polynomial. At one unobserved frequency the signals point in perpendicular directions.

Exact arithmetic recovered four stacks from seven measurements. We tried two irregular sets of six, including a tight cluster. At the six selected channels both stacks agreed to within 4 parts in 100 trillion. At another frequency their lines were orthogonal.

[Read the argument](../../studies/shearlayers/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the layer transformations, source cancellation, the symmetric example and the general intensity identities. The polynomial factorization and identifiability proof are on paper.

* [Shearlayers.lean](../../formal/Shearlayers.lean) — `strip`, `inverse`, `cross`, `alias`, `intensities`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A known incoming direction, exact complex measurements, lossless layers and a known delay grid for the seven-sample result. A separate bound covers other delays. The data do not locate physical interfaces and nearly aligned layers can be invisible in noise.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
