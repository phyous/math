# Can a flow that retraces every step keep amplifying a magnetic field?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#reciprocal) · [Full paper](../../docs/papers/reciprocal.pdf) · [Source](../../studies/reciprocal/paper.md) · [Lean](../../formal/Reciprocal.lean)

**41 · Magnetohydrodynamics · Significant · 14/20** · Research draft awaiting independent review

A flow with arbitrarily small bounded gradient can sustain fast growth. The best growth rate for a small Lipschitz budget scales as its fourth power. Continuous spatial derivatives rule out fast growth for a fixed retracing flow.

## What we found

In a periodic box a single flow can amplify a magnetic field exponentially even as resistivity approaches zero. Every particle retraces its path each cycle. The construction needs motion on arbitrarily fine scales.

[OpenAI, Vorticity preparation by potential flows, §§1.1 and 1.6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-I-Vorticity-preparation-by-potential-flows-December-28-2026/paper.pdf)

**Written proof · Exact certificate**

Exact Fourier sums certify growth in a building block. The proof must assemble a single flow for all small resistivities. The velocity is prescribed without magnetic feedback.

## Why it matters

Magnetic diffusion usually weakens a field. During exact reversal it can prevent cancellation between opposite motions. Whether the effect persists depends on how rapidly the velocity gradient varies in space.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Niebel already gave a Lipschitz dynamo with zero entropy. Here every path actually retraces and the ideal evolution resets each period. The construction needs a time-dependent flow with structure on arbitrarily small scales.

A fast dynamo can operate while even the ideal magnetic map resets to the identity every cycle, and the loss of continuous differentiability is essential under exact retracing.

## Connection to OpenAI · 31 Dec 2026

The December 31 OpenAI preprint uses small helical shears to amplify vorticity over one period. We ask whether a related effect can sustain magnetic growth through infinitely many periods. We prove this separately for a prescribed flow, without using the proposed Navier–Stokes singularity.

## Proof and calculations

Two oscillating helical waves feed a localized magnetic mode. Changing coordinates on only the coarser scales protects its growth against the other motions. A separate energy estimate proves the sharp upper bounds.

Exact rational Fourier sums with a bound on all omitted paths certify 13 growing axial modes of one smooth example at fixed resistivity.

[Read the argument](../../studies/reciprocal/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven proofs check the determinant and its error radius, return parity and geometric tail, separation of frequencies and a fourth-power energy inequality.

* [Reciprocal.lean](../../formal/Reciprocal.lean) — `determinantPlane`, `productRadius`, `determinantRadius`, `evenTail`, `evenReturns`, `dyadicGap`, `energyLoss`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a prescribed flow without magnetic back-reaction or walls. The fast example contains infinitely fine spatial scales and has a discontinuous derivative along a circle. The growing seed can depend on resistivity.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
