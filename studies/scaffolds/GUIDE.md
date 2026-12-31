# How high should two supports meet under a 3D print?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#scaffolds) · [Full paper](../../docs/papers/scaffolds.pdf) · [Source](../../studies/scaffolds/paper.md) · [Lean](../../formal/Scaffolds.lean)

**82 · 3D printing** · Research draft awaiting independent review

To hold up an overhang, you could print a separate post under every contact. Branching lets posts share a trunk. There are two decisions. Which branches should meet, and how far down should they meet? We found the angle where the usual rule for the second decision stops working.

## What we found

For a row of 3D print supports, joining branches as high as possible minimizes length for a fixed pairing up to 45° from vertical. Above that, even three supports can benefit from a lower join.

## Why it matters

This gives a benchmark for slicer software. On one row of eight contacts the shortest branching support is 47 units long, compared with 192 for separate posts.

## Connection to the release

Independent of the math release. The result uses geometry and dynamic programming.

## Proof and calculations

Project the struts onto the plane of the contacts. Each branch can serve only a consecutive group. We compared every length saved by lowering a join with the extra length on neighboring struts, then searched the possible groupings by reusing the best result on each smaller interval.

A separate search matched all 220 test cases. At four contacts the greedy rule used 60.25 units and the best arrangement used 59. At eight contacts an optimized tree used 47 units, compared with 192 for straight posts.

[Read the argument](../../studies/scaffolds/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We check the edge-length bound, the two-branch cancellation and the final threshold inequality for rational inputs.

* [Scaffolds.lean](../../formal/Scaffolds.lean) — `square`, `tangent`, `fork`, `excess`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We minimize length in clear space for contacts in one plane that cannot support each other. Strength and print time need separate tests.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
