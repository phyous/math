# How much longer can a puzzle get when we add a third token?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#slide) · [Full paper](../../docs/papers/slide.pdf) · [Source](../../studies/slide/paper.md) · [Lean](../../formal/Slide.lean)

**72 · Combinatorial reconfiguration** · Research draft awaiting independent review

Slide one token along a line on the board. Tokens can never sit on spaces linked by a line. The catch is that even when a target is reachable, the board can force the players down a single route without a shortcut. The jump from two tokens to three changes how fast that route can grow.

## What we found

Two tokens can always reach a reachable goal within four moves per space. We built boards where three tokens need nearly the square of the number of spaces. One board with 9,210 spaces forces exactly 72,695 moves.

## Why it matters

This answers a published question about the worst possible route. Even with just three objects, a planner that budgets a fixed number of moves per location can run out of steps before reaching a valid goal.

## Connection to the release

Independent of the proposed math release. We use additive constructions and the triangle removal lemma.

## Proof and calculations

We build a different graph in which triangles represent legal positions of three tokens. A special labeling leaves one long path through every triangle. On boards that cannot hold four tokens we also prove the longest route grows more slowly than a fixed multiple of the square of the board size.

The replay checks every legal triple and every move on boards up to 21,306 spaces. Dropping one digit of the labeling creates 432 positions where only 288 were intended, including branches in the path.

[Read the argument](../../studies/slide/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves that the encoded sums identify the intended unit grid edges in any dimension. The graph construction and asymptotic distance bounds use written proofs.

* [Slide.lean](../../formal/Slide.lean) — `square`, `lower`, `neutral`, `uniqueEdge`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A move slides one token along an edge and no two tokens may occupy adjacent spaces. We use general graphs. The upper bound applies when no four tokens can coexist.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
