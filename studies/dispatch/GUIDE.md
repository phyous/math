# How late can the last delivery be if we send the farthest parcels first?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#dispatch) · [Full paper](../../docs/papers/dispatch.pdf) · [Source](../../studies/dispatch/paper.md) · [Lean](../../formal/Dispatch.lean)

**141 · Delivery scheduling · Minor · 9/20** · Research draft awaiting independent review

Line up the parcels from farthest to nearest. Give each one to the drone that could finish it soonest, counting time it will spend on earlier trips. Any drone that can handle the first delivery can handle every shorter one. That order is what makes the guarantee work. Chandran, Gajjala, Mehra and Rahul proved the 61.81% bound for drones in 2024 and asked whether it could be improved.

## What we found

Sending the farthest parcels first never needs more than 57.74% extra time, even when drones differ in speed and range. Kovács proved this ceiling in 2010 for unlimited range. We proved that it survives range limits, where the old guarantee was 61.81%.

**Written proof · Examples only**

Exhaustive ties test small cases. The proof extends Kovács’s constant to expanding eligibility. Trial-based machine packing has a different guarantee.

## Why it matters

The argument narrows the worst-case guarantee for the farthest-first rule, from 61.81% overhead to 57.74%. It does not tell a warehouse which scheduling method is fastest in practice.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The extension answers the LPT question and reduces the overhead bound from 61.81% to 57.74%. It transfers a known constant to a wider model. It does not compare running times or show a field benefit.



## Connection to the release

Independent of the math release. We round job lengths using the last late job in a chosen size range.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

We single out a late parcel of intermediate size. Rounding the other trip lengths around that point lets us compare the work the dispatcher assigned with what any schedule could fit before the deadline.

Checks every tie choice on 41,496 inputs, then tests larger examples with ratios approaching 1.5 and verifies the rounding bounds on a rational grid.

[Read the argument](../../studies/dispatch/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We verify the core inequalities comparing greedy and optimal loads, including the two exceptional weights.

* [Dispatch.lean](../../formal/Dispatch.lean) — `indices`, `comparison`, `exceptional`, `finished`, `heavyGap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This extends Kovács’s LPT bound to expanding eligibility. It leaves the best factor open. We also give counterexamples to the trial-success assertions for two other algorithms, which use different rules.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
