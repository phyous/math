# Could a collapsing flow make even a weak magnetic field blow up?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#induction) · [Full paper](../../docs/papers/induction.pdf) · [Source](../../studies/induction/paper.md) · [Lean](../../formal/Induction.lean)

**120 · Magnetohydrodynamics · Minor · 9/20** · Research draft awaiting independent review

When magnetic diffusivity matches viscosity, vorticity supplies an extra growing mode. Near that value, staying close to the fluid collapse has probability zero under every nondegenerate joint Gaussian law. Just inside a stable interval, both fields can become singular in the coupled equations. Under a rank-four hypothesis this occurs on an open set of launches.

## What we found

Given a repeating fluid collapse of the specified kind, a range of magnetic diffusivities permits both the speed and the magnetic field to diverge together. The field can start arbitrarily weak and grow nearly as fast as the flow even while its share of the peak amplitude falls.

[OpenAI, Robust blowup in unforced 3D Navier–Stokes V, Theorem 1.5 and §7](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Conditional result · Partial check**

Fourier sums test transfer identities. Actual coupled collapse requires a returning velocity profile and spectral hypotheses. The test gives no example of such a profile. This result relies on a premise we have not established. Its Advance score is capped at 2/4.

## Why it matters

In a conducting fluid, the magnetic field pushes back on the flow. Treating it as a passive tracer can predict more magnetic energy than the system has.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The transfer identifies a possible range of diffusivities for coupled collapse. Both the velocity input and the required mode behavior need independent justification before this describes an actual solution.

The result connects a recent fluid collapse construction to simultaneous magnetic and velocity blowup with full feedback, conditional on the fluid profile.

## Connection to OpenAI · 31 Dec 2026

Spectral projections and analytic dependence on diffusivity locate a change of stability. An invariant cone converts it into local lower bounds at every sufficiently late time.

## Proof and calculations

Equal diffusivities give an exact growing magnetic mode. An energy estimate proves decay in rescaled units at large diffusivity. At the transition a slowly decaying mode still grows on the physical scale. A nonlinear tracking argument keeps magnetic feedback under control.

Exact Fourier sums check 729 output modes and opposite energy transfers. Rational arithmetic checks 202 matrix inequalities and encloses the decay coefficient between 0.00073197938593 and 0.00073197938594.

[Read the argument](../../studies/induction/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Nine lemmas check a Fourier identity, the trace bound, the energy optimization, an eigenvalue identity and cone inequalities.

* [Induction.lean](../../formal/Induction.lean) — `pairedCurl`, `pairDetector`, `traceSaving`, `nullSplit`, `tangentBound`, `transverse`, `ratioPeak`, `dissipation`, `coneAdvance`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a transfer theorem. Producing actual examples requires a nonzero returning fluid profile. The recently announced constructions were not verified here. The crossing diffusivity is not computed for any individual profile.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
