# How noisy can a current through one narrow lane get?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#current) · [Full paper](../../docs/papers/current.pdf) · [Source](../../studies/current/paper.md) · [Lean](../../formal/Current.lean)

**21 · Nonequilibrium transport · Significant · 14/20** · Research draft awaiting independent review

Among 15 low-energy configurations, 14 support a conducting cycle and one is isolated. The exact slow switching rates predict the current statistics, including the transition back to linear response at extremely small bias.

## What we found

Particles that cannot pass and only repel one another can produce arbitrarily large current noise, even as both the drive and a positive mean current stay fixed.

[Gu and Zhang, Upper Bounded Current Fluctuations in One-Dimensional Driven Transport Systems, Eq. (1)](https://arxiv.org/abs/2412.14293v3)

**Written proof · Exact certificate**

A certified seven-site instance violates the proposed ceiling. The unbounded family at fixed mean current also needs the rate estimates in the proof.

## Why it matters

A proposed upper limit would let an experimenter bound the fluctuations from two averages. Repulsion alone can trap the particles for long periods between bursts of transport.

**Potential impact 14/20** · Research 3/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

A seven-site example rules out a proposed universal limit on current noise even with fixed drive and throughput. It also predicts how long experiments could miss the excess. The example needs a particular form of repulsion.

A seven-site model rules out a proposed universal noise ceiling even with fixed drive, fixed throughput and no external gate.

## Connection to the release

Graph structure controls the current paths. Probability and spectral theory turn rare switches between them into quantitative fluctuations.

## Proof and calculations

Stationary tree weights and the cost of leaving a blocked state force the noise to diverge. A two-dimensional spectral calculation then gives the prefactor and the observation time needed to see the effect.

A full interval solve at affinity 2 and energy scale 20 gives a noise ratio between 75,113 and 75,114 times the conjectured ceiling. With affinity 0.001 and scale 24 the ratio is already above two.

[Read the argument](../../studies/current/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Lean checks all 128 configurations, the low-energy graph, the four adjacent escape configurations at height one and bounded descent paths for every excited state.

* [Current.lean](../../formal/Current.lean) — `groundLevel`, `groundEdges`, `escapeGate`, `uniformExit`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The construction uses a pronounced shoulder in a decreasing pair potential. It leaves the specific ballistic, ordinary exclusion and charged-channel calculations intact.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
