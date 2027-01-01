# Can six strong waves cancel one another?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#cavity) · [Full paper](../../docs/papers/cavity.pdf) · [Source](../../studies/cavity/paper/paper.tex) · [Lean](../../formal/Cavity.lean)

**182 · Quantum chaos · Minor · 4/20** · Research draft awaiting independent review

Yes. Where waves overlap, they can cancel. We simulated a detector on a curved surface. At 790 spots, all six nearby frequencies gave a strong enough reading on their own. At 594 of those same spots, a carefully chosen mixture fell below half the expected reading.

**Conditional extension · Model simulation**

The detector calculation samples six chosen waves. An extension to high frequencies requires additional estimates that have not been established. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

Testing one wave at a time can miss a detector’s blind spots.

**Potential impact 4/20** · Research 1/4 · Practice 1/4 · Advance 1/4 · Reach 0/4

Mixture tests detect 594 failures missed by solo tests on one sampled surface. They illustrate generic cancellation while changes in mode shape prevent isolating a spacing effect.

Cancellation is a generic possibility for nearby waves. The comparison changes the spatial profiles as well as the frequency spacing. Its separate uniform bound assumes generalized Lindelöf estimates.

## Connection to the release

The simulation stands alone. The high-frequency prediction needs uniform bounds on products of mathematical functions. Its link to the release is indirect.

**[Bounds for products of waves](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22069-L22073)**

The paper assumes uniform estimates for L-functions of pairs and triples of waves. We would need to derive these estimates from the tensor-product and spectral claims in the release. This is an indirect connection with an extra analytic step.

[Full source map](../source/APPLICATIONS.md#cavity) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The paper distinguishes numerical mixtures from the conditional estimate for simultaneous detector radii.

We changed the frequencies, locations and integration method. The contrast persisted. In 21 of the 1,024 new locations, only the widely spaced set could fail. Spreading frequencies offers no guarantee at a particular spot.

[Read the argument](../../studies/cavity/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves an illustrative two-channel cancellation, a lower bound and a finite counting inequality. It does not verify the simulated six-wave data or the spectral bound.

* [Cavity.lean](../../formal/Cavity.lean) — `decomposition`, `floor`, `failure`, `crowd`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Generic cancellation in a fixed spatial test. The two families change both wave shapes and frequencies. A long exposure changes the result. The separate uniform bound assumes generalized Lindelöf estimates.

Independent review of the argument, evidence and priority is pending.
