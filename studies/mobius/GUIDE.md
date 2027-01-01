# Does a half twist change the odds of a path around a band?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#mobius) · [Full paper](../../docs/papers/mobius.pdf) · [Source](../../studies/mobius/paper.md) · [Lean](../../formal/Mobius.lean)

**141 · Statistical physics · Minor · 9/20** · Research draft awaiting independent review

On a Möbius strip, following the edge brings you back after two trips around the band. A loop along its center can close after one. Pruessner and Moloney measured the odds by simulation in 2003 and had no formula. Our counting rule keeps track of both kinds of loop, even if several separate loops survive the random cuts. We prove it for every mesh size. The percentages for a fine mesh are not proved. They require an unproved limit for the reflected counts.

## What we found

We found an exact way to count how often paths wind around a random wire mesh joined with a half twist. On a three-by-three grid the possible counts rule out a simple model of independent coin flips. For the proposed limit on a fine mesh, we prove that such a model works.

**Conditional extension · Partial check**

The winding count on a fixed mesh is exact. The continuum probability relies on the proposed reflected spectral limit. Simulation cannot supply that missing implication. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

A simulation can get the chance of at least one winding right while missing rare multiple windings. This gives a way to test the entire distribution.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

An exact winding-count algorithm tests a continuum distribution with predicted square wrapping probability 0.337. Simulations support the prediction, but the reflected spectral limit remains an assumption.



## Connection to the release

Independent of gln. The calculation combines a planar connectivity model with a proposed limit for reflected transfer matrices.

## Proof and calculations

The finite formula tracks how neighboring wires connect, then closes the mesh in reverse order. A product identity shows that every zero of the proposed limiting function is real and negative. In a finite grid, some zeros are complex. If the prediction holds, they must move arbitrarily far from zero as the grid grows.

Direct counts checked all 54,792 small configurations. Exact calculations on 36 rectangles tracked the zeros. In the tested squares of side three to eight the complex pair moved from 108 to over five million units from zero. We also checked 400,000 simulations and low-lying reflection signs through eleven rows.

[Read the argument](../../studies/mobius/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the reflecting recurrence transform at arbitrary width. The geometry of the loops and the scaling hypothesis are outside the formal proof.

* [Mobius.lean](../../formal/Mobius.lean) — `support`, `eigen`, `symmetry`, `eigenSum`, `initial`, `transform`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

On a square mesh the predicted chance of at least one winding approaches 33.7%, compared with 36.4% for a cylinder. Identifying the limit on the twisted band still needs an unproved formula for the limiting spectrum and reflection signs.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
