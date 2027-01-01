# How much can you deliver when every move costs two for one?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#disjoint) · [Full paper](../../docs/papers/disjoint.pdf) · [Source](../../studies/disjoint/paper.md) · [Lean](../../formal/Disjoint.lean)

**34 · Graph pebbling · Significant · 14/20** · Research draft awaiting independent review

Start with one per site in total. Add two per extra delivery and subtract one per extra destination. This exact price holds through one third of the degree, or one half for diameter two. The next request can break it.

## What we found

In disjointness graphs built from sufficiently large sets, the game needs only one pebble per site in total to guarantee a delivery anywhere, even with arbitrary starting piles. The proof also finds the exact limit of this efficiency for multiple deliveries.

[Appozai, Class 0 Kneser graphs beyond diameter three, §2 and Theorems 1–2](https://github.com/Appozai/Graph-Pebbling/blob/dad3022cc4a426f3d79a87b96f9993ed65faa679/results/kneser-beyond-diam3/main.pdf)

**Written proof · Partial check**

The small-graph searches test paths and lower bounds. The upper bound for all large sets depends on the combinatorial proof in §§3–10. The code does not settle that step.

## Why it matters

A 1999 question asked whether increasingly long paths through these graphs force extra stock. A single pile may be far away, but pebbles along the way can relay its deliveries.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Answers the sparse case of a 1999 question for all sufficiently large sets and finds the exact range for simultaneous deliveries. The cutoff for small graphs is still unknown.

This answers the sparse case of a 1999 question for large sets and gives a sharp formula for delivering to many sites at once.

## Connection to Graph pebbling

Appozai’s papers J2 and L cover many denser graphs. We use J2’s rounding step, then combine paths and counting to reach all sparsities for sufficiently large sets, with an exact price for simultaneous deliveries.

## Proof and calculations

The proof collects pairs at intermediate sites that remain connected by occupied paths. Binary trees plan the last moves. With fewer pairs, a direct count at both ends of a path finds the hardest arrangements.

Checked the potential on 1,236,664 directed edges across 16 graphs. Separate path searches replayed 1,988 moves in 26 tests at the proposed boundary.

[Read the argument](../../studies/disjoint/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Eleven proofs cover a potential for arbitrary sequences of moves, two obstructions and the exact integer budgets at the delivery thresholds.

* [Disjoint.lean](../../formal/Disjoint.lean) — `localMove`, `reorder`, `monotonePlay`, `twoStars`, `oneStar`, `reservedPairs`, `sharedResidual`, `sparseBoundary`, `denseBoundary`, `gateSaving`, `flexiblePayments`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The theorem applies for all sufficiently large set sizes. It gives no numerical cutoff and leaves the individual game on 5-subsets of 11 labels open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
