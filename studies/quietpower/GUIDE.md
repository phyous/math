# How much power can a heat engine deliver while keeping its electron count unusually steady?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#quietpower) · [Full paper](../../docs/papers/quietpower.pdf) · [Source](../../studies/quietpower/paper.md) · [Lean](../../formal/Quietpower.lean)

**96 · Quantum thermodynamics · Minor · 2/5** · Research draft awaiting independent review

The lowest noise ratio falls continuously from one. At a temperature ratio of three it is about 0.919. As the ratio approaches two from above, both the available power and the possible noise reduction vanish exponentially in the reciprocal distance to two.

## What we found

At a hot-to-cold temperature ratio of 2.1, an ideal electron heat engine can beat the noise of independent arrivals only below 0.03211 percent of its unrestricted maximum power.

[Source comparison · quiet engines](https://arxiv.org/abs/2607.11704)

## Why it matters

A recent threshold of two tells designers when lower noise first becomes possible. The power bound shows how little of the engine's capacity can be used just above that threshold.

**Impact 2/5.** The power bounds sharpen when a quieter heat engine can operate. The analysis assumes ideal filters and reservoirs.

These power limits sharpen a known onset criterion for a particular model of ideal filters and thermal reservoirs. They have yet to be tested on a physical device.

## Connection to the release

A supporting line handles currents of both signs. Explicit bounds on Fermi occupation integrals trap the maximum power between asymptotically equal formulas.

## Proof and calculations

The noise per transmitted electron is convex until it reaches its minimum. Holding the bound flat thereafter accounts for mixtures of energies. Integrating the best high-energy filter determines the power cost.

Rational bisection encloses the noise floor and rational series bound the available power. Separate computations check 14,966 finite filters, reverse currents, two narrow energy windows and direct integration of a working filter.

[Read the argument](../../studies/quietpower/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the local noise identity, summation of a supporting line with signed currents, a fixed-current comparison and the algebra of the cutoff bracket.

* [Quietpower.lean](../../formal/Quietpower.lean) — `local_fano`, `signed_tangent`, `cutoff_dual`, `tail_bracket`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model has two reservoirs, independent fermions and arbitrary elastic filters over the full energy line. The optimal filters can be limiting designs. No device measurements are claimed.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
