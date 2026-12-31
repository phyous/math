# Venue breaks force excess carry-over in round-robin leagues

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/fixture.pdf) · [Review](review.md) · [Lean](../../formal/Fixture.lean)

We built a 20-team season with the fewest possible venue repeats and none in round 2 or the last round. It scores 896 for uneven opponent sequences, where lower is better. The best published score we found for such seasons was 1,172. We also proved that large leagues cannot perfect both measures.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py fixture` and `lean formal/Fixture.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The four saved seasons improve on the 2022 table of Xue, Ma and Shigeno for seasons of this kind at 14, 16, 18 and 20 teams. Two counting programs agree and a separate enumeration checks 117,600 pairs of transitions. Lean checks the complete 20-team season.

We compare only seasons with the fewest venue repeats and none in round 2 or the last round. Seasons with more venue repeats can score lower. Çavdaroğlu and Atan published a 20-team season in 2022 that scores 506 with 44 repeats, against our 18. Our proven lower limit at 20 teams is 484, far below 896, so the best possible score remains open. The 42% figure may not be the best possible either. A lower score does not demonstrate improved match outcomes.

Checks every fixture, venue restriction, break count and carry-over score of the 20-team schedule. Also checks one intersection inequality. The cut and limiting arguments remain in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
