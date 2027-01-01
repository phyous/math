# Unbounded trajectories and sharp point-source tails in optimal branched transport

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/irrigation.pdf) · [Review](review.md) · [Lean](../../formal/Irrigation.lean)

Yes. We found a bounded region with one source where every cheapest plan sends some flow on arbitrarily long journeys. We also prove a sharp bound on how rare those journeys must be.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py irrigation` and `lean formal/Irrigation.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 2,999,771 distances and 1,568 signed shortcuts. A separate certificate rules out all 10,394 alternative seven-sink topologies, allowing any branch locations.

The example has countably many destinations with rapidly decreasing demands. It does not impose lower density on the target. The sharp bound for multiple sources remains unknown.

Eight theorems verify the detour, scaling and cost inequalities that rule out a wrong split for data expressed in common integer units.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
