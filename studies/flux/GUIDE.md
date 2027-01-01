# Can one separation in a flow rule out an impending singularity?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#flux) · [Full paper](../../docs/papers/flux.pdf) · [Source](../../studies/flux/paper.md) · [Lean](../../formal/Flux.lean)

**21 · Fluid dynamics · Significant · 14/20** · Research draft awaiting independent review

Each singular time separated from the others by a diffusion time costs at least 34 in the record after its first diffusion time. For Type I breakdown in the fourth moment norm the signed and absolute cubic statistics both scale as distance squared. Under a recurring profile hypothesis the limiting curve determines a weighted radial spectrum.

## What we found

After an initial correction, a signed average of cubed velocity differences below 0.2 in the stated units guarantees one more diffusion time of smooth flow. Only one separation distance is needed.

[OpenAI · Navier–Stokes V, equations (1.6)–(1.7)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Written proof · Partial check**

Rational inequalities check thresholds and Fourier sums check normalization. The sufficient regularity test requires full-space integration, angular averaging and no forcing.

## Why it matters

Positive and negative velocity jumps can cancel. A common balance for turbulent flow still carries enough information to detect the approach to a singularity even when there is no extra energy loss.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

A signed statistic at one distance bounds the remaining smooth lifetime and counts separated singular events, even without extra energy loss. Recovering a spectrum needs the whole curve. A finite instrument aperture is outside the proof.

A deterministic test converts a signed third moment at one distance into a guaranteed future interval and a bound on the number of separated singular times.

## Connection to OpenAI · 31 Dec 2026

The fixed-viscosity test is independent of reported singularity constructions. Returning flow from Paper V motivates a second question about recovering what remains in an average over scales and directions.

## Proof and calculations

The two-point energy balance converts signed cubes into a positive frequency weight. Splitting each launch into a smooth component and a remainder gives a lifespan bound that can be integrated backwards from any singular time.

Rational bounds certify both thresholds. Exact Fourier calculations compare differentiated energies and all six cubic contributions on 48 overlapping field pairs.

[Read the argument](../../studies/flux/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Ten proofs check pieces of the energy and angular balances, the strain bound, a coefficient estimate and the lifespan maximization.

* [Flux.lean](../../formal/Flux.lean) — `energyDefect`, `angularReduction`, `strainDiscriminant`, `cubic`, `value`, `eliminate`, `derivative`, `strainBound`, `absorb`, `maximum`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The test is sufficient and requires unforced whole-space flow, directional averaging and a full-space integral. It leaves open whether singularities occur. The repeating example relies on unverified profile tracking from OpenAI's Paper V.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
