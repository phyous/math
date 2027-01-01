# How many sky readings reveal a new crease?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#crease) · [Full paper](../../docs/papers/crease.pdf) · [Source](../../studies/crease/paper.md) · [Lean](../../formal/Crease.lean)

**86 · Geometric optics and inverse problems · Significant · 13/20** · Research draft awaiting independent review

For five derivatives the optimal fixed-design error falls as the sample count to the power −3/4, compared with −4 for sequential placement. Both stop improving at a scale set by the reading error to the power 3/5. Detecting a crease above a small threshold takes only a double logarithm of the required precision.

## What we found

In the local model, detecting a new crease can take far fewer readings than measuring it. With five smooth derivatives and exact readings, doubling the sample budget cuts the error scale by a factor of 16 when each reading guides the next.

[OpenAI, Vacuum gravitational collapse VI, §19.9.3 and equation (19.36)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-VI-Black-hole-formation-and-the-concealment-of-vacuum-singularities-December-30-2026/paper.pdf)

**Written proof · Partial check**

Exact constructions test how a local feature hides between samples. The sharp rates assume known crossing direction and a prescribed smoothness class.

## Why it matters

A proposed collapse geometry ties the growth of horizon area to a crease in the sky’s last arrival times. The same sampling problem determines how much material a new shock has captured in a model of cosmic structure.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Separates the cost of detecting a crease from measuring its strength, with sharp sampling rates for optical cuts and shock mass. It assumes a known viewing direction and unlimited computation. Real sky observations have not been tested.

Sharp query bounds separate detecting formation from measuring an extended crease and quantify the gain from adaptive measurement for two physical models.

## Connection to OpenAI · 31 Dec 2026

OpenAI’s collapse paper gives the local minimum over rays and the area law. We use convex duality and polynomial interpolation to find how accurately samples determine the jump and, in a separate model, the mass captured by a shock.

## Proof and calculations

The hidden set of momenta is convex. A sampling disk just outside it recovers derivatives on its boundary. A finer final pass near each tip matches the lower bound from invisible changes along the arc.

Exact polynomial bounds show how a crease evades entire columns of measurements. Twenty-seven independently mapped material polygons match the captured-mass formula to relative error below one part in ten million.

[Read the argument](../../studies/crease/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six lemmas check the auxiliary curvature identity, quartic remainders, endpoint discrepancy bound, calibration monotonicity and localization powers.

* [Crease.lean](../../formal/Crease.lean) — `integratedCurvature`, `quarticExposure`, `secantBalance`, `elasticity`, `endpointLayer`, `centerResolution`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The sharp rates are for a local class of optical potentials with a known crossing direction, point samples and unrestricted computation. The black hole interpretation relies on a proposed spacetime construction. The hard examples are optical models.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
