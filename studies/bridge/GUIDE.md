# When does counting light’s scattering events mislead a detector?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#bridge) · [Full paper](../../docs/papers/bridge.pdf) · [Source](../../studies/bridge/paper.md) · [Lean](../../formal/Bridge.lean)

**37 · Radiative transport · Significant · 14/20** · Research draft awaiting independent review

Two photons can scatter equally often and travel very different distances. Earlier work predicted the shape of long return paths. We prove a joint limit for the paths and escape angles at a specified first-return count. The resulting estimate for distant receivers holds from zero absorption through any bounded range of positive absorption.

## What we found

In a uniform scattering medium, a common shortcut predicts too little reflected light overall but too much at a distant detector. For fixed positive absorption the overestimate grows exponentially with distance. We prove the return law that explains the reversal.

[Zeller, Sections 2 and 3.6 and six questions in Appendix B](https://arxiv.org/abs/2603.10147v1)

**Written proof · Numerical test**

Three samplers and a transport calculation test the proposed limits. Conditioning on a first return and passing to long paths require the written probabilistic argument.

## Why it matters

A method calibrated on total reflected light can err in the opposite direction for a detector far from the source. The discrepancy is a ratio of small signals in the far field.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The proof connects return paths to a uniform estimate for distant detectors. It explains how a count approximation can reverse the direction of the error. The path shape and gamma law were known, and the model assumes a uniform medium.

This proves the later excursion prediction at exact counts, resolves six asymptotic questions in the original study and corrects a count-dependent absorption claim.

## Connection to the release

The depth becomes the distance of a three-dimensional Brownian bridge from its starting point. Lateral motion has a separate limit, which determines the spread of returning light.

## Proof and calculations

Read the ending in reverse, attach a surviving walk to each end and use a local limit theorem in the middle. A change in the probabilities of flights extends the result to absorbing media.

Compares three samplers with an independent calculation of return probabilities through 5,000 flights. A separate angular solver checks the exit directions and absorption constants.

[Read the argument](../../studies/bridge/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Five statements verify the cyclic cut criterion and uniqueness, a reciprocal weighting identity, removal of one exponential factor and the paired covariance sign for rational inputs.

* [Bridge.lean](../../formal/Bridge.lean) — `minimum_cut`, `unique_cut`, `conditional_closure`, `residual_factor`, `strict_angular_pair`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model uses exponential flight lengths in a homogeneous half-space. It excludes internal reflection and does not cover a simultaneous limit toward perfectly forward scattering. The numerical estimates become noisy at high anisotropy.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
