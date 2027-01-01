# Sharp multiplicity and dimension bounds for unlinked linear regression with independent predictors

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/unlinked.pdf) · [Review](review.md) · [Lean](../../formal/Unlinked.lean)

For independent predictors of unit variance with at most one Gaussian, two predictors allow at most eight coefficient vectors. With three or more, the largest possible dimension of the solution set is the number of predictors minus two. If all moments exist, a sharp factorial bound replaces the continuum.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py unlinked` and `lean formal/Unlinked.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Compares 62,464 finite coefficient rows, all 5,040 orders of seven geometric blocks and 288 rigorously bracketed points in a three-predictor continuum.

Predictors have unit variance and at most one is Gaussian. Candidate models share the same independent noise law. This is a population identifiability result and gives no finite-sample reconstruction guarantee.

Checks the moment growth step, factorial induction from coordinate covers, separation of dilation intervals, block concatenation and density inequalities.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
