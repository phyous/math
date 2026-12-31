# Can a few spare lines make a power grid hard to optimize?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#radial) · [Full paper](../../docs/papers/radial.pdf) · [Source](../../studies/radial/paper.md) · [Lean](../../formal/Radial.lean)

**27 · Power engineering** · Research draft awaiting independent review

Many grids use a single route from the substation to each home. A few extra cables let the operator switch between routes. A crowded cable wastes more power per home. Balancing those loads can require getting many choices right at once.

## What we found

We showed how a grid with few spare lines can hide a hard search problem. Even with identical cables and homes, picking switches to waste the least power can encode finding a group of people who all know each other.

## Why it matters

A 2026 paper asked whether counting extra lines could make exact optimization tractable. Our result gives planners a reason to look for additional structure before promising a fast exact answer.

## Connection to the release

Independent. It uses conservation of current, a sum of squares and a construction from discrete optimization.

## Proof and calculations

Build a grid with one long branch to each hub. The extra cost of unequal currents on these branches overwhelms any possible saving elsewhere. The only low-loss settings then correspond one for one to consistent labels on an arbitrary pattern of pair constraints.

All 4,096 small systems of pair constraints give the expected solution counts. The separate electrical test computes losses for every one of 3,723 spanning trees on two small grids.

[Read the argument](../../studies/radial/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the squared-current decomposition on each network layer, the integer tag constraint and the equality of all positively weighted label copies from the two moment equations. The graph reduction is in the paper.

* [Radial.lean](../../formal/Radial.lean) — `layer`, `penalty`, `guard`, `variance`, `nonneg`, `equalCopies`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a parameterized hardness theorem for the standard squared-current model. It applies in the worst case and leaves room for fast practical algorithms and approximations. It assumes no voltage or line-capacity constraints.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
