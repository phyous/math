# Exact stock quotas in a tour approximation scheme on bounded-treewidth networks

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/warehouse.pdf) · [Review](review.md) · [Lean](../../formal/Warehouse.lean)

A picker can fill the whole order and get as close as desired to the shortest walk on a narrow network with a fixed number of product types. With two products, demanding more precision can make the work grow much faster than with one.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py warehouse` and `lean formal/Warehouse.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 decompose.py && python3 joins.py
```

Two methods agreed on all 19 possible sets of visited locations. We checked 662 ways to add fragments, 126 exact reconstructions of mixtures and 64 cases sharing a shelf. Adding edges just once broke the return guarantee in 42 tests. A separate test checked the route labels on 531,441 ways to use the edges of a small network.

One picker, no cart limit and a fixed bound on the network’s treewidth. The precision affects the exponent of the running time. The two-product lower bound uses a standard complexity assumption. We have no warehouse timing data.

Checks that a union of connected walks from one depot remains connected, the credit bound at a single shelf, the extra cost bound and the two-product gap. The proof that the route labels give the required walks and the decomposition of mixtures are written out.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. The 31 December revision included review by Claude.
