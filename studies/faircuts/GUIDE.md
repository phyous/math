# How many handovers does a fair split of jobs need?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#faircuts) · [Full paper](../../docs/papers/faircuts.pdf) · [Source](../../studies/faircuts/paper.md) · [Lean](../../formal/Faircuts.lean)

**179 · Fair division · Minor · 9/20** · Research draft awaiting independent review

One person divides a row of jobs, the other chooses a share. We require a strong form of fairness. If someone would prefer the other share, setting aside any single job from their own must remove that envy. The exact worst-case handover count depends on the ratio of the two job sizes as judged by the divider.

## What we found

If one person treats each job as either one or three units of work, we proved that three handovers always suffice on a line and four on a loop. Sometimes every one is necessary. The other person can have different preferences.

[Pálvölgyi · Theorem 2.2](https://doi.org/10.37236/168)

**Written proof · Examples only**

Small instances check the number of cuts. The all-size guarantee requires the paper’s restrictions on job values and how work may be divided.

## Why it matters

The first person divides and the other chooses. The number of handovers depends on the relative weights of the jobs, even if the list is very long. Any envy disappears on setting aside any one task from the heavier share.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

A linear scan achieves the sharp cut budget on ordered two-value goods and chores. The guarantee is for two participants with one two-valued divider.

The exact cut count is for a specific ordered division problem introduced here. The general existence method is due to Plaut and Roughgarden. A necklace-splitting theorem already gives a closely related bound.

## Connection to the release

Independent. We count alternating runs and use a cyclic averaging argument.

## Proof and calculations

We choose the counts of heavy and light jobs, then scan a circular version of the list for an interval that comes close. A boundary argument saves one handover when needed on a line. Alternating job sizes give matching examples.

We tested 18,414 ordered cases and separately minimized the cut count over all divisions in 7,154 cases. Both tests include ratios between whole numbers. The paper also covers division of goods with the corresponding fairness condition.

[Read the argument](../../studies/faircuts/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the rounding, parity and boundary inequalities and the utility comparisons. The circular scan and cut-count argument are in the paper.

* [Faircuts.lean](../../formal/Faircuts.lean) — `rounded`, `circular`, `seam`, `split`, `gap`, `majority`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Two people, strictly positive additive values for the divider and any monotone chooser. With more than two values we give a bound which can exceed the two-value optimum.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
