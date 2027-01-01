# A strict improvement to a uniform sensitivity coefficient for polynomial thresholds

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/grading.pdf) · [Review](review.md) · [Lean](../../formal/Grading.lean)

For polynomial thresholds on the Boolean cube the average sensitivity is at most (5/√(2π) − 10⁻⁶) times the degree times √n. An identity tested near the center of the spectrum rules out approaching equality in two earlier bounds together.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py grading` and `lean formal/Grading.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 stress.py && uv run --python 3.12 challenge.py
```

Exact arithmetic covers 19 weighted cubes, all individual diagonal entries in the localized identity, 1,225 spectral identities and 30,430 profile steps. A separate numerical implementation tests 288 models.

The optimal universal coefficient is unknown. Even majority requires a limiting coefficient of about 0.798, while this upper bound is about 1.995.

StudyGrading checks the cancellation of the two estimates and the final implication from the smoothed test to a saving of 10⁻⁶. The matrix inequalities, test averages and uniform comparison are proved in writing.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
