# Can deleting a grid of positions let a region squeeze through a narrow cylinder?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#barriers) · [Full paper](../../docs/papers/barriers.pdf) · [Source](../../studies/barriers/paper.md) · [Lean](../../formal/Barriers.lean)

**78 · Symplectic geometry · Significant · 13/20** · Research draft awaiting independent review

For any open set of positions, even one extending to infinity, restrict momentum to a unit ball. The area of the narrowest cylinder that can hold the result is comparable to the radius of the largest ball fitting among the positions. This gives a sharp answer to a question about deleting parallel planes.

## What we found

Yes. With n position coordinates, removing all momenta at a grid of positions lets any bounded region squeeze into an arbitrarily narrow cylinder. The number needed scales as the inverse of the target area raised to the nth power, up to fixed factors.

[Vicente, On Lagrangian barriers and applications of Non-Squeezing, Question 1.2](https://arxiv.org/abs/2507.20222)

**Written proof · Partial check**

Checks of smooth seams and gradients support the construction. The symplectic embedding and the number of parallel planes require the geometric proof.

## Why it matters

Symplectic maps preserve more than volume and usually forbid a squeeze. Here the removed planes have zero ordinary volume, and all of them are parallel.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

The construction answers a question about parallel planes with a quantitative count. Earlier estimates already control several capacities. The new point is a specific squeezing map and the matching order of deletions.

The proof gives one exact embedding controlling all normalized symplectic capacities and the sharp order of the number of planes.

## Connection to the release

A special grid result already gave the sharp count in four dimensions. The present construction answers the parallel-plane question in every higher dimension and extends the estimate to unbounded position sets.

## Proof and calculations

Open each deleted position into a hole. Shift the momenta to separate the turns, then wind one position and momentum pair around an annulus. Balanced ternary digits keep the cost bounded even for infinitely many turns.

Checks 12,096 smoothed comparisons, 207,360 exact gradient segments, 311,040 seam cases and carries through 100 digits. An independent construction tests 4,320 perturbations.

[Read the argument](../../studies/barriers/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six proofs check the signed digit estimates and the key inequalities separating the turns at a moving corner.

* [Barriers.lean](../../formal/Barriers.lean) — `positive`, `bound`, `active`, `large`, `corner`, `separation`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The result needs at least two position coordinates. It controls the order of the number of planes. The exact constants remain unknown. The embedding need not extend across any missing position.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
