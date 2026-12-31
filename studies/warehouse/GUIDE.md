# Can a picker come close to the shortest route without leaving an order short?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#warehouse) · [Full paper](../../docs/papers/warehouse.pdf) · [Source](../../studies/warehouse/paper.md) · [Lean](../../formal/Warehouse.lean)

**49 · Warehouse logistics** · Research draft awaiting independent review

Imagine that the same product sits on a dozen different shelves. You may need part of the stock from several of them. The route has to collect the whole order and return to the depot. For a single product the method is the exact bounded-treewidth orienteering of Ren and Salavatipour from 2024 with the costs grouped into buckets, so the new part there is small. For several products we set a limit on the extra walking while still picking everything, even when the quantities are enormous, and that part of the argument is not finished.

## What we found

With two product types, closing in on the shortest route without the work exploding as the precision tightens is as hard as finding a group of people who all know each other. One product type admits a fast scheme. The general scheme rests on two unproved steps.

## Why it matters

A warehouse can split one product across many shelves. The hardness result tells a planner that exact quotas plus high precision is the expensive combination, even on a one-block layout.

## Connection to the release

Independent of the math release. We combine route decomposition and linear programming.

## Proof and calculations

Cut the description of a good route into inexpensive pieces. A calculation can temporarily mix several possible walks in each piece. It needs only a limited number of extra walks. Double their edges to join them safely to the main route, and count each shelf's stock just once. The hardness half and the single-product case are complete arguments. The step that turns the mixed calculation into a short list of walks, and the step that attaches the extra walks, are arguments rather than finished proofs.

Two methods agree on all 19 sets of visited locations on a small warehouse map. We checked 662 ways of adding route fragments. In 42 cases adding just one copy would have broken the return-trip guarantee.

[Read the argument](../../studies/warehouse/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We check the cost of adding extra trips, the final approximation bound and the two-product distance gap.

* [Warehouse.lean](../../formal/Warehouse.lean) — `augmentation`, `budget`, `aisle_gap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof covers a single picker with no cart limit. With two products, higher precision can make the algorithm expensive even on a simple layout. Two steps of the general scheme are not proved in full, so that half is conditional. We have no warehouse timing data.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
