# Can a fluid return to its starting point and turn different fibers independently?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#fibers) · [Full paper](../../docs/papers/fibers.pdf) · [Source](../../studies/fibers/paper.md) · [Lean](../../formal/Fibers.lean)

**69 · Flow control · Significant · 13/20** · Research draft awaiting independent review

In three dimensions, accumulated strain grows on the scale of the inverse square of permitted excursion. In the plane, distinct responses for aspect ratios about 1.58 and 2.45 require an additional logarithmic factor. A uniform estimate covers nearly matching shapes.

## What we found

In an ideal flow, yes. Any finite list of distinct elongated shapes can have independently prescribed orientation maps. With no fluid spin, two special shapes can be harder to separate in a plane than in three dimensions.

[OpenAI, Robust blowup in unforced 3D Navier–Stokes II, Theorem 1.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-II-Harmonic-fields-generated-by-vortex-layers-December-28-2026/paper.pdf)

**Written proof · Partial check**

Algebra and numerical integration check prescribed changes of orientation. The control proof allows ideal flows without walls or feedback and potentially large strain.

## Why it matters

A mixed suspension receives a single flow history. A controller may have very little room to move the fluid while trying to orient different shapes in different directions.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Gives an exact strain benchmark for controlling different particle shapes with one flow. It identifies a new cost for nearly identical responses, but ignores noise, interactions and limits on peak strain.

The result identifies exactly when limiting how far a fluid can move creates an extra strain cost for orienting a mixture of fibers.

## Connection to OpenAI · 31 Dec 2026

OpenAI’s December paper proposes a way to realize specified local fluid histories with very small external forcing. We study which histories can steer a mixture of shapes. Only the small-force implementation in §8 uses the proposed theorem.

## Proof and calculations

A rotating frame exposes the shape coefficients left after each closed motion. Two planar shapes can share the leading coefficient. A stretch followed by its exact inverse amplifies their small difference, while three-dimensional rotation sequences separate them directly.

Exact identities on 383 shapes, comparison of 54 motion segments against direct integration, and a separate 55-digit calculation of the separation of two initially vertical axes.

[Read the argument](../../studies/fibers/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Eight proofs check the expansion coefficients, shape separation, the example pair and a derivative test for nearby shapes.

* [Fibers.lean](../../formal/Fibers.lean) — `cubicCoefficient`, `fourthCoefficient`, `shapeSeparation`, `tiedBranches`, `weakContrast`, `tiedExample`, `jetMinors`, `derivativeSpan`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model ignores noise, inertia, wall effects and feedback. The constructions can require very high strain. Only the separate realization with arbitrarily small exterior force depends on an unverified December preprint.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
