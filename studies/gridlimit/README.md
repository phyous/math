# A sharp lower bound for the unit-distance grid and relative label ranks on arbitrary bipartite graphs

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/gridlimit.pdf) · [Review](review.md) · [Lean](../../formal/Gridlimit.lean)

Thirty pairs are necessary in the complete grid used in a proof about unit distances. Allowing a single missing pair lowers the minimum to 29. We give an exact test for every pattern of available pairs.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py gridlimit` and `lean formal/Gridlimit.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 28,770 individual labels in finite-field calculations and 168 separate tree partitions. A search over block sizes tests the first 300 deletion budgets.

The result concerns the final algebraic step. It leaves the exponent for counting unit distances unchanged. The competition requires a complete grid, so 29 is ineligible.

Thirteen statements verify the counting steps, including the minimum grid area given a dense witness, and the combination of deletion costs. The algebraic criterion is a written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
