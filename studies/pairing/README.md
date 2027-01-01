# Identifying surplus and joint taste distributions in transferable-utility matching from population variation

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/pairing.pdf) · [Review](review.md) · [Lean](../../formal/Pairing.lean)

When exact population shares are known across sufficiently varied markets with common preferences, the pattern of matches and singles can identify both match values and differences in private tastes, up to a normalization. No payment data are required.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py pairing` and `lean formal/Pairing.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with numpy==2.6.0 --with scipy==1.18.1 python check.py --lp && uv run --python 3.12 challenge.py
```

Tests of small linear programs and synthetic markets check selected comparisons. The finest grid recovers central probabilities within 0.002 in the simulation. These examples do not measure the worst-case rate or sampling error.

The model assumes a connected graph with at least two allowed pairings, transferable utility, stable surplus and tastes, observable singles and population-level tables. The finite guarantee uses designed population mixes and uniform overlap. It does not cover sampling error from a finite group of people without a separate error model.

Checks the rational common-increment argument, a clearing bound, the alternating-average error recurrence and a utility-cut bound.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
