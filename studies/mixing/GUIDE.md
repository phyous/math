# When does a diffusing particle forget where it started?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#mixing) · [Full paper](../../docs/papers/mixing.pdf) · [Source](../../studies/mixing/paper.md) · [Lean](../../formal/Mixing.lean)

**144 · Probability · Minor · 9/20** · Research draft awaiting independent review

We find when three kinds of tests lose the initial signal. Total variation falls first, relative entropy later. Higher powers can stay large much longer because a tiny fraction of particles travel farther into the cusp. The paper gives sharp times and the transition between these tests.

## What we found

A particle starting high inside a narrowing cusp can take arbitrarily long to mix, even when the surface stays fixed. How long depends on the volume near the start and how heavily the test counts rare events.

[OpenAI, The arithmetic tensor curve VII, Theorem 1.2 and Corollary 10.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.pdf)

**Conditional extension · Partial check**

The simulation tests a killed cusp process. The full manifold mixing bounds assume spectral control. The cusp calculation survives independently of the proposed general application. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

Diffusion can look well mixed to a test based on ordinary probability while unusual paths still carry information about the start.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The explicit cusp law explains why rare paths affect high moments. Applying the sharp rates to the broader family requires a separate spectral input. The numerical comparison covers a simpler process.

An explicit dependence on local volume and on the distance measure gives sharp mixing rates even from arbitrarily thin parts.

## Connection to OpenAI · 31 Dec 2026

OpenAI reports the required spectral bound for congruence surfaces. The manifold estimates assume the bound explicitly. A three-punctured sphere supplies an unconditional sharp example. Grenfell’s graph results suggested the approach to the mixing windows.

## Proof and calculations

A local volume estimate and averages over geodesic spheres control ordinary paths. A wave equation bounds the contribution at the edge of the spectrum. The height in a cusp is a drifted Brownian motion until exit.

Compares 60 power norms, 12 total variation values and 12 information measurements with a solvable reflected model. A separate integration checks 42 height and time pairs before exit.

[Read the argument](../../studies/mixing/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Eight proofs check the radial comparison algebra, two resolvent steps, Gaussian exponents and weights in the transition to higher powers.

* [Mixing.lean](../../formal/Mixing.lean) — `radial`, `killedPower`, `reflected`, `hitTilt`, `shellTilt`, `normalizedTilt`, `localGreen`, `barrier`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Uniform estimates across manifolds require a precise spectral bound. The result for a fixed cusp needs no such bound. Applying the uniform estimates to all congruence surfaces depends on a recent claim we have not verified.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
