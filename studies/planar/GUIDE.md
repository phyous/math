# What edge gives a thin metal cavity its lowest resonance?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#planar) · [Full paper](../../docs/papers/planar.pdf) · [Source](../../studies/planar/paper.md) · [Lean](../../formal/Planar.lean)

**74 · Electromagnetic resonance · Significant · 13/20** · Research draft awaiting independent review

Every shape attaining that leading cost must approach the semicircle’s slope law in an averaged sense. The analysis controls low modes using the full thickness map, with errors quadratic in slab width even at corners or closing edges.

## What we found

On a thin disk with fixed wall area, a semicircular rim minimizes the leading increase in squared resonant frequency as volume rises from zero. That increase is about 21.5% smaller than for a circular cylinder.

[Wang, Dimension reduction of the first solenoidal Maxwell eigenvalue, Theorem 1 and Corollary 2](https://doi.org/10.5281/zenodo.25743096)

**Written proof · Numerical test**

Independent eigenvalue calculations test the rim correction. The optimality claim is a leading-order limit for thin convex cavities with perfect conduction.

## Why it matters

Space and wall area can both be limited in a resonator. Two shapes that look like the same disk when flattened can still have different leading frequency costs.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Finds the best leading correction across all convex cavities, gives a rim design and saves 21.5% of the leading excess over a cylinder. The result applies near zero volume for ideal conductors. The global optimum is still open.

The first correction identifies a sharp edge design over the convex class and excludes sufficiently small volumes as counterexamples to the proposed global bound.

## Connection to the release

Weighted spectral theory converts Maxwell’s equations to a planar problem. Level sets, the isoperimetric inequality and variation of the height profile then determine the best leading cost among all convex cavities.

## Proof and calculations

Near the rim a thinner gap costs more electric energy but can save surface area. A sharp inequality balances the two costs, with equality along a semicircle. Integrating the field and estimating the reverse construction control the error in reducing from three dimensions.

A separate magnetic calculation allows variation across the gap. For 40 combinations of shape and volume it follows the predicted trends, with all five limiting ratios matched to within 0.002 at the smallest volume.

[Read the argument](../../studies/planar/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven lemmas verify algebra for the two spectral estimates, the edge energy and the sharp rim inequality.

* [Planar.lean](../../formal/Planar.lean) — `curlExpansion`, `edgeBalance`, `calibrationGap`, `logWeightBalance`, `calibration`, `inverseBound`, `lowCharge`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model assumes perfect conduction and convexity. The coefficient describes the limit at small volume. The exact optimizer at positive volume and the global problem with no volume constraint remain open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
