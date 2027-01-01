# How thin must a set be to leave room for an almost full ball?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#motions) · [Full paper](../../docs/papers/motions.pdf) · [Source](../../studies/motions/paper.md) · [Lean](../../formal/Motions.lean)

**06 · Symplectic geometry · Significant · 14/20** · Research draft awaiting independent review

In D dimensions it suffices that the Cartesian square of the set have zero (D−1)-dimensional Hausdorff measure. Every prescribed continuous motion of a compact set this thin can be followed arbitrarily closely with arbitrarily small Hofer length. A separate endpoint theorem gives the sharp box-dimension threshold for squeezing the set itself.

## What we found

In a phase-space ball, removing a sufficiently thin closed set still leaves room for symplectic copies of balls almost as large as the original. This holds even if the removed points accumulate on the boundary.

[Yann Guggisberg and Fabian Ziltener, nonbarrier conjecture, pages 9–10](https://arxiv.org/abs/2408.17444)

**Written proof · Partial check**

Integral and motion identities test examples. The nonbarrier result for every thin closed set uses the dimension and avoidance argument.

## Why it matters

Preserving the Hamiltonian structure usually limits how sets can move. The result proves a conjecture about when those limits still allow nearly all the space to be used.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Resolves the nonbarrier conjecture and gives both low-cost motion and endpoint squeezing tests. The exact width threshold for ball complements is still open.

The proof resolves the nonbarrier conjecture and allows arbitrary prescribed motions of thin compact sets at arbitrarily small Hamiltonian cost.

## Connection to the release

Hausdorff coverings make bad perturbations negligible, while tracking Hamiltonian values on the cell boundaries keeps the cost small.

## Proof and calculations

On each tiny cell subtract its intended translation, extend the remaining boundary motion inside a small ball and add the translation back. Small local adjustments then separate points that would otherwise coincide.

Checks a nonzero action period in 816 loop configurations, 240 exact nonlinear shear and translation pairs and 2,650 steps of the error estimates.

[Read the argument](../../studies/motions/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the dimension-step error budget, translation and residual bounds, and the compatibility of the explicit moving loop with a zero Hamiltonian value.

* [Motions.lean](../../formal/Motions.lean) — `dimension_budget`, `add_back`, `cell`, `loop_form`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Tracking is approximate and the velocities can be large. The dimension threshold for preserving the full width of the complement remains open outside the stated conditions.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
