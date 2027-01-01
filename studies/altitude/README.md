# Linear altitude of hypercubes by loop erasure and two passes of averaging

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/altitude.pdf) · [Review](review.md) · [Lean](../../formal/Altitude.lean)

If the edges of a cube of dimension d are used once each, in any order, we can always follow a path of at least d/20 edges in that order without revisiting a vertex.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py altitude` and `lean formal/Altitude.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py && python3 stress.py
```

Compares the two-pass formula with 32,185 walk outcomes across 93 edge orders, including 2,311 outcomes with loops. Checks the deterministic search on two cubes.

The optimal fraction remains unknown. The earlier lower bound is stronger below 1,048,576 dimensions. Polynomial time is measured in the size of the explicitly given graph.

Six algebraic steps verify the probability update bounds, the weighted energy identity and the consequences of the two coupled inequalities.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
