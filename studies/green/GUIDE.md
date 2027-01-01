# How much geometry can one diffusion reading reveal?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#green) · [Full paper](../../docs/papers/green.pdf) · [Source](../../studies/green/paper.md) · [Lean](../../formal/Green.lean)

**20 · Geometric analysis · Significant · 14/20** · Research draft awaiting independent review

A weighted measurement of the region above the threshold gives comparable control. Both errors enter linearly, and smooth examples show why that power cannot improve.

## What we found

One tail probability for a diffusing particle stopped at a random time bounds how much volume can be missing from every smaller ball around its starting point. Equality at one level fixes the geometry of the whole space.

[Kim and Park, Rigidity and Volume Pinching for the Sharp Gradient Estimate in Positive Ricci Curvature, Theorem 1.1](https://arxiv.org/abs/2609.03739)

**Written proof · Examples only**

Computed radii and model geometries test scale dependence. The full interval conclusion follows by volume comparison under a lower curvature bound.

## Why it matters

Volume comparisons usually require geometric information. This result starts from the fraction of particles that end where a point source’s signal lies below a chosen threshold.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

One threshold controls volume errors across an interval of radii and links two kinds of measurements. It advances geometric comparisons, with practical use still dependent on idealized diffusion data.

One measured probability controls geometric volume deficits on a whole interval of radii. The theorem assumes an idealized law and a known Ricci bound.

## Connection to the release

Recent work on positively curved spaces bounds total volume from an average gradient error. The argument here uses one level of a screened signal to control local volumes in flat or negatively curved reference geometries.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Convert the signal to a distance in a reference space and bound its gradient. A flux calculation then compares the distribution of that distance with the reference distribution.

Checks 140 radius and curvature choices, surface perturbations and the sharp integral estimate. A nonradial example tests the differential identity at 36 points and the volume comparison at 24 scales and periods.

[Read the argument](../../studies/green/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven proofs check algebra and inequalities in the gradient estimate, the two comparisons, the volume bound and the treatment of the source singularity.

* [Green.lean](../../formal/Green.lean) — `bochner`, `traceObstruction`, `tailChange`, `excessChange`, `fromOneReading`, `absorb`, `cancelDrift`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The estimates assume a complete smooth space with a known lower curvature bound, an ideal point source and a known stopping rate. The probability is a population quantity. One particle alone cannot estimate it.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
