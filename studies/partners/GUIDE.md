# What entanglement survives when we keep just two particles?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#partners) · [Full paper](../../docs/papers/partners.pdf) · [Source](../../studies/partners/paper.md) · [Lean](../../formal/Partners.lean)

**84 · Quantum dynamics · Significant · 13/20** · Research draft awaiting independent review

The rates are leading coefficients of log₂(1/h) for positions and momenta with independent Gaussian classical limits. At four bodies, with the same classical laws, one can arrange either vanishing entanglement or growth faster than any one prescribed sublogarithmic rate at a countable list of times. A separate collinear preparation gives almost one unit of rate for a chosen pair among any finite number of unequal masses.

## What we found

For one family of independent starting states, usable entanglement between any two particles grows logarithmically as the quantum scale shrinks. With a third particle present, the growth rate drops to one third. With four, the pair approaches a separable state. Another preparation preserves growing entanglement among any number of particles.

[OpenAI, Newtonian explosions and superlinear escape in the semiclassical limit, §12.5, pp. 84–86](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf)

**Written proof · Partial check**

Gaussian tests on regular trajectories check the reduced states. The asymptotic entanglement result assumes a particular preparation. Classical initial data alone do not fix the rate.

## Why it matters

Two particles can give correlated readings even if no quantum entanglement is left between them. Distillation tests what the two parties can recover after completely losing access to the other particles.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

Gives exact leading rates after other particles are discarded and shows why the same classical data can permit very different outcomes. The constructions assume ideal closed systems and specially prepared states.

The result separates shared classical readings from usable quantum entanglement and gives exact reduced-pair rates for a family with full Gaussian classical uncertainty.

## Connection to OpenAI · 31 Dec 2026

OpenAI’s Paper V distinguishes entanglement across a full system from what survives in a pair. We ask what two parties can distill after losing the rest, using the local derivatives of regular trajectories. We do not need an explosion theorem.

## Proof and calculations

The classical tangent flow reveals which narrow quantum observables can be read by the pair alone. A decomposition over the discarded particle gives a matching upper bound with three bodies. A separate orbit design tunes spectator velocities to preserve two transverse correlations.

Checks exact tidal matrices, Gaussian partial transposes on six regular trajectories, 36 finite register bounds and solutions of the original bracket equations for 3, 6 and 12 unequal masses.

[Read the argument](../../studies/partners/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves finite register variance, the three-dimensional skew factorization, the spectator bracket and velocity cancellations, and a postselection estimate over rational numbers.

* [Partners.lean](../../formal/Partners.lean) — `from_point_formula`, `bell_deficiency`, `skew_factorization`, `symmetric_residual`, `bracket_cancellation`, `collinear_slope`, `collinear_root`, `postselection`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These are existence results for pure product inputs under ideal Newtonian motion in three dimensions. The many-pair construction can use rare components and many copies. No laboratory noise threshold or universal rate for arbitrary preparations is claimed.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
