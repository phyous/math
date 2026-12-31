# Why can a search for a repeating quantum motion slow down as the system grows?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#scar) · [Full paper](../../docs/papers/scar.pdf) · [Source](../../studies/scar/paper.md) · [Lean](../../formal/Scar.lean)

**99 · Quantum dynamics** · Research draft awaiting independent review

The algorithm looks for a quantum state that returns to its original motion. After a short time step, it replaces the new state with the nearest simple one at the target energy. Allowing every site to change independently reveals a small twist that takes a long time to remove.

## What we found

In a ring of quantum spins, the hardest small error for a search to fix is a twist spread around the ring. The search smooths it like heat spreading out. Doubling a long ring takes about four times as many steps to halve the error.

## Why it matters

Testing a search on a small repeating pattern can hide its slowest error. The formula predicts how much work to budget when the search lets every spin move independently.

## Connection to the release

Independent. We used local spin algebra, unitary evolution and bounds on the accumulated projection error.

## Proof and calculations

We calculate how far one step leaves the space of simple states. Neighboring errors with nearly equal values leak very little. The rotating terms cancel over many steps, giving a heat equation estimate that holds uniformly over time and ring length.

For a six-site chain we applied the full 729-dimensional evolution. The hardest infinitesimal error fell by half after 8,874 iterations at step size 1/80. The leading formula predicted 8,872.28.

[Read the argument](../../studies/scar/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks bond and amplitude identities, rational leakage inequalities, finite summation by parts and a scalar contraction identity. The uniform operator estimates are proved in the paper.

* [Scar.lean](../../formal/Scar.lean) — `pair`, `oscillation`, `leakage`, `summation`, `contraction`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Local convergence in an idealized product-state version of ScarFinder on one spin-one model. The timing law describes infinitesimal errors. It gives no guarantee for random starts or approximate tensor calculations.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
