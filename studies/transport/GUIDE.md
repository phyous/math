# Can a fixed set of random currents protect every concentrated flow?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#transport) · [Full paper](../../docs/papers/transport.pdf) · [Source](../../studies/transport/paper.md) · [Lean](../../formal/Transport.lean)

**127 · Stochastic fluid dynamics · Minor · 9/20** · Research draft awaiting independent review

The noise must reach a minimum frequency or intensity as the allowed initial norm grows. One fixed initial flow has positive probability of breakdown under every such finite system. The fixed-system obstruction extends to countably many sufficiently smooth currents.

## What we found

Conditional on a reported stable deterministic singularity, every fixed finite set of random shear currents fails with probability approaching one on a sequence of smooth flows whose critical norm stays bounded.

[OpenAI · Navier–Stokes V, Lemma 7.6 and Theorem 1.5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Conditional result · Partial check**

Checks of frequency shifts and shear projections do not test collapse. The probability bound requires a stable deterministic singularity and a specified strong-solution model. This result relies on a premise we have not established. Its Advance score is capped at 2/4.

## Why it matters

A theorem of Agresti gives a way to choose random currents for high-probability regularity on subcritical balls. The new bounds identify how concentration restricts that choice and why a strict exponent matters.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Under a proposed deterministic stability property this gives a necessary scale for random transport to prevent collapse. It supplies no sufficient rate, and the underlying singularity remains unverified.

Conditional on deterministic stability, the critical obstruction and growth bound limit a high-probability regularization theorem, including for one fixed smooth launch if probability one is required.

## Connection to OpenAI · 31 Dec 2026

The deterministic input provides recurring shrinking profiles in the whole space. A periodic transfer and stochastic estimates quantify when transport noise preserves those returns.

## Proof and calculations

A moving frame removes random translation. Pressure estimates control what remains. A stable collapsing region can then shrink faster than the currents deform it. Weak compactness also handles rare initial paths under very strong noise.

Exact fractions check 4,116 ordered frequency shifts and 1,026 shear projection cases. Two formulas for Brownian exit agree at 26 deformation scales.

[Read the argument](../../studies/transport/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven proofs check the Itô correction, projection geometry, second-level cancellation and steps of the deformation, pressure and time budgets.

* [Transport.lean](../../formal/Transport.lean) — `itoCoordinates`, `planeSquare`, `sewingCancellation`, `shiftedGap`, `derivativeAbsorb`, `pressureBudget`, `durationStep`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The deterministic stability property from OpenAI's Paper V remains an unverified input. The analysis concerns strong solutions on a periodic box. The bound is necessary and may be far from sufficient.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
