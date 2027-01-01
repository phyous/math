# Can an interface hide much larger entanglement fluctuations?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#turning) · [Full paper](../../docs/papers/turning.pdf) · [Source](../../studies/turning/paper.md) · [Lean](../../formal/Turning.lean)

**32 · Holographic entanglement · Significant · 14/20** · Research draft awaiting independent review

The reduced response still has a sharp upper bound. In units of the common central charge, divide capacity by squared entropy. Its excess above inverse transmission is bounded by 5.875185818… times the excess of inverse transmission above one. Smooth two-field walls approach the constant with a positive lower spectral gap.

## What we found

In a classical gravity model, two interacting fields can produce more than 2.8 times the fluctuation ceiling for one field. Changing how the fields respond to a disturbance can cross that ceiling while preserving the background, entropy and energy transmission.

[Qian, Entanglement capacity and entropy across conformal interfaces, §1.4 and Example 2.1](https://github.com/QingyunQian/OpenProblemHunter/blob/e8cdd173f2d021fc93f2fab101a7af0d76a31c5b/problems/PC-090143-conformal-interface-capacity/proof.md)

**Written proof · Exact certificate**

A finite rational inequality certifies the stated excess. The proof of the sharp multivariable ceiling uses the specified response and stability hypotheses.

## Why it matters

Entropy measures a mean. The capacity of entanglement measures its fluctuations. Whether the mean and energy transmission constrain those fluctuations is a test of how much information these observables contain.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Replaces a failed one-field extrapolation with a sharp bound for several fields. The continuum examples are stable in the reduced test. A dual quantum theory and nonlinear gravity solution remain open.

The result settles a proposed extension of a one-field ceiling in the coupled response equations and identifies the optimal replacement coefficient.

## Connection to the release

A spectral comparison bounds a coupled inverse operator. An explicit one-dimensional threshold solution gives the universal constant, and a weighted energy identity proves stability of the constructed backgrounds.

## Proof and calculations

Stability at the lowest angular frequency controls all frequencies. Turning the two-field trajectory over a short distance concentrates a normal mode, and an explicit potential keeps that mode stable while amplifying its response.

Exact arithmetic certifies a ratio above 2.8131 and encloses the sharp constant. Direct elimination independently checks 180 coupled finite systems, including both signs of the corrected response.

[Read the argument](../../studies/turning/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven lemmas verify the central resolvent and response algebra, the sign of a nonlocal term, the finite test and the last numerical inequality.

* [Turning.lean](../../formal/Turning.lean) — `resolventIncrement`, `nonlocalGround`, `contactResponse`, `finiteBalance`, `thresholdResponse`, `finiteResponse`, `finiteAmplification`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This proves a continuum response theorem for classical gravity with prescribed boundary conditions. The examples allow large potential derivatives. No nonlinear replica saddle, dual quantum theory or all-sector stability is established.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
