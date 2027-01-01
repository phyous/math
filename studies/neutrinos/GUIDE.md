# Can two neutrino beams look the same and barely overlap?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#neutrinos) · [Full paper](../../docs/papers/neutrinos.pdf) · [Source](../../studies/neutrinos/paper.md) · [Lean](../../formal/Neutrinos.lean)

**181 · Neutrino astrophysics · Minor · 9/20** · Research draft awaiting independent review

We compare the part of two directional distributions that can be made identical while matching the stored measurements. The oldest symmetric case was already solved in quantum information. For equal total counts and equal flux lengths just 0.1 radians apart, the formula beats the triangle bound only above a flux factor of 0.9535.

## What we found

In our example, neutrinos and antineutrinos have the same total count and average direction. Keeping just a few more numbers about their angular spread proves that over 87% of each distribution cannot be matched to the other.

[Matsumoto · section 8.3](https://arxiv.org/abs/1311.4722v4)

**Written proof · Examples only**

Two methods agree for finite flux pairs. The ambiguity and recovery results are about exact angular moments in the specified transport model.

## Why it matters

Even perfect agreement in the total and the average direction can hide large differences in the spread across the sky. The example shows which extra measurements reveal them.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

An unequal-input formula extends a symmetric angular crossing bound, and independent pressures can force a mismatch above 87% in a test case. This diagnoses angular structure without predicting flavor dynamics.

Matsumoto already solved the symmetric example. The unequal-input formula and a pressure example are the narrower contributions. At small angular separations the symmetric formula only improves the triangle bound for very forward-directed flux.

## Connection to the release

Independent of the math release. The calculation uses intersections of balls and positive semidefinite matrices.

## Proof and calculations

Find the largest shared part compatible with three vector bounds. With pressure data, split the moment matrices into a shared contribution and two residuals. A decomposition into beams shows the bound can actually be attained.

The formula and a separate disk-intersection method agree on 420 flux pairs. The higher-moment example allows at most 12.237973% common mass. An explicit arrangement of beams reaches the bound.

[Read the argument](../../studies/neutrinos/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the equality-circle identity, an excess over the signed-moment bound and the rational pressure bracket. The geometric optimization and angular dynamics are outside Lean.

* [Neutrinos.lean](../../formal/Neutrinos.lean) — `circle`, `extraOverlapBound`, `capBracket`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A mathematical bound on an angular diagnostic. The examples are synthetic. A pressure estimate generated from an approximate model cannot certify the true radiation field without error bounds.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
