# How many fold choices can we switch independently?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#origami) · [Full paper](../../docs/papers/origami.pdf) · [Source](../../studies/origami/paper.md) · [Lean](../../formal/Origami.lean)

**158 · Mathematical origami · Minor · 9/20** · Research draft awaiting independent review

Take four creases in a row and pair up the remaining eight. Three switches operate inside the group of four and one inside each pair. Any combination works. Move that special group around the vertex and you get all twelve maximum arrangements.

## What we found

For 12 equally spaced creases meeting at a point, we found exactly 12 ways to choose seven independent switches. Each gives 128 valid fold patterns. An eighth switch is impossible. We proved the count for every even number of creases from six up.

[Hull et al. · Open Problem 1](https://arxiv.org/abs/2203.14173)

**Finite result · Exact certificate**

Direct cube enumeration checks the count for twelve equally spaced creases. The arrangement restrictions are part of the statement.

## Why it matters

The count tells a designer which switches are compatible in every combination. Other shapes in the original question remain open.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Counting all cubes and classifying their largest instances settles a special flip-graph family. Other subgraphs and mechanical feasibility remain outside the result.

Only the cube case of the wider subgraph problem is counted here. Ter-Saakov's 2022 slides already describe cube components after successive crimps.

## Connection to the release

Independent of the proposed math release. We use parity on cycles and combinatorial counting.

## Proof and calculations

A square of legal flips forces opposite edges to use the same face. Breaking the ring of creases into paths then lets us count every set of compatible changes by the parity of each path.

The checker ignores the face labels and counts the cubes directly for six through twelve creases. A four-crease sheet has 24 three-dimensional cubes, showing why the general formula starts at six.

[Read the argument](../../studies/origami/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the dimension bound and necessary conditions for equality from the parity and width of an arbitrary list of crease blocks. The graph and geometric arguments are written proofs.

* [Origami.lean](../../formal/Origami.lean) — `block`, `tightBlock`, `sumBound`, `equality`, `extreme`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A switch reverses the folds on either side of a face. The graph describes legal flat fold assignments, with no claim that a mechanism can travel between them under load.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
