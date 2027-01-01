# Can a crest and two troughs hide a standing wave?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ripples) · [Full paper](../../docs/papers/ripples.pdf) · [Source](../../studies/ripples/paper.md) · [Lean](../../formal/Ripples.lean)

**168 · Fluid dynamics · Minor · 9/20** · Research draft awaiting independent review

The computer needs a starting point. If we insist on starting at a crest of the first wave and a positive total water height, one combination disappears. Fixing only the first wave lets us see how the others pull it down.

## What we found

A standing wave that seemed to be missing continues a branch Guan already computed. Where the first wave peaks, two others pull the water below its resting level. Requiring a positive height there hides this orientation.

[Guan · Fig. 26](https://doi.org/10.1017/jfm.2026.11815)

**Written proof · Numerical test**

Numerical continuation checks how an existing branch joins the proposed solution. It gives no experimental estimate of the wave height.

## Why it matters

Following one component through zero recovers the missing sign in finite models. Existence and stability for the full fluid equations remain open.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

A sign obstruction explains a missing numerical branch and suggests a different continuation parameter. The branch is related to a known one and existence beyond finite truncations remains open.

The missing sign continues a branch Guan had already computed. The result explains how the choice of coordinates can hide it. It adds no physically distinct family.

## Connection to the release

Independent. We used deep-water wave equations, Fourier expansions and algebraic elimination.

## Proof and calculations

An exact polynomial calculation rules out further resonant modes at either of two wavelengths and shapes. The resulting three balance equations have four sign choices. Linearization permits a formal expansion and proves local existence in the finite systems.

The limiting height is −0.350784 times the first wave. In the published geometry, doubling the cutoff in the nonlinear solver takes the off-grid residual from 2.32 × 10⁻⁹ to 9.25 × 10⁻¹⁵.

[Read the argument](../../studies/ripples/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the endpoint identity, both resonance polynomials, the amplitude balances and the reduced linearization. The isolation and continuation arguments use separate proofs.

* [Ripples.lean](../../formal/Ripples.lean) — `collinear`, `two`, `three`, `balances`, `jacobian`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We proved a formal expansion and existence in fixed Fourier truncations. Translations relate sign choices. Convergence and stability in the full fluid remain open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
