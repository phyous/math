# Can an energy test for a trapped particle accept every possible answer?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#virial) · [Full paper](../../docs/papers/virial.pdf) · [Source](../../studies/virial/paper.md) · [Lean](../../formal/Virial.lean)

**88 · Quantum mechanics · Significant · 13/20** · Research draft awaiting independent review

The failure persists for arbitrarily many levels above the first energy test as the degree of the trap increases. For each fixed trap with a strictly positive leading form, a weighted energy estimate proves that every fixed set of averages eventually approaches the physical set.

## What we found

Yes. For one three-dimensional trap, a test with 28 energy equations and 210 stationarity equations accepts every real energy. At total energy zero it permits every kinetic energy above 0.75, although the true total energy must be positive.

[Source conjecture · kinetic energy](https://arxiv.org/abs/2608.07047)

**Written proof · Exact certificate**

Explicit positive moment matrices expose the failure of a truncation. Extending to every trial energy uses the written construction. This says nothing about the actual continuous spectrum.

## Why it matters

The quantum bootstrap rules out impossible energies by checking a finite table of averages. A conjectured bound would have kept the kinetic energy under control as soon as certain equations entered that table. These examples show why a calculation can need many more equations.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Even hundreds of constraints in a proposed energy test can admit every possible answer. This rules out using early agreement as a stopping rule in that setting. How long to keep adding tests remains open.

The counterexample allows every trial energy in a system of hundreds of constraints. It identifies a failure of a proposed way to bound a quantum system.

## Connection to the release

Interpolation and convex positivity explain the failure. A theorem on sums of polynomial squares supplies the weight that restores convergence.

## Proof and calculations

A polynomial substitution creates enough zeros to set the highest moments while preserving strict positivity. The remaining equations reduce to radial averages. Testing the energy again with a radial weight gives bounds at higher levels.

Exact arithmetic checks the projected positive matrices, the low moments within one millionth of the kinetic endpoint, all rows in operator order and the full moment matrices in a second example.

[Read the argument](../../studies/virial/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies modular matrix inverses for cubic interpolation and derivative independence, the sextic identity, the lower endpoint calculation and the trace algebra.

* [Virial.lean](../../formal/Virial.lean) — `nodeCertificate`, `evenCertificate`, `oddCertificate`, `schurIdentity`, `energyCompatibility`, `cyclicNull`, `traceNull`, `endpointResidual`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The counterexamples use the specified degree cutoffs. Extra equations can change the outcome. The convergence result gives no practical estimate of the number of levels needed and excludes traps whose leading form vanishes in some direction.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
