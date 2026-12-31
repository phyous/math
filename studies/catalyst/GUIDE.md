# How big does a tiny engine’s helper have to be before it saves any heat?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#catalyst) · [Full paper](../../docs/papers/catalyst.pdf) · [Source](../../studies/catalyst/paper.md) · [Lean](../../formal/Catalyst.lean)

**87 · Quantum thermodynamics** · Research draft awaiting independent review

Picture a microscopic heat engine with a helper that can occupy a few different states. Each cycle starts with the same hot and cold systems. At the end the helper must have exactly the same state it started in. The question is how much of the heat coming in could become work.

## What we found

We found the best possible efficiency for a helper with any given number of states. In one example, three states raise efficiency from half to two thirds. Even the best ten-state helper can’t improve on that. The next gain takes eleven.

## Why it matters

The calculation tells a designer when a larger helper is worth considering. It also puts a sharp limit on how much an imperfect reset can distort the result.

## Connection to the release

Independent. We used population ordering, directed flows and finite lists of energy differences.

## Proof and calculations

Any allowed operation moves probability between states. Since the helper comes back unchanged, those transfers form loops. The number of states limits how long a loop can be. We bound the efficiency of every loop and give a way to realize a best one with simple swaps.

We tried all 40,320 ways to permute eight joint states at each of three temperature settings. At one boundary the tempting extra gain moves no heat at all. The largest possible efficiency changes only after the temperature passes that boundary.

[Read the argument](../../studies/catalyst/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks rational inequalities for closed and open transfer paths and exact integer bounds for all four efficiency plateaus. The quantum model and graph decomposition are written proofs.

* [Catalyst.lean](../../formal/Catalyst.lean) — `strict_chain`, `closed_bound`, `open_bound`, `steps`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Two finite quantum systems start in thermal equilibrium with separate baths. The helper must return to its original state. We maximize efficiency, with no guarantee of useful power or an easy physical implementation.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
