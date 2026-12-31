# Strict occupancy dominance on every two-row adsorption ladder

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ladder.pdf) · [Review](review.md) · [Lean](../../formal/Ladder.lean)

Nobody can sit directly opposite or beside another guest. At a ten-column table, filling every column has a 13.8% chance with random arrivals and 1.8% if all final layouts are equally likely. We proved the advantage for every length from three up.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ladder` and `lean formal/Ladder.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Two independent calculations agree for every pattern through ten columns. Exact integration checks the conditional bound and every headcount comparison through fourteen columns. The proof covers all lengths.

The table has two rows with open ends. Only immediate horizontal and vertical neighbors are excluded. The comparison concerns probabilities across many runs.

Checks the three polynomial factorizations for the local vacancy bound and a probability mixture identity. The probability and induction arguments are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
