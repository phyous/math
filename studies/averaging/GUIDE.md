# Can one missed conversation cost more than a lost round?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#averaging) · [Full paper](../../docs/papers/averaging.pdf) · [Source](../../studies/averaging/paper.md) · [Lean](../../formal/Averaging.lean)

**67 · Distributed computation · Significant · 14/20** · Research draft awaiting independent review

Everyone starts with one number. Two people meet, replace both numbers by their average, and move on. We want exactly the same final number for everyone without knowing which meeting failed. A missed pair can leave two people out of step. Skipping an entire round keeps everyone in sync. The ten-round fault-free minimum is due to Shi, Li, Johansson and Johansson in 2016, and our factor multiplies their count. The doubling is the price of a fixed schedule with no feedback. If a pair could notice a miss and try again, one extra call would do.

## What we found

People average their numbers in pairs. A missed call changes nothing and nobody is told. With 1,024 people an exact average needs ten rounds (Shi and coauthors, 2016). Tolerating one missed pair takes twenty. If a failure skips a whole round, eleven suffice.

**Written proof · Partial check**

Short schedules test missed contacts. The sharp round count needs a lower bound for every fixed schedule in the no-feedback model.

## Why it matters

The two failure patterns need different schedules. A system that guarantees a whole round runs or skips together could use much less time to obtain the exact mean.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Proves exactly how unobserved missed pairings multiply the cost of exact averaging and why whole-round failures can cost less. The penalty relies on fixed schedules without feedback.



## Connection to the release

Independent. The argument uses linear maps and counting.

## Proof and calculations

We prove a deletion rule for updates that alter only one direction at a time. Any schedule that survives one missed pair can be split into two schedules that would each succeed on their own. For a missed whole round a different construction suffices.

Of 1,679,616 eight-call schedules on four people, 888 give the exact average even after any one call is skipped. We tested the splitting rule on every one and checked larger protocols against one and two losses.

[Read the argument](../../studies/averaging/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the arbitrary-length deletion bound from a redundancy condition and derives that condition from a rank-one response over rational coordinates. The round constructions are in the paper.

* [Averaging.lean](../../formal/Averaging.lean) — `extra`, `intact`, `sizes`, `first`, `residual`, `lower`, `rankOne`, `linearRule`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Every pair may meet in the numerical example. Schedules are fixed, each participant keeps a single value, and a missed call changes neither value. Retries and approximate answers are outside the model.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
