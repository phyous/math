# Can better sampling overcome the cost of tracing a vortex backward?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#vortex) · [Full paper](../../docs/papers/vortex.pdf) · [Source](../../studies/vortex/paper.md) · [Lean](../../formal/Vortex.lean)

**127 · Fluid dynamics · Minor · 9/20** · Research draft awaiting independent review

For a profile that repeats up to rotation, the proof gives sharp powers for ordinary and optimal sampling. It shows how rare the paths carrying most of the absolute signal are. A separate bound places a strict minimum on the average growth rate of strain.

## What we found

If a Navier–Stokes flow approaches a Type I singularity under the stated bound, backward paths with positive and negative contributions must nearly cancel. Even ideal changes of sampling probabilities then require a growing power of the inverse time remaining.

[OpenAI · Navier–Stokes V, equations (1.6)–(1.7)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Conditional result · Partial check**

Smooth model vortices test variance formulas. The lower bound for singular flows assumes a Type I event. Sharper exponents use a proposed returning example. This result relies on a premise we have not established. Its Advance score is capped at 2/4.

## Why it matters

Turbulence calculations have found rapidly rising sampling error when tracing vorticity. A few rare, large contributions could in principle be sampled more often. Opposing contributions leave a second source of error.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The proof separates rarity from cancellation for an ideal sampling method under a singularity hypothesis. No such flow is constructed, and the lower bound does not cover all numerical methods.

The proof distinguishes two mechanisms of large sampling error and bounds the one that even ideal independent importance sampling cannot remove.

## Connection to OpenAI · 31 Dec 2026

The general obstruction assumes a Type I singularity. The sharper exponents and rarity of important paths require the returning behavior reported in OpenAI’s Paper V. We have not verified that construction.

## Proof and calculations

A family of directions retaining one sign on every possible path would force one velocity component to vanish. Pressure and spatial decay rule that out. The resulting gain in absolute contributions can be iterated over shrinking scales.

Two smooth stretching vortices give exact ordinary and optimal variance. Independent quadrature and a radial moment equation check 24 stretch factors in each. A three-dimensional test checks all 81 gradient covariance entries and 500 ordered products.

[Read the argument](../../studies/vortex/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Nine proofs check the sign variance, a pressure test, the gain over long windows, iteration, moment comparison and algebra from the finite examples.

* [Vortex.lean](../../formal/Vortex.lean) — `signVariance`, `horizontalTest`, `radialEigenvalue`, `secondMoment`, `gain`, `manyWindows`, `compare`, `concat`, `tangent`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The statements assume a finite-time singularity and a Type I bound in a finite spatial norm. The returning example relies on unverified profile tracking from OpenAI's Paper V. The cost concerns independent likelihood-weighted paths, with no lower bound on other algorithms.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
