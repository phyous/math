# How late can the last delivery be if we send the farthest parcels first?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#dispatch) · [Full paper](../../docs/papers/dispatch.pdf) · [Source](../../studies/dispatch/paper.md) · [Lean](../../formal/Dispatch.lean)

**91 · Delivery scheduling** · Research draft awaiting independent review

Line up the parcels from farthest to nearest. Give each one to the drone that could finish it soonest, counting time it will spend on earlier trips. Any drone that can handle the first delivery can handle every shorter one. That order is what makes the guarantee work.

## What we found

We proved that a simple dispatch rule needs at most 57.74% more time than the best schedule, even with different drone speeds and ranges. The old guarantee allowed 61.81% extra time.

## Why it matters

The dispatcher can assign each trip to the drone that would finish it first. We show that the same guarantee used for unlimited range still holds when some drones can only handle nearby deliveries.

## Connection to the release

Independent of the math release. We round job lengths using the last late job in a chosen size range.

## Proof and calculations

We single out a late parcel of intermediate size. Rounding the other trip lengths around that point lets us compare the work the dispatcher assigned with what any schedule could fit before the deadline.

We checked all tie choices on 41,496 inputs. A two-parcel example breaks the guarantee when a drone that can fly the first trip is barred from the second.

[Read the argument](../../studies/dispatch/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We verify the core inequalities comparing greedy and optimal loads, including the two exceptional weights.

* [Dispatch.lean](../../formal/Dispatch.lean) — `indices`, `comparison`, `exceptional`, `finished`, `heavyGap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We answer a published question about the guarantee. The exact worst case remains open. Each trip serves one parcel and charging takes negligible time.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
