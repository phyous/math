# How quickly can people learn from earlier decisions?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#lessons) · [Full paper](../../docs/papers/lessons.pdf) · [Source](../../studies/lessons/paper.md) · [Lean](../../formal/Lessons.lean)

**36 · Bayesian social learning · Significant · 14/20** · Research draft awaiting independent review

Each person can watch just O(log n) earlier decisions, with a guarantee across all ways of resolving ties. When the strongest private signals in both directions have positive probability, a fixed number of observations suffices under the stated tie rule.

## What we found

Even with limited private evidence, a fixed pattern of who watches whom can make every late person's error probability fall at least as fast as a power of their position in line.

[Sugano, Proposition 1 and Appendix C (December 2026)](https://arxiv.org/abs/2612.21919v1)

**Written proof · Partial check**

The majority and signal checks cover finite building blocks. The error rate for every equilibrium comes from iterating the proof under the bounded signal assumptions.

## Why it matters

People who see a convincing consensus may stop using their own information. To keep learning, a group needs fresh evidence even from people who are already usually right.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

A deterministic observation network reaches polynomial individual accuracy in every equilibrium with logarithmic observation counts. The unknown exponent and large constants limit design use.

A power rate for each person's error can coexist with a limited number of observations, even when everyone acts in their own interest.

## Connection to the release

Likelihood ratios measure how much a reported action changes beliefs. A chain rule for relative entropy also gives a logarithmic lower bound on the total expected mistakes.

## Proof and calculations

Combine evidence through a tree of decisions. Keep rare observations strong enough to make even a very accurate decision uncertain in specific histories. This lets new people use their private signals.

Exact checks cover 1,056 joint report patterns, 1,053 checks on small evidence changes and 255 majority nodes with asymmetric signals.

[Read the argument](../../studies/lessons/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Eight theorems check the finite adjustments to evidence in integer units and the number of fixed leaves sufficient to force an outcome in a majority tree.

* [Lessons.lean](../../formal/Lessons.lean) — `crossing`, `fill`, `fourPatterns`, `pairCopies`, `boundedChoice`, `driftBound`, `pinCount`, `forcedRoot`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The construction requires private evidence that can favor either choice. Its exponent is unspecified and its constants may be very large. The constant observation bound uses common signal laws and a particular way to break ties.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
