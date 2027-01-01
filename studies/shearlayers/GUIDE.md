# Can one earthquake signal reveal the order of rock layers?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shearlayers) · [Full paper](../../docs/papers/shearlayers.pdf) · [Source](../../studies/shearlayers/paper.md) · [Lean](../../formal/Shearlayers.lean)

**113 · Seismology · Significant · 13/20** · Research draft awaiting independent review

The recorded pulse can have an unknown shape. Only the relative size and phase of the two components are used. At seven specified frequencies an error of 0.01 between two eligible models can grow to just over 0.026 between measurements, on a scale from zero to one.

## What we found

An aligned first layer can be invisible. After removing that ambiguity and combining equivalent neighbors, seven frequencies suffice when the total delay is at most seven ticks on a known grid. No six fixed in advance can guarantee recovery.

[Harris, Ammann and Chang · layer synthesis](https://doi.org/10.1364/JOSA.54.001267)

**Written proof · Partial check**

Small stacks illustrate the reconstruction and pairs of aliases. The argument for any six frequencies uses the seven-tick model and the equivalences among layers.

## Why it matters

Two stacks can match at every measured frequency and predict perpendicular waves elsewhere. The sharp sample count tells us when exact matches force agreement throughout the band.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Seven frequencies suffice for a seven-tick delay budget, and no six can guarantee recovery. That sets a measurement target despite an unknown source spectrum. Noise, loss and departures from the delay grid can defeat it.

Removing layers one at a time has precedents in optics. The retained result is the sharp number of frequencies for a reduced stack on a known delay grid. The first layer cannot be identified if an incident wave lies along one of its axes.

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
