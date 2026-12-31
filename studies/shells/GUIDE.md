# Can a finer grid erase a directional bias?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shells) · [Full paper](../../docs/papers/shells.pdf) · [Source](../../studies/shells/paper.md) · [Lean](../../formal/Shells.lean)

**20 · Geometry and gas simulations** · Research draft awaiting independent review

Pick every dot on a sphere that lands exactly on a three-dimensional grid. Treat each dot as equally likely. In a gas simulation that looks like a fair way to choose where two particles go after a collision. A test based on the fourth power of direction shows the flaw. For 506,597 starting spheres we proved it persists even if you multiply the radius by any whole number.

## What we found

In a simulated collision, even an enormous grid can favor some directions. We proved that a specific bias survives every whole-number enlargement of more than half a million starting grids.

## Why it matters

A simulation that must reproduce this average exactly can change the weights on directions. Simply making these spheres bigger can never get the error all the way to zero.

## Connection to the release

Independent of the release. The proof uses the classical neighbor construction for lattices, Jacobi’s four-square formula and a parity argument.

## Proof and calculations

The proof separates the starting sphere from its scale. Counting neighboring grids gives an exact rule for how the bias changes. A parity argument prevents it from disappearing.

Two coefficient calculations agreed at a million starting indices and 78,497 odd primes. We also checked 1,992 instances by directly counting grid points.

[Read the argument](../../studies/shells/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the doubling identities and both nonvanishing cases for the recurrence at all exponents. Counting the rotated grids and checking the coefficient table are separate steps.

* [Shells.lean](../../formal/Shells.lean) — `doubleStep`, `parity`, `ramified`, `coprime`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Applies to equal-weight directions on integer spheres whose squared radius has squarefree part at most one million. The error may be tiny. Some larger starting cases remain open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
