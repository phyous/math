# Can a falling observer hear a computer run forever?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#horizon) · [Full paper](../../docs/papers/horizon.pdf) · [Source](../../studies/horizon/paper.md) · [Lean](../../formal/Horizon.lean)

**124 · Mathematical relativity · Minor · 9/20** · Research draft awaiting independent review

We also construct a continuation that admits no further continuous extension. Two fixed events there allow trips of arbitrarily long duration, but no single computer can run forever and report back. This separates two versions of a question posed by Etesi.

## What we found

In the proposed collapse, a falling observer can receive signals from infinitely many stages before crossing the horizon. Every computer starting at a fixed event has a common upper bound on the time it can spend while still able to report to that crossing.

[OpenAI, Vacuum gravitational collapse I, §3 and Appendices Gb–Gf, Am–An](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf)

**Conditional result · Partial check**

The time bound is a geometric comparison. Applying it to a vacuum collapse assumes the proposed spacetime. The maximal extension also changes the equations beyond the horizon. This result relies on a premise we have not established. Its Advance score is capped at 2/4.

## Why it matters

One proposal for going beyond Turing machines gives a remote computer infinite time to work while the observer waits only a finite time. Seeing an endless sequence of signals is weaker. An accelerating computer would still need a way to deliver a reliable answer.

**Potential impact 9/20** · Research 2/4 · Practice 0/4 · Advance 2/4 · Reach 1/4

The argument distinguishes arbitrarily long available journeys from one infinitely long computation. Its application to two conjectures requires the proposed collapse geometry and a specified class of extensions.



## Connection to OpenAI · 31 Dec 2026

We use the two chamber clocks, the whole-horizon signals and the exclusion of endpoints at the shrinking tip in the proposed collapse. A theorem of Galloway, Ling and Sbierski controls what a larger spacetime could add.

## Proof and calculations

Integrating the shrinking local clock scale bounds even accelerated paths. In the added region two coordinates can only increase. Each path uses up part of that budget when it crosses, but a different path can cross earlier.

Exact tests compare angular costs on 1,320 spherical and 2,320 anisotropic paths. They include null motion and different ways of allocating the same travel budget.

[Read the argument](../../studies/horizon/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six proofs check the rational partition identity, optimal timing and a family of arbitrarily long trips in the added region. The spacetime arguments remain written proofs.

* [Horizon.lean](../../formal/Horizon.lean) — `identity`, `nonnegative`, `constant_speed`, `duration`, `optimum`, `arbitrarily_long`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The application assumes OpenAI’s proposed vacuum geometry. The bound at a crossing holds in vacuum. Our maximal example changes the metric beyond the horizon and imposes no field equation there. We do not rule out an accelerating machine or demonstrate a halting oracle.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
