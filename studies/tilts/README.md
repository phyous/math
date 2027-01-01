# Two sharp path bounds for depth-two Walsh–Hadamard circuits

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/tilts.pdf) · [Review](review.md) · [Lean](../../formal/Tilts.lean)

An integer circuit computes the Walsh–Hadamard transform on N inputs with at most a constant times N to the power 1.377017273549 wires. Letting two groups of coordinates move at different speeds beats a limit of the previous method.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py tilts` and `lean formal/Tilts.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 conditioned.py && python3 replica.py && uv run --python 3.12 check.py && python3 challenge.py && uv run --python 3.12 barrier.py
```

Two calculations bound the construction costs independently. Interval arithmetic checks all rectangles in two proofs of the limits. The routing, extraction and passage to arbitrary sizes need the paper.

The result concerns the number of connections for powers of two with no restriction on the width of the middle layer. The two limits apply to the estimates in the paper. The best possible circuit is still unknown.

Lean checks twelve steps, including the split into two speeds, the error bound on each rectangle and an inequality used in rebalancing. The full circuit and interval proofs remain separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
