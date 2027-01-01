# Can a finer grid erase a directional bias?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shells) · [Full paper](../../docs/papers/shells.pdf) · [Source](../../studies/shells/paper.md) · [Lean](../../formal/Shells.lean)

**168 · Geometry and gas simulations · Minor · 9/20** · Research draft awaiting independent review

Pick every dot on a sphere that lands exactly on a three-dimensional grid. Treat each dot as equally likely. In a gas simulation that looks like a fair way to choose where two particles go after a collision. A test based on the fourth power of direction shows the flaw. For 506,597 starting spheres we proved it persists even if you multiply the radius by any whole number.

## What we found

Give each grid point on a sphere equal weight. The resulting directions miss an exact angular average for 506,597 starting radii and every whole-number enlargement of them. A parity rule lets one finite test cover infinitely many spheres.

[Bannai and Miezaki · section 7](https://arxiv.org/abs/1004.1520)

**Finite result · Exact certificate**

Two coefficient methods check the finite count. The upper cutoff matters for interpreting how often the test succeeds.

## Why it matters

A simulation that must reproduce this average exactly can change the weights on directions. Simply making these spheres bigger can never get the error all the way to zero.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

A parity test extends 506,597 finite checks to every square multiple using a classical identity. It does not bound the size of the averaging error or cover all larger starting cases.

The neighbor identity is a classical Hecke relation. The narrower contribution is the parity test together with a certified range of starting classes, which it extends to every integer enlargement.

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
