# Can gravity measured in one plane reveal which side the masses are on?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#gravitylens) · [Full paper](../../docs/papers/gravitylens.pdf) · [Source](../../studies/gravitylens/paper.md) · [Lean](../../formal/Gravitylens.lean)

**64 · Inverse gravimetry · Significant · 13/20** · Research draft awaiting independent review

At a fixed inertial origin, use the highest angular harmonics of the potential through order 2n + 1 and their first two time derivatives. The complete list determines every velocity at generic positions and masses. With the lower orders supplied, 2n + 1 generic acceleration combinations handle all velocities, and n + 1 handle all radial velocities. For generic states, 7n + 1 scalar combinations in total suffice. Almost every layout of size 7n fails on an open set.

## What we found

Yes, up to turning the whole system over. For n interacting bodies in a generic state, n + 1 real readings of how the tidal pattern accelerates complete the reconstruction. One fewer can leave at least 2ⁿ⁻¹ distinct systems, even with every lower-order reading.

[OpenAI, Tidal observation and steering, Theorem 2.1 and pp. 6–8](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Tidal-observation-and-steering-in-the-Newtonian-N-body-problem-December-29-2026/paper.pdf)

**Written proof · Exact certificate**

Intervals certify competing fits in an example. The generic count uses mutual attraction and a dimension argument. A global reflection remains indistinguishable.

## Why it matters

Projecting gravity onto a plane hides each source’s height and can make even its mass ambiguous. Mutual attraction between the sources reveals which heights fit together. With enough readings this works even when all bodies are instantaneously at rest.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Mutual attraction resolves a separate mirror ambiguity for each body, even at rest. Sharp measurement counts and a stability proof give new design targets for inverse problems. The theorem requires an isolated system and ideal data.

The result recovers three-dimensional configurations at rest and sets sharp limits on acceleration measurements in a one-plane inverse problem where straight-path motion left independent mirror ambiguities.

## Connection to OpenAI · 31 Dec 2026

Prony reconstruction, Newtonian action and reaction, implicit functions and the geometry of quadratic forms identify which combinations of measurements determine a whole physical state.

## Proof and calculations

Harmonic moments separate the sources but leave one distance per body undetermined. The acceleration signal rules out incorrect distances by counting simultaneous constraints. At rest the proof recognizes varying the masses as the only flat family of its dimension in the local force data.

Certifies seven false four-body fits by interval arithmetic and a fixed-point argument, separates each by the fifth reading, verifies 42 exact differential ranks and recomputes the quartic determinant from the pair forces.

[Read the argument](../../studies/gravitylens/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the scale inequality and rank arithmetic, and gives two polynomial certificates over commutative rings excluding common projective roots in the characteristic-zero configuration test.

* [Gravitylens.lean](../../formal/Gravitylens.lean) — `speed_strict`, `consecutive`, `incidence`, `stationary`, `quartics`, `eliminate_x`, `eliminate_y`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This assumes a known number of positive point masses, Newtonian isolation and noiseless readings at one instant. A simultaneous mirror reflection and relabeling remain invisible. High-speed alternatives can have nearly indistinguishable normalized readings. No instrument performance is inferred.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
