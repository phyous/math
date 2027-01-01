# How much memory does a simulation need to model how rock absorbs earthquake waves?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#rockloss) · [Full paper](../../docs/papers/rockloss.pdf) · [Source](../../studies/rockloss/paper.md) · [Lean](../../formal/Rockloss.lean)

**195 · Computational geophysics · Minor · 9/20** · Research draft awaiting independent review

Each extra number a model keeps about how a rock has been shaken has to live at many points underground. We found the smallest counts that work across a hundredfold range of frequencies. A fit at a handful of frequencies can miss the worst error in between.

## What we found

On a benchmark for how rock absorbs waves from 0.15 to 15 Hz, five relaxation mechanisms miss a chosen 0.1% error target. Six suffice. The paper gives the settings and three more accuracy thresholds.

**Finite result · Exact certificate**

Rational enclosures locate the error peaks in the stated band. The required number of mechanisms depends on the benchmark and tolerance.

## Why it matters

A mechanism needs a stored value for each affected stress component at each point of a simulation. The best five-mechanism fit reaches 0.104679% error. More tuning cannot bring it below 0.1%.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

A simulation can budget six memory variables for a 0.1% loss target where five narrowly fail. This settles one benchmark. Earlier optimization work and additional constraints on time steps limit the wider claim.

The count answers one approximation benchmark with a chosen error target. A mechanism uses a memory variable for each affected stress component. Other simulation costs and time-step restrictions remain open.

## Connection to the release

Independent of the math release. We use classical rational approximation, positive quadrature and mechanical model synthesis.

## Proof and calculations

Two ratios of polynomials can cross only so many times. Matching the five-mechanism optimum and forcing too many crossings rules out a better fit. We also exhibit the settings for six mechanisms.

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
