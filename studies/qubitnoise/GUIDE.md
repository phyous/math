# Can random noise make two quantum states look easier to tell apart?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#qubitnoise) · [Full paper](../../docs/papers/qubitnoise.pdf) · [Source](../../studies/qubitnoise/paper.md) · [Lean](../../formal/Qubitnoise.lean)

**134 · Quantum information · Minor · 9/20** · Research draft awaiting independent review

A second proposed score, for failure to commute, rises from 1.224 to 1.288 even with only a 2 percent chance of flipping phase and a smaller eigenvalue of 0.001. We characterize every qubit channel that permits an unbounded increase in either score.

## What we found

One proposed score says yes. A random phase flip raises it from 0.93 to 1.80 for two nearly pure qubit states. The apparent increase can be arbitrarily large.

[Meunson and Deesuwan · conjecture 15](https://arxiv.org/abs/2606.31205)

**Written proof · Numerical test**

High-precision evaluation tests the phase-flip counterexample. The unbounded increase follows from taking a limit at nearly pure states for two specific proposed scores.

## Why it matters

The amount of useful information cannot increase when the same noisy operation is applied to both preparations. This test shows why the proposed score can mislead, even at orders close to one.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

A qubit phase flip defeats both proposed monotonicities and a channel classification locates unbounded failures near purity. This excludes two candidate scores from some uses in quantum inference.

A two-state counterexample reverses a proposed information inequality. The violation can grow without bound, and a second example needs only a 2% phase-flip probability.

## Connection to the release

Matrix order bounds the increase. The determinant of a channel output and the spectral weight of a two by two matrix show how closely a fixed channel approaches that bound.

## Proof and calculations

An almost pure state can keep its tiny eigenvalue under noise while a nearby state loses its purity. A spectral projection measures how much of this mismatch enters the score.

A direct 108-digit matrix calculation checks both effects, complete and partial dephasing, amplitude damping and a measurement followed by state preparation.

[Read the argument](../../studies/qubitnoise/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies determinant and projection identities and the rational inequalities in a finite example. The spectral and asymptotic arguments are on paper.

* [Qubitnoise.lean](../../formal/Qubitnoise.lean) — `pure_input_determinant`, `phase_floor_identity`, `off_diagonal_weight`, `finite_certificate`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The examples concern the cumulant-based scores of Meunson and Deesuwan. The gains grow without limit only as the allowed states approach purity. The classification treats one qubit.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
