# Sharp retention of rank correlations across the dimension and rank transition

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/shrink.pdf) · [Review](review.md) · [Lean](../../formal/Shrink.lean)

For a table of n variables, the fraction of each off-diagonal entry we can always keep as a rank correlation approaches 3 divided by the natural logarithm of n, in relative terms. With six underlying factors, half is always possible and that guarantee becomes sharp.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py shrink` and `lean formal/Shrink.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks all 124,800 small assignments in the bin experiment, the exact frame of 364 directions and an independent obstruction with 450 copies of each direction.

These are worst-case guarantees. The large-table formula gives a limiting ratio, so plugging in a small table does not give a safe rule. The proof does not give a fast sampler for a chosen matrix.

Checks a variance update, the bound on the deleted quadratic energy, an objective loss estimate and the contradiction at 90 percent retention for a finite example. The probability estimates and asymptotic argument are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
