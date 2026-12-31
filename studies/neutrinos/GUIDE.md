# Can two neutrino beams look the same and barely overlap?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#neutrinos) · [Full paper](../../docs/papers/neutrinos.pdf) · [Source](../../studies/neutrinos/paper.md) · [Lean](../../formal/Neutrinos.lean)

**29 · Neutrino astrophysics** · Research draft awaiting independent review

Count neutrinos and antineutrinos moving through a small part of a simulated merger. One group fans out sideways and the other vertically. If we average only the directions, we lose that distinction. A table of how much the particles spread in each direction can recover it.

## What we found

In our example, neutrinos and antineutrinos have the same total count and average direction. Keeping just a few more numbers about their angular spread proves that over 87% of each distribution cannot be matched to the other.

## Why it matters

Merger simulations often discard directional detail. The bound shows when the saved numbers alone force a crossing, a signal used to flag possible rapid changes in neutrino flavor.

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
