# What can one simulated sky pattern tell us after hiding its axes and power?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#sky) · [Full paper](../../docs/papers/sky.pdf) · [Source](../../studies/sky/paper/paper.tex) · [Lean](../../formal/Sky.lean)

**193 · Cosmology · Minor · 9/20** · Research draft awaiting independent review

Imagine two simulated skies. In one, space repeats like a cube in a video game. In the other, every direction is alike on average. From the shape of one big hot-and-cold pattern, the best possible guess scores 56.73% if you know which way the cube faces. Hide that clue and it scores 50.03%. A coin flip scores 50%.

**Conditional extension · Model simulation**

The accuracy figures come from an ideal simulated pattern with direction hidden. An extension to many directions relies on additional distribution estimates. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

That score puts a ceiling on what an algorithm can learn from this single sky pattern.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Hiding orientation removes two orders of a classification signal when total power is discarded. This diagnoses an information loss in one Gaussian quadrupole benchmark, with no claim about observed topology.

This ceiling holds for one normalized Gaussian quadrupole with cubic symmetry, equal prior probabilities and uniformly hidden axes. Keeping power restores a second-order signal. The shell estimate is separately conditional on generalized Riemann hypotheses.

## Connection to the release

The scores and cancellation use established math. Stronger Riemann hypotheses would bound how fast clues disappear at shorter wavelengths.

**[Riemann hypotheses for automorphic functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The link runs through earlier work on how evenly integer points spread over a sphere. We need its hypotheses for families of functions, including twists. They would limit how much information survives at short wavelengths.

[Full source map](../source/APPLICATIONS.md#sky) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The note derives the likelihood and orientation average and tests changes in what the observer can see.

We gave the observer a second independent pattern lined up with the first. The stronger suppression broke down. We also checked the calculation by rotating the sky directly and by mixing many wavelengths.

[Read the argument](../../studies/sky/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Computes the third moment at a special orientation and proves the cubic cancellation from the given lower moments. The sky model and high-frequency estimates are outside Lean.

* [Sky.lean](../../formal/Sky.lean) — `momentValue`, `unique`, `cancellation`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A Gaussian simulation of one pattern. The large-shell estimates separately assume generalized Riemann hypotheses. The test makes no claim about whether our universe repeats.

Independent review of the argument, evidence and priority is pending.
