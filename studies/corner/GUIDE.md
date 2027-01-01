# How accurately can a simple set of directions stand in for every possible rotation?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#corner) · [Full paper](../../docs/papers/corner.pdf) · [Source](../../studies/corner/paper.md) · [Lean](../../formal/Corner.lean)

**06 · Numerical integration · Significant · 14/20** · Research draft awaiting independent review

Think of checking how a model looks from every possible angle. Some carefully chosen rotations can give exactly the same average as trying them all. We worked out how far one widely studied family of samples can go. Part of the answer was known. Heo and Xu settled three dimensions in 2001. Sawa and Xu, Bajnok, and Tanino and coauthors built many of the best rules. We add the upper limits in four or more dimensions and the missing rules in dimensions 25 to 27 and 46 to 52.

## What we found

For a family of symmetric unit quaternions, positive weights can average every polynomial in the rotation matrix entries through degree six. Some degree-seven polynomials always fail. This settles a 2025 question about the underlying sphere.

[Open question · Problem 6.1](https://alco.centre-mersenne.org/item/10.5802/alco.441.pdf#page=24)

**Written proof · Exact certificate**

A separating polynomial excludes degree fourteen in four coordinates. Lean rules out the ten moment equations. The symmetry reduction and the lift to matrix entries are written arguments.

## Why it matters

For calculations that average over orientations, our test tells you when adding more samples of the same shapes can never fix the error. We also give exact sample recipes at each limit.

**Potential impact 14/20** · Research 3/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

Four upper bounds and matching rules complete a classification and answer Problem 6.1 for all positive weights. This also limits rotation averages in the same family. It gives no minimum sample count.



## Connection to the release

Independent. We used symmetric polynomials, Gaussian moments and rational certificates.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

We found test formulas that give a negative average over the whole sphere while staying nonnegative at every permitted sample. No positive weights can repair that mismatch. Rules that reach the last possible degree, some known and some new, show that the limits are exact. A projection carries them to smaller dimensions.

Two sign tests verify the four obstructions. A separate power-sum calculation reconstructs all four rules and checks 74 projections exactly. Using the wrong radial power preserves total weight but fails at degree twelve.

[Read the argument](../../studies/corner/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Rules out all finite nonnegative solutions of the ten moment equations in four coordinates. Checks the four integer certificates and four constructions. The reduction to moments, projection and rotation argument are on paper.

* [Corner.lean](../../formal/Corner.lean) — `obstruction4`, `obstruction5`, `obstruction28`, `obstruction53`, `attain3`, `attain4`, `attain27`, `attain52`, `separated`, `obstruction`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Positive weights only. Rules with some negative weights can go further. Every sample point has nonzero coordinates of equal magnitude apart from at most one exception. The rotation result uses polynomials in rotation matrix entries. We do not minimize sample counts.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
