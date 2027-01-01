# A strict improvement to a uniform sensitivity coefficient for polynomial thresholds

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/grading.pdf) · [Review](review.md) · [Lean](../../formal/Grading.lean)

For a degree d polynomial on n bits, the average number of bits that flip its sign when reversed is at most (5/√(2π) − 1/43,000) d√n. Eight closely spaced tests force a gap between two earlier estimates.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py grading` and `lean formal/Grading.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 stress.py && uv run --python 3.12 challenge.py
```

Exact checks cover 7,260 entry costs, 713,008 binomial steps and 19 weighted cubes. An independent numerical test covers 288 further examples. Eighteen false variants failed.

The optimal universal coefficient is unknown. Even majority requires a limiting coefficient of about 0.798, while this upper bound is about 1.995.

StudyGrading checks three scalar steps. The separate complete Lean proof linked in §8 gives the rational coefficient for every polynomial in the competition model. It has passed local kernel replay.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
