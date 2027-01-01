# Could a flow simulation miss a singularity between output times?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#mesh) · [Full paper](../../docs/papers/mesh.pdf) · [Source](../../studies/mesh/paper.md) · [Lean](../../formal/Mesh.lean)

**21 · Computational fluid dynamics · Significant · 14/20** · Research draft awaiting independent review

One sufficiently quiet record with controlled growth and errors certifies regularity. At a Type I event the velocity error in the energy norm scales as the inverse square root of the cutoff. We bound what even deliberately chosen quiet times can hide.

## What we found

If the true flow develops a singularity with the stated growth bound, a sharp spectral simulation must put energy into its highest octave on every fixed window of grid time, even after the event. The energy integral scales as the inverse cube of the cutoff in those shrinking windows.

[OpenAI, Returning profiles and control across viscosities, equations (1.6) and (1.7)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Conditional extension · Partial check**

The smoothness certificate has its own error estimates. Predictions for a putative singular event require extra growth control. The code tests finite convolution and time-step identities. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

A truncated flow stays smooth even if the underlying flow ceases to be smooth. Monitoring the simulation's own shortest retained waves gives a way to tell whether apparent smoothness is consistent with this kind of collapse.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

An upper-frequency test can certify regularity from a controlled approximation. Its use requires error bounds that ordinary simulations may not record. The predicted signatures of an actual singularity have further hypotheses.

The proof supplies a resolution-dependent prediction that uses the simulated field itself and survives a specified finite time-stepping scheme.

## Connection to OpenAI · 31 Dec 2026

Newton, Gibbon and Sreenivasan asked whether localized events are visible at finite resolution. For the returning profiles proposed in OpenAI’s Paper V we obtain a positive periodic signal in log resolution. The general tests need no repeating profile.

## Proof and calculations

A hypothetical quiet octave on a whole rescaled time interval would force a limiting approximation to solve the full equation forever. Matching to the true solution in the distant past then contradicts its rising peak speed.

Three exact seventh-order calculations compare two forms of advection and check velocity scaling, energy balance and transfer into the octave. A rational certificate passes 17 of 25 upper enclosures for three interacting shears.

[Read the argument](../../studies/mesh/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Ten proofs check the Fourier support calculation, projection, test discriminant, energy inequalities and propagation of residuals. They do not formalize the compactness or regularity arguments.

* [Mesh.lean](../../formal/Mesh.lean) — `projected`, `shellTensor`, `support`, `discriminant`, `barrier`, `quotient`, `dissipate`, `hiddenGradient`, `defect`, `levels`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These are conditional singularity signatures for fixed data, viscosity and time. The general test treats exact convolution. A separate proof covers sufficiently high Taylor orders with small time steps on the periodic cube. A large measured signal alone proves no singularity.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
