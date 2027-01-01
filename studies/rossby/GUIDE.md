# How many wave trios could resonate?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#rossby) · [Full paper](../../docs/papers/rossby.pdf) · [Source](../../studies/rossby/paper/paper.tex) · [Lean](../../formal/Rossby.lean)

**156 · Oceanography · Minor · 9/20** · Research draft awaiting independent review

In a rotating ocean, two waves can push a third at just the right moments. Each trio that can match needs one particular setting. Bustamante and Hayat gave the formula for that setting in 2013. We count the trios whose setting lies above a high threshold. When the threshold doubles, the count roughly halves. The law counts trios and not different settings, because several trios can need the same one.

**Written proof · Partial check**

A large interval count tests the leading law. The asymptotic estimate concerns exact resonance in a model ocean at extreme settings.

## Why it matters

One formula gives researchers a way to check huge searches for waves that could exchange energy.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The tail law predicts 21.54 million rare wave matches against a count of 21.58 million. It can check simulations of a periodic square ocean, but it counts possibilities across settings and says little about actual energy transfer.



## Connection to the release

The counting argument uses established mathematics and a known formula for when one trio matches.

## Proof and calculations

The paper derives the tail, extreme settings and a lower bound on distinct settings. The search programs give finite comparisons.

At cutoff 1,024 and threshold parameter 1,024 the interval search counted 21,577,398 trios. The formula predicts about 21.54 million. The constant comes from an integral. A numerical estimate puts the number of trios with any positive setting near 54 billion at this cutoff.

[Read the argument](../../studies/rossby/paper/paper.tex) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the cleared resonance equation, two polynomial identities and the explicit extreme family. The asymptotic tail count is a separate proof.

* [Rossby.lean](../../formal/Rossby.lean) — `clear`, `eliminate`, `family`, `setting`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This periodic square model counts possible resonances across settings. The law covers only settings far above the typical scale, which are a mathematical limit and not a description of a real ocean. A law for the number of different settings remains open. Actual energy transfer depends on coupling, forcing and the particular environment.

Independent review of the argument, evidence and priority is pending.

[Original explainer](https://phyous.github.io/rossby-waves/) · [Source snapshot](https://github.com/phyous/rossby-waves/tree/6397e1ed317b1e7b2341f0b4b9e8f6af45a3546f)
