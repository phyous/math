# What parts of an asteroid’s gravity can a perfect flyby still miss?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#flyby) · [Full paper](../../docs/papers/flyby.pdf) · [Source](../../studies/flyby/paper.md) · [Lean](../../formal/Flyby.lean)

**81 · Space geodesy** · Research draft awaiting independent review

Two asteroids can have the same mass and spin inertia and still pull differently on a spacecraft. We found cases where their pull is identical at every point of a flyby, even with perfect instruments. If the asteroid turns at a known constant rate, the spacecraft samples more of the gravity pattern and the exact ambiguity disappears in a finite model.

## What we found

On one noncircular flyby past a stationary body, 27 of 121 independent combinations in a degree-ten gravity model can be completely invisible. Any known uniform spin removes this exact ambiguity in ideal continuous data.

## Why it matters

We can separate blind spots caused by the path from signals too small to measure. In one slow-spin example a gravity difference is suppressed by more than a hundred billion times.

## Connection to the release

Independent of gln. We use Kelvin inversion, polynomial divisibility and analytic continuation of Kepler time.

## Proof and calculations

A change of coordinates turns the flight path into a polynomial curve. We can write down every gravity difference that vanishes on that curve. Rotation adds an angle that no finite polynomial in the position along the orbit can reproduce. That extra variation forces every invisible coefficient to vanish.

At degree ten one flight path detects 94 of 121 combinations. A second coplanar arc raises the number to 118. A known nonzero spin raises it to 121 for one arc. Exact arithmetic verifies these counts, and a slow-spin case shows how small the remaining signal can be.

[Read the argument](../../studies/flyby/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the orbit polynomial, a harmonic degree-five witness, the rotating residual and slow-spin suppression arithmetic.

* [Flyby.lean](../../formal/Flyby.lean) — `curve`, `rotation`, `harmonic`, `smallTurn`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Full acceleration or derivative tensors on prescribed Kepler arcs and a finite multipole model. A spacecraft’s tracking data may contain much less information.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
