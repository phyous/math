# A sharp compatibility transition for independent Haar bases

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/randombases.pdf) · [Review](review.md) · [Lean](../../formal/Randombases.lean)

At twice the threshold visibility for steering with all projective measurements, the number of random bases needed is about 2.678 times the dimension divided by its natural logarithm. At just 10% above threshold the factor grows to about 50.09.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py randombases` and `lean formal/Randombases.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 144 Gaussian covariance blocks, 77 angular eigenrelations and an exact 2,187-outcome parent with all 21 prescribed marginals. A linear correction fails positivity at 129 outcomes.

These are large-dimension limits for complex Haar bases and white noise at fixed relative distance above threshold. Other designs may use fewer settings. The number of repetitions per setting is a separate question.

Checks a rational regression identity, linear and quadratic marginal averages over independent rows and the scalar square-root bound. The probability estimates are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
