# Sampling thresholds and optimum-sensitive regret in online bin packing

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/forecast.pdf) · [Review](review.md) · [Lean](../../formal/Forecast.lean)

Pack a random fraction first, then accept the rest in any order. To make the average percentage of extra bins vanish, the sample fraction times the optimal bin count must grow without bound. This condition also suffices.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py forecast` and `lean formal/Forecast.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 109,866 sample and arrival lists, 46,638 cases with gradually released slots, 242 exact bin fillings and eight exact sampling comparisons.

The full curve assumes sampled items are packed first, with no later moves, and allows the list length to vary. The efficient algorithm has an additional logarithmic term. The random-order bounds may admit further improvements.

Seven theorems check a bound for gradually released slots and prove which small item must share a particular bin in the near-complete-sample example.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
