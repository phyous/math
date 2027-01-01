# Priceability from representation counts, exact odd-size and two-seat bounds, and Pareto compatibility for pairs

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ballots.pdf) · [Review](review.md) · [Lean](../../formal/Ballots.lean)

No rule that scores committees only by how many winners each voter approves can always meet the equal-budget test. With 21 seats, even the best such rule can leave a losing candidate’s supporters with nearly 11 seats’ worth of unspent funds.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ballots` and `lean formal/Ballots.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Reconstructs opposing two-seat examples and checks all 153 pairs per election. Tests 14,674 competitor patterns through 22 seats and verifies 78 local maxima among 1,392 committees.

All committees tied for top score must satisfy the guarantee. The exact factor for even sizes from four up remains open, as does the general question of combining Pareto efficiency with the budget test.

Proves the maximum argument, exchange and residual inequalities, both score comparisons for the two-seat proof and two further budget bounds. The election constructions and flow argument remain on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
