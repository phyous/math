# How sharply can the energy of an exploding system be set?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#clockband) · [Full paper](../../docs/papers/clockband.pdf) · [Source](../../studies/clockband/paper.md) · [Lean](../../formal/Clockband.lean)

**19 · Semiclassical dynamics · Significant · 14/20** · Research draft awaiting independent review

An exact formula relates the narrowest energy spread to the distribution of starting points along individual trajectories. Even a small change in that distribution can multiply the cost by any factor while leaving all pair separation statistics unchanged.

## What we found

Two ensembles can have identical explosion times, classical energy and pair separations yet completely different energy resolution. One can keep a spectral peak on the scale of Planck’s constant. The other loses all probability from every window of that width.

[OpenAI, Newtonian explosions and superlinear escape in the semiclassical limit, §§1, 7 and 9](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/paper.pdf)

**Written proof · Partial check**

Finite spectral examples check the optimization. The classification assumes a classical ensemble with finite-time escape at a common energy. It does not construct such a trajectory.

## Why it matters

Extreme gravitational motion raises a quantum preparation question. Knowing when the system flies apart does not say how narrowly its energy can be concentrated.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Classifies every possible limiting energy spectrum and constructs pure states that realize each one. It resolves the fixed-law preparation problem and shows why timing alone cannot set an energy budget. Finite-scale errors are open.

An exact spectral classification turns a lifetime uncertainty bound into sharp preparation limits for a specified distribution of gravitational trajectories.

## Connection to OpenAI · 31 Dec 2026

The December paper gives a bound from the distribution of explosion times. We adapt its escape argument and keep track of individual trajectories to find the exact limits for each initial distribution.

## Proof and calculations

Moving lifetime intervals isolate coherent amplitudes on each trajectory. Narrow Gaussian packets on nearby paths then realize all allowable spectra while keeping the initial classical law fixed.

Rational calculations enclose five optimal probabilities. Independent quadrature and 35 two-orbit tests check the spectral bounds and sharp variance formula.

[Read the argument](../../studies/clockband/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the discrete time-window sum including its boundary correction, a finite rational form of the norm contraction and the scalar spectral enclosure.

* [Clockband.lean](../../formal/Clockband.lean) — `shift_mask`, `linear`, `single`, `integrate_mask`, `sq_nonneg`, `scaled_difference`, `contraction`, `enclose`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The analysis assumes finite-time escape without collision at a common classical energy. It supplies no error guarantee at fixed Planck constant. The needed escape estimate follows from an adaptation of a December 2026 virial argument.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
