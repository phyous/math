# How fast can a gas simulation forget a collision?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#scatter) · [Full paper](../../docs/papers/scatter.pdf) · [Source](../../studies/scatter/paper.md) · [Lean](../../formal/Scatter.lean)

**153 · Gas dynamics · Minor · 9/20** · Research draft awaiting independent review

After two particles collide, a simulation on a grid can only send them off in certain directions. We compared the fading of two patterns in their motion, one tied to stress and one more detailed. The grid mixes these patterns, so we first remove from the detailed one the parts that belong to stress or stay constant. What remains exposes the limits of a physically allowed probability rule. We found exactly which settings break the continuous limits, and proved that the effect disappears as the directions fill the sphere evenly.

## What we found

We checked 75 velocity grids used to model collisions. On five, which are only three distinct shapes, one pattern can fade faster or slower than continuous scattering allows. The pattern is a fourth-order signal without its constant and stress parts.

**Conditional extension · Exact certificate**

Exact interval pieces certify three exceptional grid shapes. The extension to large grids uses additional number theory. The rates concern only one projected collision pattern. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

Simulation designers can tell whether a target pair of rates is possible before tuning collision probabilities. Even two grids with the same number of directions can give very different limits.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Exact feasible intervals flag three grid shapes violating continuum relaxation limits and show when they recover. The rates apply only to a projected pattern within one collision block.



## Connection to the release

The finite boundaries and convergence are unconditional. A stronger prediction for how quickly the boundaries converge uses the proposed Riemann hypotheses via Shubin’s cap variance estimate.

**[Riemann hypotheses for automorphic functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

Shubin’s variance theorem assumes the classical Grand Riemann hypotheses for standard GL(2) and Dirichlet L-functions over the rationals. These give powers of the number of directions for the rates of convergence on large squarefree shells.

[Full source map](../source/APPLICATIONS.md#scatter) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We turn the question into a set of inequalities and certify the best values over a continuous range of settings. To see what happens on finer grids, we build positive rules near the most extreme scattering angles and bound the errors from sampling them.

Exact arithmetic certifies 2,022 pieces of the upper boundaries for 75 eligible squared radii through 100. Three indices go below the lower continuum limit. Two go above its upper limit. They represent three distinct shapes after rescaling.

[Read the argument](../../studies/scatter/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks both moment bounds for rational probability rows of any length, harmonic identities and the weighted inequality for a dual certificate. Python verifies the finite intervals. The limit theorems are written proofs.

* [Scatter.lean](../../formal/Scatter.lean) — `substitution`, `discrepancy`, `variance`, `endpoint`, `rowBounds`, `dualBound`, `rise`, `plateau`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

One equal-mass collision block with symmetric probabilities and exact stress decay. The rates do not describe the raw fourth-order signal, which on a grid still contains constant and stress parts. We have no direct bound on the viscosity of a whole gas.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
