# Can a picker come close to the shortest route without leaving an order short?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#warehouse) · [Full paper](../../docs/papers/warehouse.pdf) · [Source](../../studies/warehouse/paper.md) · [Lean](../../formal/Warehouse.lean)

**79 · Warehouse logistics** · Research draft awaiting independent review

Imagine that the same product sits on a dozen different shelves. You may need part of the stock from several of them. The route has to collect the whole order and return to the depot. We proved a way to set a limit on the extra walking while still picking everything, even when the quantities are enormous.

## What we found

We give a way to get as close as requested to the shortest walk while collecting every item. For a fixed number of product types and corridors, even huge quantities can stay written as numbers.

## Why it matters

A warehouse can split one product across many shelves. The guarantee allows a little extra walking while keeping the quantities exact.

## Connection to the release

Independent of the math release. We combine route decomposition and linear programming.

## Proof and calculations

Cut the description of a good route into inexpensive pieces. A calculation can temporarily mix several possible walks in each piece. It needs only a limited number of extra walks. Double their edges to join them safely to the main route, and count each shelf’s stock just once.

Two methods agree on all 19 sets of visited locations on a small warehouse map. We checked 662 ways of adding route fragments. In 42 cases adding just one copy would have broken the return-trip guarantee.

[Read the argument](../../studies/warehouse/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We check the cost of adding extra trips, the final approximation bound and the two-product distance gap.

* [Warehouse.lean](../../formal/Warehouse.lean) — `augmentation`, `budget`, `aisle_gap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof covers a single picker with no cart limit. With two products, higher precision can make the algorithm expensive even on a simple layout. We have no warehouse timing data.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
