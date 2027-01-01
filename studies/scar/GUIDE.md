# Why can a search for a repeating quantum motion slow down as the system grows?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#scar) · [Full paper](../../docs/papers/scar.pdf) · [Source](../../studies/scar/paper.md) · [Lean](../../formal/Scar.lean)

**157 · Quantum dynamics · Minor · 9/20** · Research draft awaiting independent review

The ScarFinder algorithm of Ren and coauthors looks for a quantum state that returns to its original motion. After a short time step, it replaces the new state with the nearest simple one at the target energy. Its authors report runs that converge and say they have no proof. We prove a rate for an idealized version close to a known answer. Allowing every site to change independently reveals a small twist that takes a long time to remove.

## What we found

In an idealized search on a ring of quantum spins, the slowest tiny error is a twist spread around the ring. With very short steps the search smooths it like heat spreading out. Doubling a long ring takes about four times as many steps to halve the error.

**Written proof · Examples only**

A six-site evolution tests the slow mode. Identifying the limiting decay rate uses a small-step argument for an ideal ring.

## Why it matters

The published convergence test on this chain repeats a two-site pattern, which cannot show the slow twist. The formula says what to expect in the ideal case when the search lets every spin move independently.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Doubling the ring can quadruple the time to remove a small twist. This gives a stress test missed by two-site simulations, but the proof needs infinitesimal errors and very short steps.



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

Tiny errors only, near one known repeating motion of one spin-one model, with steps of at most 1/80 in the model’s time units. The search is idealized. It keeps simple states with every site free, evolves them exactly and controls the energy exactly. The result gives no guarantee for random starts, longer steps or approximate tensor calculations.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
