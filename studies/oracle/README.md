# A universal additive threshold for sample monotonicity of Gaussian ridge regression

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/oracle.pdf) · [Review](review.md) · [Lean](../../formal/Oracle.lean)

Once the number of observations exceeds the number of features by a universal constant, one more Gaussian observation always improves the best expected prediction error for a nonzero signal. The same retuning rule helps every signal direction and every noise level.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py oracle` and `lean formal/Oracle.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Checks Gaussian moments, 36 scalar failures and 396 matrix identities. Independent quadrature finds five small-sample reversals among 336 comparisons, all at a tuning coefficient of 0.98.

The proof gives no practical cutoff. Some small samples get worse with the proposed retuning. It leaves the full conjecture open near and below interpolation and concerns expected risk for Gaussian features.

Checks a weighted moment inequality, positive signal and noise margins and cancellation of fourth moments over rational numbers.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
