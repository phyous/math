# Can a fluid correction drive the strain to infinity?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#strain) · [Full paper](../../docs/papers/strain.pdf) · [Source](../../studies/strain/paper.md) · [Lean](../../formal/Strain.lean)

**28 · Non-Newtonian fluid mechanics · Significant · 14/20** · Research draft awaiting independent review

On a bounded forcing cylinder the largest rearrangement-invariant Banach space whose small norm protects the gradient is the Lorentz space L^{5,1}. The counterexamples persist with control of the Newtonian gradient. One explicit train also gives powers 1/8 and 1/15 of an iterated logarithm for the two singular strains.

## What we found

One small force, smooth except at a single final point, keeps the Newtonian velocity gradient small and continuous yet makes the strain diverge there under both corrections, for every positive material time up to a prescribed ceiling.

[Mishra, Theorem 4.1 and the open strain question in section 6.4](https://arxiv.org/abs/2612.08050v1)

**Written proof · Partial check**

Two numerical integrations test the response of one pulse. The nonlinear estimates and sharp threshold for the full flow require the proof.

## Why it matters

The corrections prevent runaway speed. A measurement of ordinary fluid motion under the same forcing can still miss singular strain in the corrected flow.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

One force separates two constitutive laws from ordinary flow, and a sharp norm criterion tells which load distributions exclude the effect. The example needs arbitrarily fine scales. Smooth forcing remains open.

This resolves the forced strain question under a sharp norm criterion, even where the ordinary flow under the same force stays continuously differentiable in space.

## Connection to the release

The space-time distribution of force magnitudes sets how many pulses can contribute to the same location. Rearrangement estimates identify when that cumulative contribution must stay finite.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Each pulse cancels its Newtonian gradient by the end of its time slot. The corrected gradient receives a term proportional to the square of a difference of diffusion rates. A comparison between successive finite pulse trains controls the residual even for very uneven amplitudes.

Two calculations compare the signed and squared pulse responses in 18 cases. A separate exact calculation tracks the strain estimate across 528 boxes with uneven force allowances.

[Read the argument](../../studies/strain/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Ten statements include escape of the scalar sequence with bounded cumulative error, a discrete clock inequality and transfer of weighted square bounds across geometric scales. The evolution estimates remain on paper.

* [Strain.lean](../../formal/Strain.lean) — `projected`, `heatSquare`, `radial`, `anisotropy`, `crossing`, `clock`, `escape`, `buffer`, `overlap`, `transfer`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The force acts at arbitrarily short scales. Singularity under everywhere smooth forcing or in unforced flow remains open. The growth laws are specific to the constructed inputs.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
