# Can a crest and two troughs hide a standing wave?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ripples) · [Full paper](../../docs/papers/ripples.pdf) · [Source](../../studies/ripples/paper.md) · [Lean](../../formal/Ripples.lean)

**33 · Fluid dynamics** · Research draft awaiting independent review

The computer needs a starting point. If we insist on starting at a crest of the first wave and a positive total water height, one combination disappears. Fixing only the first wave lets us see how the others pull it down.

## What we found

A numerical study missed one way to combine three standing waves. We recovered it in a finite wave model. At the spot where the first wave peaks, the other two pull the water below its resting level.

## Why it matters

A solver that always starts with a positive water height and a positive first wave misses this pattern. Fixing the first wave alone lets researchers follow it.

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
