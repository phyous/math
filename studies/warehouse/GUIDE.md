# Can a picker come close to the shortest route without leaving an order short?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#warehouse) · [Full paper](../../docs/papers/warehouse.pdf) · [Source](../../studies/warehouse/paper.md) · [Lean](../../formal/Warehouse.lean)

**113 · Warehouse logistics · Significant · 13/20** · Research draft awaiting independent review

A shelf can be on several possible routes. Treating its stock as a fresh supply on every pass can leave an order short. We give each shelf a single place in the calculation and prove that the total number of extra fragments needed is at most the number of product types.

## What we found

A picker can fill the whole order and get as close as desired to the shortest walk on a narrow network with a fixed number of product types. With two products, demanding more precision can make the work grow much faster than with one.

**Written proof · Examples only**

Small route searches test the stock constraints. The approximation argument fixes both network width and the number of product types. It omits cart capacity.

## Why it matters

A warehouse may split one product across many shelves. The guarantee lets a planner trade extra walking for a simpler search while still filling every order.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Keeps stock quotas exact while approximating the shortest route with binary quantities. The running time requires fixed network width and product count and ignores cart capacity.



## Connection to the release

Independent of the math release. We combine route decomposition and linear programming.

## Proof and calculations

The calculation mixes possible route fragments. We split that mixture into a short list while preserving the fractions at every decision. Each extra fragment fits into a complete trip from the depot. Doubling its edges lets the picker return, and each shelf contributes stock just once.

Two methods agreed on all 19 possible sets of visited locations. We checked 662 ways to add fragments, 126 exact reconstructions of mixtures and 64 cases sharing a shelf. Adding edges just once broke the return guarantee in 42 tests. A separate test checked the route labels on 531,441 ways to use the edges of a small network.

[Read the argument](../../studies/warehouse/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks that a union of connected walks from one depot remains connected, the credit bound at a single shelf, the extra cost bound and the two-product gap. The proof that the route labels give the required walks and the decomposition of mixtures are written out.

* [Warehouse.lean](../../formal/Warehouse.lean) — `augmentation`, `budget`, `aisle_gap`, `liftWalk`, `commonDepot`, `supportBound`, `singleCharge`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

One picker, no cart limit and a fixed bound on the network’s treewidth. The precision affects the exponent of the running time. The two-product lower bound uses a standard complexity assumption. We have no warehouse timing data.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
