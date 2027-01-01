# How slowly can forces decay before a spin chain loses its gap?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#powerlaw) · [Full paper](../../docs/papers/powerlaw.pdf) · [Source](../../studies/powerlaw/paper.md) · [Lean](../../formal/Powerlaw.lean)

**03 · Quantum many-body physics · Significant · 16/20** · Research draft awaiting independent review

Every sorted ring excitation changes by at most a factor exponential in the error strength. On the infinite line the ground state stays unique and the entire positive spectrum changes by at most a constant times the strength in logarithmic distance.

## What we found

For translation-invariant spin rings with a unique, uniformly gapped ground state, pair forces decaying faster than inverse square by any fixed power allow weak disorder of the same decay. At inverse square a fixed arbitrarily weak field can make the gap vanish in the limit under the half-ring cutoff.

[Li and Zou, long-range question on p. 5](https://arxiv.org/abs/2611.06528)

**Written proof · Examples only**

Exact finite examples test state reconstruction, the spectral filter, and the endpoint instability. They do not establish the area law, locality or infinite-chain argument.

## Why it matters

An error on every bond can add up to a large operator even when every term is tiny. A uniform relative bound controls how all excitation energies move as the chain grows.

**Potential impact 16/20** · Research 4/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The argument extends gap stability to entangled power-law chains and controls the entire spectrum under weak disorder. It gives a sharp decay threshold for the ring convention and a route to studying gaps between excited bands. The allowed disorder strength is qualitative.

A threshold theorem answers a long-range stability question for entangled spin chains and controls internal spectral gaps under spatially irregular perturbations. The constants are qualitative.

## Connection to the release

Li and Zou asked about extending gap stability to long-range forces. A two-copy construction and recent propagation estimates allow entangled reference states with power-law interactions.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Repairing finite intervals controls the cost of closing a ring. A filtered reconnection between two copies then bounds the sum of local changes produced by an excitation. Narrower energy filters turn that estimate into a comparison valid on every state.

Exact checks cover noncommuting reconnections, frequency projection, a correlated length register, 64 matrix units and 85,293 colorings of small rings.

[Read the argument](../../studies/powerlaw/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyPowerlaw.select checks extraction from weighted energy and local-bias estimates. StudyPowerlaw.separated checks a finite atomic separation inequality. Neither checks the quantum or thermodynamic arguments.

* [Powerlaw.lean](../../formal/Powerlaw.lean) — `select`, `separated`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

All sufficiently long rings must have a simple uniform gap. The negative example uses a specific cutoff, discarding spans at least half the circumference. The proof uses recent locality estimates and gives no numerical disorder budget.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
