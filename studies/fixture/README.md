# Venue breaks force excess carry-over in round-robin leagues

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/fixture.pdf) · [Review](review.md) · [Lean](../../formal/Fixture.lean)

We built a 20-team season with the minimum 18 repeats of a home or away assignment. It also cuts a published score for uneven opponent sequences from 1,172 to 896. We proved there is a limit to improving both measures at once.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py fixture` and `lean formal/Fixture.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The four saved seasons improve the published comparison at 14, 16, 18 and 20 teams. Two counting programs agree and a separate enumeration checks 117,600 pairs of transitions. Lean checks the complete 20-team season.

The score counts how often a team plays one opponent immediately after another, including the wrap between seasons. It measures schedule balance. A lower score does not demonstrate improved match outcomes. The best possible score for 20 teams remains open here.

Checks every fixture, venue restriction, break count and carry-over score of the 20-team schedule. Also checks one intersection inequality. The cut and limiting arguments remain in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
