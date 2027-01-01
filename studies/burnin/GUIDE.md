# Can a sampler look settled long before it is ready?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#burnin) · [Full paper](../../docs/papers/burnin.pdf) · [Source](../../studies/burnin/paper.md) · [Lean](../../formal/Burnin.lean)

**81 · Markov chain mixing · Significant · 13/20** · Research draft awaiting independent review

The proof tracks how much of the noise from earlier steps survives in each direction. In a separate example we can pick a starting point so the average after ten steps is correct while the variance is still too small.

## What we found

Yes. Even a sampler started at the most likely point can remain far from equilibrium for a time that grows with dimension, then get close in a much shorter interval. We prove this for a dense random model and two families of nonlinear models.

[When Do Unadjusted Langevin Algorithms Mix Abruptly? · Papagiannouli, Romito and Settecasi](https://arxiv.org/abs/2612.45645v1)

**Written proof · Partial check**

Finite products and grid calculations test contraction estimates. The limiting delay is established for a structured family of nonlinear targets.

## Why it matters

Throwing away the first part of a simulation only works if we wait long enough. Tracking a few averages can miss a small error repeated across many directions.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Mode starts still have logarithmic delays in dense random ridges, closing a nonlinear part of the cutoff conjecture. No general stopping test follows.

Proves abrupt mixing for the dense random model used to illustrate a December conjecture and gives a sharp uniform criterion for two other nonlinear families.

## Connection to the release

A bound on how quickly the transition can occur comes from a December paper. A lower bound on when it can begin uses Gaussian derivatives, noncommuting matrices and the positive determinant of a transition kernel.

## Proof and calculations

Use old random inputs to bound the spread at equilibrium even when directions change at every step. In other models compare three starting points or track lengths and directions separately.

Checks 15,625 exact products of contractions, 680 scalar moment comparisons on two grids and five random designs.

[Read the argument](../../studies/burnin/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a finite sequence of projection losses, two spectral estimates, a determinant identity, the weighted moment comparison and growth of ordered lengths. The probabilistic and asymptotic arguments are in the paper.

* [Burnin.lean](../../formal/Burnin.lean) — `pathSum`, `projectionLoss`, `square`, `expectedProjection`, `lowTrace`, `traceRatio`, `eigenvalueMass`, `noisyVandermonde`, `tangentCenter`, `weightedMoment`, `lengthGrowth`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a partial answer to a conjecture. The result concerns the algorithm’s own equilibrium and gives no stopping rule for one observed run. The random model has as many ridge directions as coordinates.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
