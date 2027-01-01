# Can a tiny update avoid a huge reshuffle of work?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#stepwise) · [Full paper](../../docs/papers/stepwise.pdf) · [Source](../../studies/stepwise/paper.md) · [Lean](../../formal/Stepwise.lean)

**37 · Online scheduling and migration · Significant · 14/20** · Research draft awaiting independent review

For each accuracy ε, there is a deterministic algorithm with makespan at most (1+ε) times optimum and migration at most f(ε)p on every arrival or departure of work p. The factor does not depend on machine count, speeds or job sizes.

## What we found

Yes. Even on machines of very different speeds, a scheduler can stay arbitrarily close to the best current finish time while limiting the work moved on each update to a fixed multiple of that update’s size.

[Fischer and Jansen, p. 2 and Theorem 10.1 (December 2026)](https://hexagonmath.org/abs/2612.05705)

**Written proof · Examples only**

Small placement and rounding tests exercise the update rule. The argument for any number of related machines also uses the large migration constants in the proof.

## Why it matters

A bound averaged over a long history can still permit a single small cancellation to trigger a costly reorganization.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

After a job changes, the amount of work that must move can be bounded independently of the number of machines, even at different speeds. The constants are large and efficient scheduling remains open.

The result removes the machine-count dependence from the guarantee for an individual update, resolving the question posed by Fischer and Jansen.

## Connection to the release

Concavity controls changes between rounds of offers. Integer optimization limits how far assignments move when their counts and capacities change.

## Proof and calculations

The scheduler compares assignments for overlapping groups of jobs. It handles small jobs through repeated offers, resolves conflicts by changing bounded sets of integer constraints and limits how many successive adjustments can affect any machine.

Checks 576 updates to the small-job calculation, enumerates 2,016 small placement problems and rounds 48 fractional joins by exact arithmetic. These are component tests.

[Read the argument](../../studies/stepwise/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Five theorems verify that prefix removal keeps each load below its cap and bounds discarded work over arbitrarily many intervals, given the input inequalities.

* [Stepwise.lean](../../formal/Stepwise.lean) — `prefixBounds`, `lastJob`, `oneStep`, `allSteps`, `retainedAndRemoved`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Existence only. The constants are very large and the proof gives no efficient running time. The machines have fixed speeds and each job must run on one machine.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
