# How many wave trios could resonate?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#rossby) · [Full paper](../../docs/papers/rossby.pdf) · [Source](../../studies/rossby/paper/paper.tex) · [Lean](../../formal/Rossby.lean)

**11 · Oceanography** · Research draft awaiting independent review

In a rotating ocean, two waves can push a third at just the right moments. Each trio needs particular conditions. Our formula estimated 21.54 million possible matches in one model. A computer found 21.58 million by counting them. Different trios can need the same conditions.

## Why it matters

One formula gives researchers a way to check huge searches for waves that could exchange energy.

## Connection to the release

The counting argument uses established mathematics and a known formula for when one trio matches.

## Proof and calculations

The paper derives the tail, extreme settings and a lower bound on distinct settings. The search programs give finite comparisons.

At cutoff 1,024 and threshold parameter 1,024 the interval search counted 21,577,398 trios. The formula predicts about 21.54 million. The constant comes from an integral.

[Read the argument](../../studies/rossby/paper/paper.tex) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the cleared resonance equation, two polynomial identities and the explicit extreme family. The asymptotic tail count is a separate proof.

* [Rossby.lean](../../formal/Rossby.lean) — `clear`, `eliminate`, `family`, `setting`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This periodic square model counts possible resonances across settings. Actual energy transfer depends on coupling, forcing and the particular environment.

Independent review of the argument, evidence and priority is pending.

[Original explainer](https://phyous.github.io/rossby-waves/) · [Source snapshot](https://github.com/phyous/rossby-waves/tree/6397e1ed317b1e7b2341f0b4b9e8f6af45a3546f)
