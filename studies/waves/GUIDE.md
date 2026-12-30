# Can a box give a fair view in every direction?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#waves) · [Full paper](../../docs/papers/waves.pdf) · [Source](../../studies/waves/paper/paper.tex) · [Lean](../../formal/Waves.lean)

**08 · Particle physics** · Research draft awaiting independent review

A particle in a simulated box can travel in only certain directions at a given momentum. That can make different patterns of motion look alike. We found 102 directions and a way to weight them that separates 25 patterns exactly. We also found the first usable sets for 19 other levels of detail.

## Why it matters

The weights let researchers check whether their simulation is confusing two patterns of motion.

## Connection to the release

The concrete weights are exact arithmetic. Stronger Riemann hypotheses, through earlier work on points on spheres, give estimates for larger sets.

**[Riemann hypotheses for automorphic functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

We use a conditional estimate of Shubin for the variation in the number of integer points in a spherical cap. The prediction applies to sufficiently large shells with a squarefree index. The 102-direction example uses index 81, outside that family.

[Full source map](../source/APPLICATIONS.md#waves) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The manuscript contains the finite certificate argument, the minimum search and the extension to large shells.

We tried a finer pattern and saw some of it leak into the answer. The correction also adds 16% to the variance of a simple average under independent, equally noisy measurements. A separate program verified the exact minimum for all 20 levels.

[Read the argument](../../studies/waves/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks all 35 even monomial moments through degree eight using four symmetry classes. Sign symmetry supplies the odd terms. The search over smaller shells is separate.

* [Waves.lean](../../formal/Waves.lean) — `size`, `table`, `moments`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This corrects an angular measurement of a signal that contains only the specified patterns. It doesn’t change the physical equations of a box or guarantee an exact scattering measurement.

Independent review of the argument, evidence and priority is pending.
