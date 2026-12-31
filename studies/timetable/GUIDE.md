# Can you optimize a timetable without trying every tick?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#timetable) · [Full paper](../../docs/papers/timetable.pdf) · [Source](../../studies/timetable/paper.md) · [Lean](../../formal/Timetable.lean)

**45 · Public transport** · Research draft awaiting independent review

A train might have to leave 4 to 8 minutes after another arrives. A few such times can connect the rules for a much larger network. We show how to pin down those key times by testing combinations where some rules are met exactly. The remaining events can then be scheduled separately.

## What we found

We answered a published question about repeating schedules. If a fixed number of arrivals or departures touch every timing rule, the best timetable can be found in polynomial time, even with a very long repeat period.

## Why it matters

The algorithm checks combinations of tight timing rules. Making the clock more precise no longer forces a search through every extra tick.

## Connection to the release

Independent. We use graph decompositions, linear programming geometry and a counting reduction.

## Proof and calculations

An optimal lifted timetable has a tree of activities at their bounds. Short paths in that tree suffice to enumerate the key times. A separate reduction gives conditional limits on how much the search exponent can improve.

Two solvers agreed with exhaustive enumeration on 480 examples. A second check allowed half-ticks and fractional costs on 95 more networks. The large-period test used 102 events with a repeat period over a quadrillion ticks.

[Read the argument](../../studies/timetable/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the modular intervals that enforce allowed timing choices and the sum that bounds the search at each tree depth. The algorithm and conditional complexity proof are on paper.

* [Timetable.lean](../../formal/Timetable.lean) — `gap`, `choices`, `total`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

One common repeat period. The exponent grows with the network structure, so a large network with many independent timing constraints can still be hard. The matching lower bounds assume a standard hypothesis about computation.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
