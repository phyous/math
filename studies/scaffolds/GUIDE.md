# How high should two supports meet under a 3D print?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#scaffolds) · [Full paper](../../docs/papers/scaffolds.pdf) · [Source](../../studies/scaffolds/paper.md) · [Lean](../../formal/Scaffolds.lean)

**154 · 3D printing · Minor · 9/20** · Research draft awaiting independent review

To hold up an overhang, you could print a separate post under every contact. Branching lets posts share a trunk. There are two decisions. Which branches should meet, and how far down should they meet? We found the angle where the usual rule for the second decision stops working. The search over groupings follows a method that Buchin, Speckmann and Verbeek published in 2015 for drawing flow maps with curved branches. The 45° threshold for straight struts is our addition.

## What we found

For 3D print supports in one straight row, with the order of merging fixed, joining as high as possible is shortest up to 45° from vertical. Above 45° even three supports can do better with a lower join. Outside a single row the rule can fail at any angle.

**Written proof · Examples only**

A separate search checks fixed merge orders. The angular threshold is proved for contacts in one straight row, leaving general three-dimensional layouts open.

## Why it matters

This gives a benchmark for slicer software. On one row of eight contacts the shortest branching support is 47 units long, compared with 192 for separate posts.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Finds the sharp 45-degree boundary for highest joins with a fixed branching order in one row. Three off-row contacts can invalidate it at any angle. Length excludes strength and print time.

The optimum requires contacts in a single vertical plane. A small deviation from a straight row can break the rule.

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

We minimize length in clear space for contacts in one vertical plane that cannot support each other. That single row matters. If one of three contacts at equal height sits slightly out of line, a lower join can be shorter at every angle, although the saving may be tiny. Strength and print time need separate tests.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
