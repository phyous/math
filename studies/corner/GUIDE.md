# How accurately can a simple set of directions stand in for every possible rotation?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#corner) · [Full paper](../../docs/papers/corner.pdf) · [Source](../../studies/corner/paper.md) · [Lean](../../formal/Corner.lean)

**33 · Numerical integration · Significant · 16/20** · Research draft awaiting independent review

Think of checking how a model looks from every possible angle. Some carefully chosen rotations can give exactly the same average as trying them all. We worked out how far one widely studied family of samples can go. Part of the answer was known. Heo and Xu settled three dimensions in 2001. Sawa and Xu, Bajnok, and Tanino and coauthors built many of the best rules. We add the upper limits in four or more dimensions and the missing rules in dimensions 25 to 27 and 46 to 52.

## What we found

With positive weights, a common family of symmetric samples averages every degree-six rotation formula exactly, and some degree-seven formulas always fail. That answers a 2025 question of Tanino and coauthors. We also complete the limits in higher dimensions.

[Open question · Problem 6.1](https://alco.centre-mersenne.org/item/10.5802/alco.441.pdf#page=24)

## Why it matters

For calculations that average over orientations, our test tells you when adding more samples of the same shapes can never fix the error. We also give exact sample recipes at each limit.

**Potential impact 16/20** · Research 3/4 · Practice 2/4 · Advance 4/4 · Reach 2/4

The result settles a question about the highest degree a family of rotation averages can reproduce. It gives new sampling rules and a limit on their accuracy. The restriction to positive weights and a specific symmetry matters.



## Connection to the release

Independent. We used symmetric polynomials, Gaussian moments and rational certificates.

## Proof and calculations

We found test formulas that give a negative average over the whole sphere while staying nonnegative at every permitted sample. No positive weights can repair that mismatch. Rules that reach the last possible degree, some known and some new, show that the limits are exact. A projection carries them to smaller dimensions.

Two different tests certify the signs on continuous intervals. Four exact weight calculations reach the stated limits. A tempting alternative to the last test fails at a point between two values that both look safe.

[Read the argument](../../studies/corner/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks all four separating polynomials by exact integer subdivision and all four endpoint constructions by positive integer moment identities. Projection, symmetry and the interpretation for rotations use written arguments.

* [Corner.lean](../../formal/Corner.lean) — `obstruction4`, `obstruction5`, `obstruction28`, `obstruction53`, `attain3`, `attain4`, `attain27`, `attain52`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Positive weights only. Rules with some negative weights can go further. Every sample point has nonzero coordinates of equal magnitude apart from at most one exception. The rotation result uses polynomials in rotation matrix entries. We do not minimize sample counts.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
