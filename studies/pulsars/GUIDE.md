# Can pulsars tell us the total strength of gravitational waves?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pulsars) · [Full paper](../../docs/papers/pulsars.pdf) · [Source](../../studies/pulsars/paper.md) · [Lean](../../formal/Pulsars.lean)

**35 · Gravitational-wave astronomy** · Research draft awaiting independent review

The arrival times of pulses from distant stars respond to gravitational waves. For a finite set of stars, two skies of different strengths can give the same timing correlations. We found the special arrangements that let us recover the total without assuming a shape for the sky.

## What we found

In a common timing model, three pairs of pulsars pointing in exactly opposite directions along three perpendicular axes can measure the total power from any sky. Without opposite pairs, even perfect measurements can miss some power.

## Why it matters

We can check whether an estimate of total power depends on the assumed sky map and which nearly opposite pairs cancel each other’s errors.

## Connection to the release

Independent of the math release. We use sphere polynomials, complex intersections and weighted projections.

## Proof and calculations

A complex intersection isolates each ordinary pair after the denominators are cleared. Only opposite pairs give a finite angular polynomial. A weighted projection constructs positive skies with the same signals whenever the desired average is outside that span.

For three pulsars, two positive model skies give exactly the same pair signals yet differ in total power by a factor of 8/7. Direct polarization calculations at 8,192 directions check the response formula.

[Read the argument](../../studies/pulsars/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks polynomial intersection and timing-response identities, including the displaced-pair formulas and the arithmetic for two skies with equal signals. The classification proof is in the paper.

* [Pulsars.lean](../../formal/Pulsars.lean) — `residue`, `intersection`, `opposite`, `det`, `den`, `means`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Expected cross correlations in the unpolarized Earth-term approximation. The bound applies to a specific balanced six-pulsar geometry. Noise, coherent pulsar terms and real survey performance are outside it.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
