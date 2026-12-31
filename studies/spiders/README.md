# Path-capacity deadlines for vertex-weighted spiders

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/spiders.pdf) · [Review](review.md) · [Lean](../../formal/Spiders.lean)

If all branches meet at one hub, we proved that a line of the same size with the slowest allowed relays is always a worst case. With 29 locations and delays of at most six rounds, one new starting point per round reaches everyone within 13 rounds.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py spiders` and `lean formal/Spiders.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Simulations checked every arm partition for 2 to 24 locations across delay bounds up to the network size, then 1,500 larger instances with varied delays. A published four-hub example breaks the guarantee.

We answer the weighted spider question from December 2026. Each relay contacts all neighbors after its own delay. Additional links are allowed if a spanning tree with at most one branch point exists.

Verifies the inequalities that restrict every shortfall to one slot size and force the exceptional allocation. Placement on the tree is a written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
