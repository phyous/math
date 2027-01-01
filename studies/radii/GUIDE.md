# Can weighing a heavy star tell us how small a lighter star can be?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#radii) · [Full paper](../../docs/papers/radii.pdf) · [Source](../../studies/radii/paper.md) · [Lean](../../formal/Radii.lean)

**54 · Relativistic stellar structure · Significant · 14/20** · Research draft awaiting independent review

On one stable branch, compactness rises with central pressure and the largest logarithmic radius slope at each compactness is set by matter with sound speed equal to the speed of light. Across branches, a lighter stable star can be more than 31 times as compact as the most massive stable star. There is no universal upper bound on that ratio.

## What we found

We prove when the classical minimum-radius curve applies. In this fluid model a star of 1.4 solar masses sharing a stable branch with a star of 2 solar masses has a minimum radius of about 8.09 km. Across branches the sharp limit falls to 5.84 km, the value without the heavier star.

[Compactness · Rezzolla and Ecker](https://doi.org/10.21468/SciPostPhys.20.1.014)

[Maximum-compactness conjecture · Rezzolla and Ecker](https://doi.org/10.21468/SciPostPhys.20.1.014)

**Written proof · Exact certificate**

Interval arithmetic checks the two-dimensional sign lemma and radius brackets. The comparison theorem uses a model of causal fluids. A bound across masses requires a common stable branch.

## Why it matters

A precise mass is easier to obtain than a precise radius. Turning one star’s measured mass into a limit on another star’s radius requires knowing how the two equilibrium configurations are connected.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The proof identifies when a widely used radius limit is valid. Even smooth causal matter can violate the two-mass prescription across branches by an arbitrarily large factor as the mass fraction varies. Actual stellar matter is more constrained.

The result identifies the branch information needed to turn an observed heavy star into a sharp radius constraint at every lower mass.

## Connection to the release

A differential equation for the change in radius turns the two-star constraint into a local inequality. A power series with a proved tail bound covers the full two-dimensional comparison region.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

An equilibrium perturbation also solves the radial oscillation equation at zero frequency. Matching each pressure level to a second family of stars bounds the change in radius. A smooth low-density outer layer can separately support very massive, diffuse stars.

Interval arithmetic checks 31,997 boxes and brackets the two radius limits. Separate integrations test four two-branch examples and compare derivatives on 42 stars across six equations of state.

[Read the argument](../../studies/radii/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the determinant cancellations, slope and comparison identities, pressure conversion and an algebraic implication of radial stability.

* [Radii.lean](../../formal/Radii.lean) — `pulsationReduction`, `densityWronskian`, `densityJump`, `positiveCompactnessVariation`, `slopeField`, `chartDirection`, `linearPressure`, `comparisonForcing`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These are mathematical limits for spherical nonrotating perfect fluids with no imposed crust or nuclear density scale. The example uses an extreme density contrast. Perturbations follow the equilibrium pressure law, with rapid conversion at any internal jumps.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
