# The exact simultaneous pebbling threshold in large Kneser graphs

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/disjoint.pdf) · [Review](review.md) · [Lean](../../formal/Disjoint.lean)

In disjointness graphs built from sufficiently large sets, the game needs only one pebble per site in total to guarantee a delivery anywhere, even with arbitrary starting piles. The proof also finds the exact limit of this efficiency for multiple deliveries.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py disjoint` and `lean formal/Disjoint.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checked the potential on 1,236,664 directed edges across 16 graphs. Separate path searches replayed 1,988 moves in 26 tests at the proposed boundary.

The theorem applies for all sufficiently large set sizes. It gives no numerical cutoff and leaves the individual game on 5-subsets of 11 labels open.

Eleven proofs cover a potential for arbitrary sequences of moves, two obstructions and the exact integer budgets at the delivery thresholds.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
