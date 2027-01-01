# Identifying surplus and joint taste distributions in transferable-utility matching from population variation

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/pairing.pdf) · [Review](review.md) · [Lean](../../formal/Pairing.lean)

Across markets with the same underlying preferences, changes in type populations alone can reveal both what each match is worth and how private tastes vary. No transfers need to be observed.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py pairing` and `lean formal/Pairing.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with numpy==2.6.0 --with scipy==1.18.1 python check.py --lp && uv run --python 3.12 challenge.py
```

Checks 100 changed markets, 2,793 discrete utility vectors and two linear programs. A separate simulation recovers central probabilities to within 0.002 on its finest grid of synthetic markets.

The model assumes a connected graph with at least two allowed pairings, transferable utility, stable surplus and tastes, observable singles and population-level tables. The finite guarantee uses designed population mixes and uniform overlap. It does not cover sampling error from a finite group of people without a separate error model.

Checks the rational common-increment argument, a clearing bound, the alternating-average error recurrence and a utility-cut bound.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
