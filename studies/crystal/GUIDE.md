# Why do extra electron states carry so little current?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#crystal) · [Full paper](../../docs/papers/crystal.pdf) · [Source](../../studies/crystal/paper/paper.tex) · [Lean](../../formal/Crystal.lean)

**134 · Condensed matter · Minor · 9/20** · Research draft awaiting independent review

A model crystal has two energies where the number of ways an electron can move shoots up. Many of those states are very slow. When we give faster states more weight, the two spikes disappear and we get the same finite value at both energies. A trace of the spikes remains in how fast the value changes.

**Written proof · Numerical test**

Dense sampling checks the limiting values at two energies. The cancellation is proved for the particular band and velocity weight.

## Why it matters

The formula gives a benchmark for software that estimates how electrons carry current.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Equal transport weights at two singular energies give a check for simulation code. This concerns one ideal lattice and omits the scattering needed to predict conductivity.



## Connection to the release

The calculation starts from a published crystal model and uses established geometry and integration.

## Proof and calculations

The paper derives the limit and its weaker singularity. The companion includes independent sampling and symbolic checks.

A separate calculation sampled 25,165,824 points in the model. Its narrowest energy window gave 0.00728449, close to the predicted limit of 0.00728707.

[Read the argument](../../studies/crystal/paper/paper.tex) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves exchange of the dispersive band factors, a plane-section factorization and a directional second-moment identity. The transport integral is in the paper.

* [Crystal.lean](../../formal/Crystal.lean) — `exchange`, `sheet`, `onPlane`, `isotropic`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Both analyses start with the same 12-site model. The result is a transport density. Real conductivity also depends on factors such as scattering.

Independent review of the argument, evidence and priority is pending.

[Original explainer](https://phyous.github.io/hyperkagome-transport/) · [Source snapshot](https://github.com/phyous/hyperkagome-transport/tree/048ac818688df34b741a292fbcae9e197178ff4f)
