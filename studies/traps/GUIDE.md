# Where should four detectors go if the particle sometimes takes long jumps?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#traps) · [Full paper](../../docs/papers/traps.pdf) · [Source](../../studies/traps/paper.md) · [Lean](../../formal/Traps.lean)

**155 · Random walks · Minor · 9/20** · Research draft awaiting independent review

Four sensors monitor a grid where a particle moves randomly. Some steps can jump over a sensor, and the particle can also restart somewhere new. One layout minimizes average waiting time for all those possibilities at once in this model.

## What we found

On an eight-by-four grid with wraparound edges, eight of 35,960 layouts win for every jump pattern in our model. Put detectors on one color of a checkerboard so each square of the other color touches exactly one detector.

**Finite result · Exact certificate**

Complete enumeration certifies the eight winners on the small torus. The further construction assumes the specified movement rule and grid geometry.

## Why it matters

The same layout works even if the search keeps restarting or the detectors respond slowly. For ordinary steps it cuts the average wait from 9.73 time units for random placement to 6.5.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

In the grid example the optimal detectors cut the average wait from 9.73 to 6.5 across ordinary walks. The same layout handles a family of jumps, but the proof depends on a specially chosen density and uniform starts.



## Connection to the release

Independent. We combined graph spectra, positive hitting probabilities and an entropy bound on walk counts.

## Proof and calculations

Rewrite the average waiting time as an energy and bound it with a quadratic polynomial. This is a known method, used by Cohn and Kumar in 2007 for points that repel each other on a sphere. To reach equality, the detectors must cover one side of the grid exactly once. A separate count of ordinary walks shows that this placement also wins at every deadline for short steps.

All 35,960 placements on an 8-by-4 grid were checked. There are eight winners. On a 5-by-5 grid with the same four sensors the preferred layout changes with jump length, as confirmed by all 12,650 choices.

[Read the argument](../../studies/traps/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the polynomial gap and degree-count identities. The energy bound, coverage argument and interval comparisons are separate.

* [Traps.lean](../../formal/Traps.lean) — `remainder`, `residual`, `interpolation`, `degree`, `aggregate`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The theorem needs a uniform start, a regular graph and one detector for every 2d sites, where d is the number of neighbors of a site. We chose that density because the method gives an exact answer there. At a different density on a five-by-five grid the best layout changes with jump length. The result for every deadline covers ordinary steps only.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
