# Can you optimize a timetable without trying every tick?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#timetable) · [Full paper](../../docs/papers/timetable.pdf) · [Source](../../studies/timetable/paper.md) · [Lean](../../formal/Timetable.lean)

**55 · Public transport · Significant · 14/20** · Research draft awaiting independent review

A train might have to leave 4 to 8 minutes after another arrives. A few such times can connect the rules for a much larger network. We show how to pin down those key times by testing combinations where some rules are met exactly. The remaining events can then be scheduled separately.

## What we found

If a fixed number of arrivals or departures touch every timing rule, the best timetable can be found in polynomial time, even with a very long repeat period. This answers a question that Lindner and Reisch left open in 2022.

[Original question · Lindner and Reisch](https://doi.org/10.1007/s10951-021-00719-1)

**Written proof · Examples only**

The tight spanning tree goes back to Nachtigall. The new step bounds how much of it each table must remember. Lower bounds on the exponents assume sparse ETH.

## Why it matters

The algorithm checks combinations of tight timing rules. Making the clock more precise no longer forces a search through every extra tick.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Short paths in a classical tight tree make optimization polynomial for each fixed cover size or tree depth, even with a huge period. The exponent grows with the parameter. There is no demonstrated speedup on rail data.



## Connection to the release

Independent. We use graph decompositions, linear programming geometry and a counting reduction.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

An optimal lifted timetable has a tree of activities at their bounds. Short paths in that tree suffice to enumerate the key times. A separate reduction gives conditional limits on how much the search exponent can improve. The wider tree-depth version is now written out with its correctness argument, and it agrees with two independent programs.

Two solvers agreed with exhaustive enumeration on 480 examples. A second check allowed half-ticks and fractional costs on 95 more networks. The large-period test used 102 events with a repeat period over a quadrillion ticks. All steps can reach their length bounds at the same time. A separate program checks that example through depth 14.

[Read the argument](../../studies/timetable/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the modular intervals encoding the allowed time differences and sums the sharp path budgets over the chain. The algorithm and conditional complexity lower bounds are written arguments.

* [Timetable.lean](../../formal/Timetable.lean) — `gap`, `choices`, `total`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

One common repeat period. The exponent grows with the network structure, so a large network with many independent timing constraints can still be hard. The matching lower bounds assume a standard hypothesis about computation. We have not shown a speedup on a real railway network.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
