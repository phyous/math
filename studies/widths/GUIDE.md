# Can a small range of launch errors guarantee escape to infinity in finite time?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#widths) · [Full paper](../../docs/papers/widths.pdf) · [Source](../../studies/widths/paper.md) · [Lean](../../formal/Widths.lean)

**12 · Celestial mechanics · Significant · 14/20** · Research draft awaiting independent review

On bounded launch regions of bounded energy, the symplectic width of data reaching radius R by time T is at most a constant times T/R for sufficiently large R and R/T. The obstruction also holds when energy and angular momentum are fixed at regular values. Any open set of finite lifetimes would need a dense set of multiple collision ends even after isolated binary impacts are continued.

## What we found

No open range of initial conditions guarantees finite-time escape under Newtonian gravity. This holds for any number of positive masses, even if motion continues through isolated two-body collisions.

[OpenAI, Sharp phase-volume thresholds for Newtonian explosion and superhyperbolic escape, Theorem 1.1 and p. 2](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/paper.pdf)

**Written proof · Partial check**

Finite identities check local geometry. The new all-body exclusion of open sets needs the capacity estimate and the passage to escaping trajectories. No measure-zero result follows.

## Why it matters

A recent preprint reports positive phase volume of escapes for six or more bodies. Even if that holds, arbitrarily small changes in the launch could still prevent escape.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

The argument rules out open sets of finite-time escapes for arbitrary body counts and bounds the width of launch regions. Low body counts were already known. Positive measure remains possible.

The obstruction rules out stable finite-time escape for every number of Newtonian bodies and isolates the multiple collisions that a stronger global-existence obstruction would require.

## Connection to OpenAI · 31 Dec 2026

The virial identity and classical binary regularization turn rapid escape into a displacement problem. Symplectic energy bounds then rule out robust families of such flights.

## Proof and calculations

At a distant crossing, fast flight forces an exceptionally close pair. A single small Hamiltonian perturbation shifts every possible crossing outside its allowed momentum range. Continuing through an exact binary impact requires lifting the pair coordinates and shifting them with distinct weights.

Checks 260 exact weighted metrics, 72 close-cluster gradients, 192 root-coordinate identities and 24 section Jacobians, including a crossing exactly at the eleventh binary impact.

[Read the argument](../../studies/widths/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the arbitrary-length weighted cycle contradiction, section inequalities, regularized virial identity and root metric formulas.

* [Widths.lean](../../formal/Widths.lean) — `geometric_tail`, `no_cycle`, `separation_constants`, `section_uniqueness`, `section_transverse`, `binary_virial`, `root_metric`, `sphere_metric`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An open set combining escapes and multiple collisions remains possible under this argument. The width bound concerns a form of phase-space size different from probability. The proof does not rely on or verify the recent positive-volume claim.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
