# Exact stock quotas in a tour approximation scheme on bounded-treewidth networks

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/warehouse.pdf) · [Review](review.md) · [Lean](../../formal/Warehouse.lean)

With two product types, closing in on the shortest route without the work exploding as the precision tightens is as hard as finding a group of people who all know each other. One product type admits a fast scheme. The general scheme rests on two unproved steps.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py warehouse` and `lean formal/Warehouse.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Two methods agree on all 19 sets of visited locations on a small warehouse map. We checked 662 ways of adding route fragments. In 42 cases adding just one copy would have broken the return-trip guarantee.

The proof covers a single picker with no cart limit. With two products, higher precision can make the algorithm expensive even on a simple layout. Two steps of the general scheme are not proved in full, so that half is conditional. We have no warehouse timing data.

We check the cost of adding extra trips, the final approximation bound and the two-product distance gap.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
