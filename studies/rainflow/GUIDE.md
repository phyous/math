# How much stress history does a fatigue monitor need to remember?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#rainflow) · [Full paper](../../docs/papers/rainflow.pdf) · [Source](../../studies/rainflow/paper.md) · [Lean](../../formal/Rainflow.lean)

**147 · Fatigue monitoring · Minor · 9/20** · Research draft awaiting independent review

A small load cycle can finish inside a much bigger one. Even after many more readings, the monitor needs to remember which cycles are still open. We counted exactly how many histories a later reading can tell apart.

## What we found

To track every change in a wear model within a one-sided 1% tolerance, any deterministic monitor needs at least 920 bits of history at 4,096 stress levels. Just 176 bits suffice for the same guarantee on the running total.

[Kalmár-Nagy et al. · discrete Preisach memory](https://arxiv.org/abs/1709.06960)

**Written proof · Examples only**

Small grids check state distinguishability. The lower bound on memory for each increment uses a family of histories and is not known to be tight.

## Why it matters

A monitor that stays within 1% on the total can overstate one step by 11%. A controller that acts on each new reading needs a different memory budget.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

A change in the quantity being monitored can raise the required memory in a discrete wear model. The separation is useful for design, but the 920-bit bound leaves the exact approximate memory cost open and has no device benchmark.

A lower bound for all deterministic monitors separates the memory needed for individual changes from the cost of keeping the running total accurate. The upper and lower bounds have the same leading growth rate for updates.

## Connection to the release

Independent of the proposed math release. We use hysteresis, state counting and dynamic programming.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Two load histories cannot share a memory state if the same later readings require conflicting answers. We count a large family of such histories. Grouping nearby cycle sizes gives a matching leading growth rate.

The continuation test compares 304,045 pairs of histories over small grids. It also checks 58,504 pairs from the lower bound. Other tests check ordered segment storage, cycle counting and the optimized curve.

[Read the argument](../../studies/rainflow/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves that descending tests identify the ordered memory vector for positive integer weights, and checks the chord error identity. The optimal state count and asymptotic analysis use written proofs.

* [Rainflow.lean](../../formal/Rainflow.lean) — `emptyResponse`, `top`, `identify`, `chord`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We start at the lowest level. The guarantee concerns a range-only fatigue model. The bit count excludes the program, temporary arithmetic and separate totalizer. It does not bound error against physical wear.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
