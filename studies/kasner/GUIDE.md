# Can a tiny gravitational wave grow without a coordinate trick?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#kasner) · [Full paper](../../docs/papers/kasner.pdf) · [Source](../../studies/kasner/paper.md) · [Lean](../../formal/Kasner.lean)

**78 · Mathematical relativity · Significant · 13/20** · Research draft awaiting independent review

The result holds on closed Kasner universes as well as local balls, for derivative orders from six up to an explicit threshold, excluding the threshold. The application to the attracting interior proposed in December is conditional.

## What we found

In explicit collapsing vacuum geometries, arbitrarily small initial disturbances can produce arbitrarily large changes in a measurement of fine curvature structure. The metric and ordinary curvature can still stay close to the reference solution.

[OpenAI, Vacuum gravitational collapse V, §§1.5 and 87.2, Proposition 87.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-V-Stable-attractors-and-curvature-growth-in-vacuum-collapse-December-30-2026/paper.pdf)

**Written proof · Partial check**

Gaussian packets test the gain. The constraint and gauge argument applies to explicit collapsing solutions. The disturbance may change with the chosen observation time.

## Why it matters

A growth calculation on coordinate equations can accidentally measure a relabeling of space or data that violate Einstein’s constraints. A scalar measured in a region located by a geodesic tests whether the effect is physical.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

A scalar test survives the vacuum constraints, including on closed Kasner universes. This opens questions about rough stability and gauge effects in collapse. The waves depend on the final time, and the proposed attracting geometry remains conditional.

A coordinate-independent measurement proves that short waves can amplify on exact vacuum data below a derivative threshold previously identified in reduced equations.

## Connection to OpenAI · 31 Dec 2026

OpenAI’s December paper gives an amplification exponent for a larger system of equations. We recover that rate on exact vacuum data for geometries satisfying explicit hypotheses. Closed Kasner universes supply independent examples.

## Proof and calculations

A narrow gravitational wave follows a repeating light ray. An elliptic correction enforces the vacuum constraints, then two wave estimates control the exact nonlinear development through any prescribed finite number of echoes.

Gaussian propagation checks the predicted gains for 36 wavefront and time combinations at four orders. A separate exact check tests the constraint correction on a torus.

[Read the argument](../../studies/kasner/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six algebraic lemmas check the Kasner vacuum identities, transverse tides, gauge cancellation, screen contraction and rotation, and threshold conversion.

* [Kasner.lean](../../formal/Kasner.lean) — `kasnerVacuum`, `nullTide`, `pureGauge`, `screenSquare`, `spinTransport`, `growthThreshold`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The initial wave changes with the observation time. The test measures high curvature derivatives in a shrinking region. It does not verify the proposed counterexamples to cosmic censorship.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
