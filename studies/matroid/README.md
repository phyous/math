# Projected likelihoods and a one-sample matroid prophet bound of 1/17970

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/matroid.pdf) · [Review](review.md) · [Lean](../../formal/Matroid.lean)

With one practice draw per option, a selector can guarantee at least 1/17,970 of the expected value obtained with full hindsight. This raises the previous guarantee by 15.02 percent, even when the arrival order can depend on every draw and every random bit.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py matroid` and `lean formal/Matroid.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Integer tests check all 65,536 four-bit families. The overload test enumerates 98,610 mask enlargements. A separate rational calculation verifies the new fraction.

The values must be independent and nonnegative. The fraction is a worst-case guarantee, remains small and gives no bound on computation time.

The standalone proof covers the projection inequality for arbitrary binary codebooks. A separate pinned Lean 4.34.1 package proves the full one-sample theorem with 53n + 27 fair bits.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
