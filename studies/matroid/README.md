# Adaptive rank estimates for a one-sample matroid prophet bound of 1/2445

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/matroid.pdf) · [Review](review.md) · [Lean](../../formal/Matroid.lean)

With one practice draw per option, an online selector can guarantee at least 1/2,445 of the expected value available in hindsight under any matroid constraint. The guarantee rises by 20.19% even when the arrival order can depend on every draw and every random bit.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py matroid` and `lean formal/Matroid.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Separate calculations check all 768 updates and replay the previous public fraction. All 406 labeled five-element matroids pass 6,090 local growth checks. Increasing the local charge by 0.1% breaks 479 of them.

Values must be independent and nonnegative. The guarantee compares expectations, remains small and makes no promise about computation time or any particular outcome.

The pinned Lean 4.34.1 source proves the full theorem, including the sample model and 53n + 27 fair bits. The short companion proves the mesh identity, one propagation inequality and the final rational comparisons.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
