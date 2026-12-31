# Can a sensor send fresher news on the same battery?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#updates) · [Full paper](../../docs/papers/updates.pdf) · [Source](../../studies/updates/paper.md) · [Lean](../../formal/Updates.lean)

**22 · Wireless scheduling** · Research draft awaiting independent review

A sensor gets 20 chances to send a reading every 30 seconds. It can send a burst, then slow down. Or it can alternate one- and two-second waits. On a link that usually switches between working and failing every second, alternating cuts the average age of the reading by 54%.

## What we found

In a model of a flaky radio link, changing only the order of a sensor’s waits cut the average age of the receiver’s information from 2.78 seconds to 1.28. We calculated when this schedule is optimal.

## Why it matters

A sensor without a return channel can set its clock in advance. Our formula shows when a change in the cost of transmitting justifies reprogramming that clock.

## Connection to the release

Independent. The calculation uses the Markov property, balanced schedules and discrete convexity.

## Proof and calculations

The calculation turns the cost of lost packets into a sum over blocks of consecutive waits. Spreading the long waits evenly minimizes every term together. The paper gives the exact range of transmission prices for each mix.

We checked 4,016 schedules with two wait lengths and made 49,128 comparisons allowing other waits. We found a counterexample for strict deadlines. The best average can still mean more readings that arrive too late.

[Read the argument](../../studies/updates/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the finite-list identity for accumulated age, a residual square and inequality, and the rational identities for the displayed schedule and the order-independent channel. The infinite series and optimization proofs are in the paper.

* [Updates.lean](../../formal/Updates.lean) — `decompose`, `centering`, `residual`, `localBound`, `degeneracy`, `alternating`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The example uses a link that changes between working and failing with 90% probability per second. The full price formula allows two waiting times. A separate guarantee for constant periods permits all waits under nonnegative correlation. A deadline can favor a different order.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
