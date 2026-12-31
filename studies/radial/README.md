# Loss minimization in radial networks with few spare lines and a dichotomy for two load sizes

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/radial.pdf) · [Review](review.md) · [Lean](../../formal/Radial.lean)

If every junction has at least two lines, identical demands let us optimize a radial grid exactly with a search controlled by the number of spare lines. Allow just two demand levels, however close, and the problem becomes hard in the worst case. We also found an efficient way to approximate the answer with few spare lines.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py radial` and `lean formal/Radial.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 radial_full.py && uv run --python 3.12 radial_round.py && uv run --python 3.12 loadsets.py && python3 crosscheck.py && python3 uniform.py
```

A solver and literal enumeration agreed on 1,200 cases, including 416 infeasible ones. On one tree with four extra chains, a 10% tolerance kept 12,536 of 2,825,761 combinations. The loss rose by 0.12%. This comparison covers one choice of intact chains.

One power source, linear flow balance and squared-current losses. The exact method handles line limits. The approximation guarantee assumes no such limits. These are worst-case mathematical guarantees. We have not tested the method on an operating grid.

Checks the spoke penalty and cancellation identities, the length of a two-demand detour, the endpoint variance calculation, the tag obstruction and the weighted label-copy argument. The algorithms and complexity comparisons are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
