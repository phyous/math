# How much polarized dust can imitate a frequency-independent microwave signal?

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/dustscreen.pdf) · [Review](review.md) · [Lean](../../formal/Dustscreen.lean)

Four dust clouds in our model can imitate the same tiny signal from the early universe at four microwave frequencies. With the dust limit we chose, they can hide about 7.665 nanokelvin even if we know their total brightness.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py dustscreen` and `lean formal/Dustscreen.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The replay checks nine combinations of channel sets and error limits. It bounds the whole allowed range of dust temperatures and spectra. With a 5 nanokelvin allowance the guaranteed gain from adding 270 GHz is under 0.0005 nanokelvin.

A stress test using nominal frequencies, a specified range of dust properties and no other foregrounds. It measures a worst case and does not estimate contamination in an actual sky map.

Checks the indistinguishable pair, weight normalization and curvature constants. The continuous bounds use a separate Python interval calculation.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
