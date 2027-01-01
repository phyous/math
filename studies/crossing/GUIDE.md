# How many tidal readings can tell whether spacetime continues smoothly?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#crossing) · [Full paper](../../docs/papers/crossing.pdf) · [Source](../../studies/crossing/paper.md) · [Lean](../../formal/Crossing.lean)

**75 · General relativity · Significant · 13/20** · Research draft awaiting independent review

At each order the test determines whether the whole curvature derivative is locally square integrable. It need not recover the tensor. Each missing reading costs one extra axis and each unmarked error costs two. The best worst-case sum of squared responses to a unit polarization for four axes is 1/9.

## What we found

Suppose a vacuum region has a C² continuation and a C¹ null edge. Two aligned tidal records per falling observer can test for smooth passage. The test requires a tube of observers. Four fixed axes work for all edge directions.

[OpenAI, Vacuum gravitational collapse I, Proposition 2.1 and Theorem 9.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf)

**Written proof · Partial check**

Finite rank and orientation tests check the measurement design. The criterion requires exact time traces across a family of observers and the stated regularity hypotheses.

## Why it matters

A recent model of gravitational collapse leaves one path along its horizon where smooth passage is unknown. The test can detect a failure from measurements confined to the determined side of the horizon.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

Replaces every curvature derivative by two time traces per observer and fixes the best four axes for an unknown direction. Requires a continuum of observers and a regular background. The motivating spacetime remains undecided.

The criterion turns a local vacuum extension question into a sharp test on two scalar time records per observer and identifies a measurable earlier obstruction when one generator is exceptional.

## Connection to OpenAI · 31 Dec 2026

The proof combines energy estimates for the vacuum Einstein equations with finite-dimensional polarization geometry, one-sided smooth extension and hyperbolic constraint evolution.

## Proof and calculations

A wave energy bounds derivatives tangent to the horizon. A second curvature flux leaves only two unresolved wave polarizations. Visible tidal readings recover those. A bent spacelike slice lets the recovered smooth metric data continue through the edge while satisfying the vacuum constraints.

Checks 1,288 four-axis lists, 25 exact derivative-word rank tests, 1,200 orientations, 150 constraint symmetries, 150 plane-wave coordinate changes and 316 erasure masks, including ambiguity below threshold.

[Read the argument](../../studies/crossing/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the four-axis kernel, flux and constraint identities over rationals and the sharp count arithmetic over natural numbers.

* [Crossing.lean](../../formal/Crossing.lean) — `kernel_line`, `universal`, `bianchi_flux`, `wave_flux`, `cap_square`, `cap_symmetry`, `trim`, `collide`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The test assumes a C² background continuation, a C¹ null face and ideal measurements at every derivative order for a continuum of observers. It has not decided whether the exceptional path in OpenAI’s collapse example is smooth.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
