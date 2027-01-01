# Which phase settings let one sensor recover every mode?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#orbitphase) · [Full paper](../../docs/papers/orbitphase.pdf) · [Source](../../studies/orbitphase/paper.md) · [Lean](../../formal/Orbitphase.lean)

**32 · Dynamical sampling · Significant · 14/20** · Research draft awaiting independent review

A sharp test decides which phase settings and sensitivities work in the infinite model. In a simulation with 128 modes and 512 readings, the golden angle reduced worst-case noise amplification by about 10 percent against the best of 100 shuffled grids. A tuned fixed step on the grid did slightly better still.

## What we found

Two explicit ways of spacing phases make a repeatedly normalized sensor stable at every feasible common sensitivity above one in a broad class of spectra. Independent random angles almost surely fail in the infinite model, even if the sensor is chosen afterward.

[Tian, Normalized Orbit Frames and Essential Spectrum, II, Proposition 3.1 and Theorem 4.3](https://arxiv.org/abs/2610.19545)

**Written proof · Partial check**

Finite phase designs test conditioning. The universal classification assumes a bound on spectral crowding. The simulations do not establish superiority over every tuned grid.

## Why it matters

A moving measurement can replace an array of sensors. The same decay rates and the same range of angles can allow stable reconstruction in one arrangement and make it impossible in another.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Classifies stable sensing for a broad class of spectra and gives two designs with optimal asymptotic density. One reduces noise amplification in a simulation, though a tuned grid slightly beats it at two sizes. There is no hardware test.

A sharp criterion for a fixed evolution gives two explicit sensor designs and a measured reduction in worst-case noise amplification on a simulated spectrum.

## Connection to the release

The proof adapts Tian’s kernel and matrix balancing methods and uses Seip’s interpolation criterion. Two classical low-discrepancy sequences attain the optimal density in the stated class.

## Proof and calculations

The exposure of each mode determines how rapidly the unnormalized sensor weakens. This gives the analytic norm needed for an interpolation theorem. A separate time-window estimate rules out independent phase choices even at very high mode density.

Checks 40 exact cumulative cutoffs, 200 prefix inequalities, 126 binary grids, 504 angular sums and nine finite designs against two sets of 100 random trials each.

[Read the argument](../../studies/orbitphase/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the exposure split, row and disk identities, monotone movement of mode weights, and binary reversal on aligned blocks of every size.

* [Orbitphase.lean](../../formal/Orbitphase.lean) — `row_moment`, `prefix_tilt`, `cumulative`, `disk_identity`, `rev_bound`, `aligned`, `distinct`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The classification limits how many modes share a decay scale. The random failure result allows arbitrary rates. Finite comparisons are numerical on a model spectrum with unit-normalized readings and no charge for signal amplification.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
