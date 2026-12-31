# How much memory does a simulation need to model how rock absorbs earthquake waves?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#rockloss) · [Full paper](../../docs/papers/rockloss.pdf) · [Source](../../studies/rockloss/paper.md) · [Lean](../../formal/Rockloss.lean)

**61 · Computational geophysics** · Research draft awaiting independent review

Each extra number a model keeps about how a rock has been shaken has to live at many points underground. We found the smallest counts that work across a hundredfold range of frequencies. A fit at a handful of frequencies can miss the worst error in between.

## What we found

On a published test where absorption changes with frequency, five memory variables per model cannot hold the error below 0.1%. We proved that six suffice and gave the settings. We also found the minimum at three other accuracy levels.

## Why it matters

A simulation team can choose how many extra values to store across a large grid before running the model. Tuning five values for longer cannot reach this target.

## Connection to the release

Independent of the math release. We use classical rational approximation, positive quadrature and mechanical model synthesis.

## Proof and calculations

We translate the error into a contest between ratios of polynomials. To beat the best five-variable fit, another curve would have to cross it more times than its degree permits. We also construct positive mechanical parameters that realize the six-variable solution.

Exact fractions enclose all the peaks for three through eight variables. A separate calculation plugs the mechanical parameters back into the model at 2,001 frequencies for three loss strengths.

[Read the argument](../../studies/rockloss/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a key pole-monotonicity identity, a three-point interpolation obstruction and the six-variable threshold comparison. Python certifies the full frequency intervals with exact rational arithmetic.

* [Rockloss.lean](../../formal/Rockloss.lean) — `monotonePart`, `phaseRatio`, `obstruction`, `memoryThreshold`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A positive relaxation model over 0.15 to 15 Hz. The guarantee covers relative error in inverse quality factor, with no extra constraint on time steps, rates or wave speed.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
