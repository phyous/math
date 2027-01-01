# Can quantum motion be predicted through a gravitational collision?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#rebound) · [Full paper](../../docs/papers/rebound.pdf) · [Source](../../studies/rebound/paper.md) · [Lean](../../formal/Rebound.lean)

**32 · Quantum collision dynamics · Significant · 14/20** · Research draft awaiting independent review

The result handles any finite series of isolated pair encounters in the plane or in space. Smooth measurements before and after admit an expansion to every even order in reduced Planck’s constant. For a planar potential proportional to the negative inverse power of distance, only powers 2 − 2/k for integers k from two up allow universal prediction from the incoming semiclassical law.

## What we found

In the semiclassical limit we can follow probability through isolated collisions of two moving bodies. In the plane, for some other force laws, two preparations with identical incoming data can leave in different directions.

[OpenAI, Newtonian explosions and superlinear escape in the semiclassical limit, §1.4 and Theorem 4.6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf)

**Conditional extension · Partial check**

The code checks regularizing maps and classical orbits. The quantum propagation is a written proof. The negative examples concern planar two-body data at zero energy. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

A recent theorem describes probability when a gravitational system flies apart in finite time. It left open what happens to mass arriving at a collision at finite positions.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

The transport proof follows probability through isolated encounters of moving bodies. It extends work on fixed centers. The planar counterexamples concern recovery from the incoming measure alone. In space the result treats Newtonian attraction.

A probability law for isolated collisions closes a missing case of gravitational transport and a sharp planar criterion identifies when the same initial information can give two different outcomes.

## Connection to OpenAI · 31 Dec 2026

OpenAI’s propagation paper left the fate of probability reaching a finite collision open. A regularization in space and time gives the continuation for isolated pairs. An additional result about later escape uses that paper’s theorem.

## Proof and calculations

A change of space and time turns the singular interaction into a smooth equation. Matching observations at both ends recovers the ordinary motion. A separate weighted estimate identifies the momentum law at the collision.

Checks 140 polynomial Laplacians, 108 exact operator products, 32 Fourier comparisons and 12 nearly radial return orbits.

[Read the argument](../../studies/rebound/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies rational identities for the two coordinate maps, their differential metrics and a general elimination argument for the endpoint expansion.

* [Rebound.lean](../../formal/Rebound.lean) — `complex_length`, `planar_radius`, `planar_metric`, `space_radius`, `zero_vertical`, `space_metric`, `prescribe_endpoint`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Other bodies must remain separated during each isolated encounter. The result assumes a particular quantum energy form, excludes triple collisions and gives no angular distribution at the instant of divergent momentum. An optional later escape conclusion uses a recent preprint.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
