# Can a flat liquid surface tell us how tension changes on a droplet?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#tolman) · [Full paper](../../docs/papers/tolman.pdf) · [Source](../../studies/tolman/paper.md) · [Lean](../../formal/Tolman.lean)

**54 · Interfacial thermodynamics · Significant · 14/20** · Research draft awaiting independent review

The model contains a term that vanishes on every flat profile. Its coefficient sets the leading curvature correction for spherical droplets. At 300 K, two trial lengths of −0.90 and −0.55 Å both pass a smallness check with ratios below 0.057 at five tested radii.

## What we found

Even liquids with the same bulk equation of state and the same energy for every flat interface can have opposite changes in surface tension when a drop curves. In the models here the leading change can have any magnitude.

[Fluctuation–dissipation framework for size-dependent surface tension · Burian et al.](https://doi.org/10.1063/5.0336709)

**Written proof · Numerical test**

Solving for droplets at finite radii tests the sign and scale. The nonuniqueness theorem constructs continuum models with identical planar energies and different curvature terms.

## Why it matters

The curvature correction affects the work needed to form a small droplet. A proposed way to infer it from fluctuations in homogeneous water would avoid measuring tiny curved interfaces.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Identical bulk and all planar energetics can yield any leading droplet curvature correction. The construction exposes a missing input in continuum inference without establishing the actual water value.

The result identifies an extra measurement needed to translate accurate bulk data into a curvature correction for droplet formation.

## Connection to the release

The coefficient missing from chemical and mechanical balance becomes visible in the second-order pressure shift. The resulting range for a given diagnostic tolerance is sharp because every value has a corresponding free-energy model.

## Proof and calculations

A divergence identity writes the energy above the flat minimum as a sum of squares. Exact solutions near both uniform phases give a branch of large drops. Differentiating their free energy gives the change in surface tension.

Eighteen spherical solutions give the predicted signs and magnitudes by two radius and energy tests. An independent square-gradient example checks 61 exact moments and 30 equilibrium solves.

[Read the argument](../../studies/tolman/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the algebra of the planar lower bound, stress divergence, spherical reduction, second-order balance, dividing surfaces and tolerance interval.

* [Tolman.lean](../../formal/Tolman.lean) — `stressKillsGradient`, `stressDivergence`, `radialEnergy`, `radialEquation`, `sectorSum`, `dividingSurface`, `calibration`, `ratioInterval`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The exact theorem concerns continuum energies and stationary droplets. The water calculation tests the diagnostic with stated pressure continuations. It does not determine the true value for water or invalidate the bulk fluctuation measurements.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
