# What happens if a tiny engine’s helper comes back slightly changed?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#catalyst) · [Full paper](../../docs/papers/catalyst.pdf) · [Source](../../studies/catalyst/paper.md) · [Lean](../../formal/Catalyst.lean)

**103 · Quantum thermodynamics · Significant · 13/20** · Research draft awaiting independent review

Picture a microscopic heat engine with a helper that can occupy a few different states. Each cycle starts with the same hot and cold systems. If the helper comes back exactly as it was, there is a best efficiency for each helper size. Ruge Lin published a proof of that on 27 December 2026 for hot and cold bodies with two levels each. We prove it for bodies with any finite number of levels. Then we let the helper come back slightly changed. We find the most extra work that this can add in one stroke. That extra comes from using up part of the helper. The best efficiency can come with almost no work.

## What we found

A tiny engine can borrow a small helper. We found exactly how much extra work it can seem to give if the helper comes back slightly changed. We also extend Ruge Lin’s best efficiency for each helper size from two-level bodies to bodies with any finite number of levels.

**Written proof · Examples only**

Enumerated small engines test the penalty for changing the helper. The general statement idealizes one stroke and does not include the cost of restoring the helper.

## Why it matters

An apparent gain can come from using up a little of the helper. The formula gives the largest such gain in one stroke. At a fixed energy scale it grows in proportion to the number of helper levels minus one.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

A sharp penalty for imperfect catalyst return complements exact efficiency for arbitrary finite spectra, extending the two-level case. One stroke can yield little work and omits repair costs.



## Connection to the release

Independent. We used population ordering, directed flows and finite lists of energy differences. Lin used the same steps for two-level bodies.

## Proof and calculations

Any allowed operation moves probability between states. If the helper comes back unchanged, those transfers form loops, and the number of helper states limits how long a loop can be. We bound the efficiency of every loop and reach the best one with simple swaps. If the helper comes back changed, some transfers form open paths. We bound what each path can add and build an example that reaches the bound.

We tried all 40,320 ways to permute eight joint states at each of three temperature settings. We also checked an example with three-level bodies and one where the helper comes back changed. In the example shown, the best efficiency with nineteen helper states allows less than one hundredth of the work that the engine gives without a helper.

[Read the argument](../../studies/catalyst/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks rational inequalities for closed and open transfer paths and exact integer bounds for all four efficiency plateaus. The quantum model and graph decomposition are written proofs.

* [Catalyst.lean](../../formal/Catalyst.lean) — `strict_chain`, `closed_bound`, `open_bound`, `steps`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Two finite quantum systems start in thermal equilibrium with separate baths. The law for a changed helper covers one stroke, is exact for small changes and does not count the cost of repairing the helper. We maximize efficiency. The work at the best efficiency can be close to zero.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
