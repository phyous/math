# How tightly can a short gravitational pulse concentrate its energy?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#beams) · [Full paper](../../docs/papers/beams.pdf) · [Source](../../studies/beams/paper.md) · [Lean](../../formal/Beams.lean)

**21 · Gravitational radiation and variational analysis · Significant · 14/20** · Research draft awaiting independent review

We find the exact energy limit at every beam width and a duration-independent threshold for complete concentration when the balance law permits a mismatch. Long pulses favor opposite beams for maximum permanent distortion. At short durations smooth angular profiles can do better.

## What we found

Under a balance condition linking gravitational energy to permanent shear, a pulse lasting one rest-energy time can put at most 64.615% of its energy into two opposite caps covering 1% of the sky. Smooth pulses approach this limit. At very short durations a different, smooth pattern can leave more memory than the most directional pulse.

[OpenAI, Vacuum gravitational collapse II, equation (17.11) and Corollary 19.5](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-II-Gravitational-radiation-and-the-endpoints-of-null-infinity-December-30-2026/paper.pdf)

**Written proof · Exact certificate**

Integer bounds certify a representative optimum. The concentration law uses a radiation balance equation. It does not establish a global spacetime with the optimizing radiation.

## Why it matters

A gravitational pulse must supply the energy and the permanent distortion it requires in the same time interval. Shortening that interval limits the energy available for two narrow beams.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Solves the fixed-duration concentration problem at every beam width and identifies when smooth profiles beat narrow beams for memory. These are sharp constraints on radiation data. Global spacetime realizability is open.

The fixed-duration law adds a sharp time constraint to gravitational memory bounds and identifies a regime where maximizing permanent shear calls for a different angular distribution than maximizing energy concentration.

## Connection to OpenAI · 31 Dec 2026

The proof combines a spherical memory kernel with weak limits, a differential inequality, an adjoint integral equation and oscillation estimates.

## Proof and calculations

A scalar equation on latitudes bounds all convex directional moments. For finite caps, matching two solutions at the cap edge identifies the sharp energy fraction. A separate angular inequality bounds mean memory, and a nonlinear oscillator finds durations at which a smooth profile reaches the time limit.

Integer bounds enclose the optimum for 1% coverage between 0.64614508 and 0.64614509. A separate calculation checks the two threshold formulas at 100 widths and solves the paired differential equations at ten settings.

[Read the argument](../../studies/beams/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Eighteen proofs check the adjoint and positivity calculations, pulse corrections and the algebra of the threshold for full concentration. They leave the analytic arguments and interval code to separate checks.

* [Beams.lean](../../formal/Beams.lean) — `add_totals`, `scale_total`, `swap_totals`, `monotone_total`, `finite_adjoint`, `variance`, `dipole`, `no_zero`, `mixture`, `linearization`, `parabola`, `coercive`, `corrected_derivative`, `jump`, `threshold`, `exterior_law`, `interior_mismatch`, `exterior_mismatch`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These results concern radiation data and a balance equation in a fixed rest frame. The application to strong spatial decay uses the specified charts of the December preprint. Existence of global vacuum spacetimes for the optimizing pulses remains open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
