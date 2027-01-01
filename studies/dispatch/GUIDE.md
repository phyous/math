# How late can the last delivery be if we send the farthest parcels first?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#dispatch) · [Full paper](../../docs/papers/dispatch.pdf) · [Source](../../studies/dispatch/paper.md) · [Lean](../../formal/Dispatch.lean)

**108 · Delivery scheduling · Significant · 13/20** · Research draft awaiting independent review

Line up the parcels from farthest to nearest. Give each one to the drone that could finish it soonest, counting time it will spend on earlier trips. Any drone that can handle the first delivery can handle every shorter one. That order is what makes the guarantee work. Chandran, Gajjala, Mehra and Rahul proved the 61.81% bound for drones in 2024 and asked whether it could be improved.

## What we found

Sending the farthest parcels first never needs more than 57.74% extra time, even when drones differ in speed and range. Kovács proved this ceiling in 2010 for unlimited range. We proved that it survives range limits, where the old guarantee was 61.81%.

[Open question · Section 7](https://arxiv.org/abs/2407.16323)

## Why it matters

The dispatcher can assign each trip to the drone that would finish it first. The guarantee known for drones with unlimited range still holds when some drones can only handle nearby deliveries.

**Potential impact 13/20** · Research 3/4 · Practice 2/4 · Advance 3/4 · Reach 1/4

The proof answers a scheduling question by extending a known 57.74% overhead bound to drones with range limits. The earlier guarantee there was 61.81%. Faster methods exist under other assumptions, and the exact limit is open.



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

We answer a published question about the guarantee. The number 57.74% is not ours. The exact worst case for this rule remains open between 54% and 57.74%, with or without range limits. More complex methods can guarantee less extra time in some cases. Each trip serves one parcel and charging takes negligible time.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
