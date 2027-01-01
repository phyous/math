# Can gravity give matching readings in the past and future?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#duplex) · [Full paper](../../docs/papers/duplex.pdf) · [Source](../../studies/duplex/paper.md) · [Lean](../../formal/Duplex.lean)

**141 · Celestial mechanics · Minor · 9/20** · Research draft awaiting independent review

Prescribe either word and the remaining raw weights form a universal output law. We characterize which rules for combining the readings preserve universality on the strength of this property alone. Universality of the full pair on these levels remains open.

## What we found

Assuming the proposed orbit construction for six or more gravitating bodies, two coded readings can agree with algorithmically random probability even in the center-of-mass frame at fixed energy and angular momentum, or at zero energy.

[OpenAI · Newtonian gravity IV, Theorems 6.1 and 8.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Universal-computation-and-algorithmic-randomness-in-Newtonian-gravity-December-29-2026/paper.pdf)

**Conditional result · Partial check**

Orbits and coding examples test the readout. The realization in a gravitational system uses a proposed orbit construction with specified parameters. This result relies on a premise we have not established. Its Advance score is capped at 2/4.

## Why it matters

Fixing both quantities removes the variable used to connect past and future in a recent gravity preprint. The new argument recovers the agreement probability and many other comparisons on those same levels.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The proof separates two recording conventions for rare orbits. The physical realization relies on the source’s construction. It gives no finite-precision method of obtaining an undecidable answer.

Recovers random agreement probabilities and distinguishes extreme conditioning in the two time directions on fixed levels. It depends on the proposed encounter construction and leaves full pair universality open.

## Connection to OpenAI · 31 Dec 2026

Extends part of OpenAI’s Theorem 8.1 to two excluded settings. The new comparison of extreme observations also distinguishes the two time directions within a single successful pair.

## Proof and calculations

Use a finite test for the prescribed word, allow a common shift long enough for the slower orbit and charge the accumulated volume error once. A separate theorem identifies which ways of combining codes must preserve a universal law.

Inverts the Kepler time equation, checks two-ended phase cancellation, decodes trial numbers and tests exact finite probability tables.

[Read the argument](../../studies/duplex/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven inequalities cover the stopping guard, trial costs, clearance, common shifts, reserved weights, missing lines and separation of conditional laws.

* [Duplex.lean](../../formal/Duplex.lean) — `guard`, `trialCharge`, `clearance`, `bothShifts`, `reservation`, `offLines`, `separation`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The physics depends on OpenAI’s proposed Newtonian construction, which we did not independently verify. The proof assumes ideal measurements and a computable launch distribution with positive continuous density. The full pair law remains open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
