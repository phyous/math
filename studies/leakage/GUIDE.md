# How much of the future does a battery fleet need to know?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#leakage) · [Full paper](../../docs/papers/leakage.pdf) · [Source](../../studies/leakage/paper.md) · [Lean](../../formal/Leakage.lean)

**105 · Energy storage · Significant · 13/20** · Research draft awaiting independent review

Using a leaky store early can leave too little for a peak that the other stores cannot cover. Instead of sending the timing of every peak, a planner can send rounded totals for the energy used when each pair of stores changes priority.

## What we found

For a fleet with distinct loss rates, the number of forecast bits grows with the number of stores and how small an energy reserve we allow. It can stay fixed as the schedule gets longer. For two stores, four bits suffice with 6.25% extra energy in the faster-leaking store alone, and this is sharp.

[Zachary · assumptions before Eq. 1](https://arxiv.org/abs/2112.00102)

**Written proof · Examples only**

Small fleets test scheduling and advice messages. The sharp multi-store result assumes separate reserves, known rates and correct messages. It does not include charging.

## Why it matters

An operator could summarize a whole schedule with a few numbers about when to change priority. Longer schedules need no extra bits for the same guarantee.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Forecast messages can remain bounded as dispatch duration grows. Four bits are sharp in the stated two-store reserve example. Discharge-only operation, known loss rates and correct messages limit application.

With a reserve in each store and distinct leakage rates, the worst-case forecast length is determined up to a bounded number of bits. As the reserve shrinks, the leading term is the number of stores minus one times the base-two logarithm of the inverse reserve fraction.

## Connection to the release

Independent of gln. The proof uses linear programming prices, a crossing argument and a family of plans that exhaust every store exactly.

## Proof and calculations

The planner arranges one priority reversal per pair of stores. To sharpen the cost, the planner groups together times and amounts where two stores actually have to share a load. No more than one fewer such independent splits than the number of stores are needed.

Checks 16,502 two-store cases and 1,574 fleet schedules. A second method finds plans in 2,880 small instances and runs 8,640 trials. A further 400 tests cover the sharp forecast bound with two to six stores.

[Read the argument](../../studies/leakage/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the two-store exchange and separation inequalities, priority threshold arithmetic and the recovery of an early decision. The schedule construction and full controller proof are on paper.

* [Leakage.lean](../../formal/Leakage.lean) — `nonnegative`, `exchange`, `dominance`, `separation`, `threshold`, `noEarlyJump`, `waiting`, `greedyRate`, `noLoss`, `forcing`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Discharge only, known loss rates, fixed power limits and correct messages. The sharp leading term for arbitrary installations with more than two stores assumes each store receives a reserve. Constants can be large when loss rates are close.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
