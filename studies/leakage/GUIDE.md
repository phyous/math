# How much of tomorrow’s power demand do we need to know?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#leakage) · [Full paper](../../docs/papers/leakage.pdf) · [Source](../../studies/leakage/paper.md) · [Lean](../../formal/Leakage.lean)

**36 · Energy storage** · Research draft awaiting independent review

Imagine a battery and a flywheel. The flywheel loses energy faster, so spending it early makes sense. But the battery can only deliver so much power at once. We calculated how much flywheel energy has to survive for the peaks the battery cannot handle alone.

## What we found

For two energy stores that leak at different rates, one reserve target is enough to handle every demand a perfect forecast could cover. With only 16 possible messages, the sharp worst-case buffer is 6.25% of the faster-leaking store’s energy.

## Why it matters

A planner can replace the detailed demand forecast with one reserve target. Every extra bit in the message halves the worst-case energy buffer.

## Connection to the release

Independent. We combine a weighted allocation rule with a family of peak demands that force different first decisions.

## Proof and calculations

Reserve the weighted total of demand above the slow store’s power limit. Spend the rest as early as possible. Profiles that look identical at first but need different reserves later give a matching limit for every message count.

The replay compares the rule with 16,502 checks of the corners of feasible regions and tests 726 decisions against deliberately conflicting futures. A four-bit forecast always suffices with the stated 6.25% reserve.

[Read the argument](../../studies/leakage/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the weighted dispatch comparison for lists of any length and the inequality separating two demand profiles. The physical reduction and long-horizon argument are on paper.

* [Leakage.lean](../../formal/Leakage.lean) — `nonnegative`, `exchange`, `dominance`, `separation`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This guarantee covers every feasible sequence over arbitrarily long finite periods. It assumes known loss rates, discharge only and correct forecast categories. A particular site can need less.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
