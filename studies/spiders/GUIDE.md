# Can a network with many branches take longer to notify than a single line?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#spiders) · [Full paper](../../docs/papers/spiders.pdf) · [Source](../../studies/spiders/paper.md) · [Lean](../../formal/Spiders.lean)

**73 · Network scheduling** · Research draft awaiting independent review

Every round you can give one location the news directly. A location passes it to all its neighbors after its own delay. We worked out how to spend those direct calls, even when the branches are uneven and the hub is slow.

## What we found

We reproduced an earlier bound for spreading a message through a network with one hub. With 29 locations and delays of up to six rounds, one direct call per round reaches everyone in at most 13 rounds.

## Why it matters

This gives a deadline and a schedule for activating a whole network even when the relays take different lengths of time. Several branching hubs can break the guarantee.

## Connection to the release

This comparison uses existing graph theory. A prior public proof covers the same result, so this study is excluded from the count of candidate findings.

[Prior result](https://github.com/lean4human/L4H-20261218-184148-25E5-VertexWeightedSpiderBurningBound/blob/29f2e3c5e4e7bfb2aa63239654888c4c51ac5e3a/lean/proofs/proposition/Modules/VertexWeightedSpiderBurning.lean) · We list this study as a reproduction.

## Proof and calculations

First cover the ends of long branches. Near the hub any uncovered tails that are too long for their assigned slots are short by just one location. Spare calls cover those gaps, with one exceptional case where the first call moves off the hub.

Simulations checked every arm partition for 2 to 24 locations across delay bounds up to the network size, then 1,500 larger instances with varied delays. A published four-hub example breaks the guarantee.

[Read the argument](../../studies/spiders/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the inequalities that restrict every shortfall to one slot size and force the exceptional allocation. Placement on the tree is a written proof.

* [Spiders.lean](../../formal/Spiders.lean) — `mass`, `margin`, `slack`, `packing`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We answer the weighted spider question from December 2026. Each relay contacts all neighbors after its own delay. Additional links are allowed if a spanning tree with at most one branch point exists.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
