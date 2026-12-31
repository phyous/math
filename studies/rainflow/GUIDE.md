# How much stress history does a fatigue monitor need to remember?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#rainflow) · [Full paper](../../docs/papers/rainflow.pdf) · [Source](../../studies/rainflow/paper.md) · [Lean](../../formal/Rainflow.lean)

**64 · Fatigue monitoring** · Research draft awaiting independent review

A small load cycle can finish inside a much bigger one. Even after many more readings, the monitor needs to remember which cycles are still open. We counted exactly how many histories a later reading can tell apart.

## What we found

A fatigue monitor with 4,096 stress levels needs 4,095 bits of history to track a quadratic wear model exactly. For a fixed convex replacement curve that can overestimate total wear by up to 1%, the minimum is just 176 bits.

## Why it matters

Engineers can choose how much history a controller keeps while limiting the error on nested load cycles, including unfinished ones.

## Connection to the release

Independent of the proposed math release. We use hysteresis, state counting and dynamic programming.

## Proof and calculations

We compress the open cycles into groups and prove that one carefully chosen next reading can distinguish any two different records. Then we find the least expensive way to approximate the wear curve with straight pieces.

The replay checks 255 families of states, compares 78,125 short histories to direct cycle counting and tries every small partition at five tolerances. Longer tests run the packed memory update.

[Read the argument](../../studies/rainflow/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves that descending tests identify the ordered memory vector for positive integer weights, and checks the chord error identity. The optimal state count and asymptotic analysis use written proofs.

* [Rainflow.lean](../../formal/Rainflow.lean) — `emptyResponse`, `top`, `identify`, `chord`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We start at the lowest level. The guarantee concerns a range-only fatigue model. The bit count excludes the program, temporary arithmetic and separate totalizer. It does not bound error against physical wear.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
