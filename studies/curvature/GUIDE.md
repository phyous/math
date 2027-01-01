# When does smoothing a flame always slow it down?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#curvature) · [Full paper](../../docs/papers/curvature.pdf) · [Source](../../studies/curvature/paper.md) · [Lean](../../formal/Curvature.lean)

**70 · Flame propagation and homogenization · Significant · 13/20** · Research draft awaiting independent review

The derivative estimate holds at every strength above an exponentially small diffusivity and at every positive diffusivity outside the excluded set. A nonsymmetric three-wave example has exactly one positive crossing of the unsmoothed speed and a unique global maximum for every sufficiently weak amplitude.

## What we found

For a fixed analytic shear with inversion symmetry and a front direction satisfying a Diophantine condition, stronger curvature smoothing strictly lowers the modeled flame speed for every positive diffusivity, apart from an exponentially small set of weak flow amplitudes.

[Zhang and Cui, Does inversion symmetry restore slowdown?, pp. 1 and 13](https://github.com/DelicateNorman/weak-shear-curvature/blob/ac6b5407c0675fc64f5af740303eaf4fdce65778/proof.md)

**Written proof · Partial check**

The interval computation certifies one small speed difference. The exceptional-set argument controls the continuum of diffusivities for the specified shear and direction.

## Why it matters

A three-dimensional shear can speed up a flame under smoothing. Previous predictions for symmetric weak flow left a gap at extremely small diffusivity.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

The slowdown theorem reaches all diffusivities at once except on an exponentially small set of shear amplitudes. Analytic shears and a direction condition leave the full conjecture open.

This controls arbitrarily weak curvature effects for all but a set of small symmetric flow strengths of exponentially small total length and settles the crossing count in an open three-wave example.

## Connection to the release

Earlier expansions predicted slowdown at fixed diffusivity. Small-divisor estimates and complex differentiation here control the derivative simultaneously for every positive diffusivity outside an exceptional set of weak amplitudes.

## Proof and calculations

The argument follows the inviscid transport direction under changes of amplitude. A Fourier cutoff and a convergent iteration give a change of coordinates that supports a uniform complex-diffusivity estimate.

At amplitude 10⁻⁶, a direct Fourier interval calculation bounds the speed loss at diffusivity 10⁻²⁰ between 1.54794142 and 1.54794146 times 10⁻⁵².

[Read the argument](../../studies/curvature/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Five algebraic checks cover two Newton recursions, the complex multiplier, an excluded interval length and the residual inequality.

* [Curvature.lean](../../formal/Curvature.lean) — `truncatedStep`, `fullStep`, `resolventDisk`, `excludedSpan`, `residualBound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof assumes an analytic shear and a Diophantine direction. It does not settle whether the exceptional set can contain an actual failure of slowdown. The asymptotic threshold is unspecified.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
