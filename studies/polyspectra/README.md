# The hitting time for uniform recovery from random high-order Fourier products

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/polyspectra.pdf) · [Review](review.md) · [Lean](../../formal/Polyspectra.lean)

For long signals sampled uniformly at random, recovery usually becomes possible exactly when the last frequency first appears. That takes a logarithmic factor more samples than a published conjecture proposed. We extend earlier theorems by Shuyang Xu and others.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py polyspectra` and `lean formal/Polyspectra.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We found a seven-frequency example where every frequency appears but a sign is still ambiguous. At first coverage, 37 of 40 trials succeeded for complex signals of length 96, compared with two of 40 at length 12. The guarantee concerns the limit as signals grow.

Uniform ordered entries of fixed order at least three, with or without replacement. Asymptotic, noiseless, nonzero Fourier coefficients. Small cases can fail even after coverage.

Checks three abelian-group identities, two singleton count inequalities and a covered seven-frequency counterexample with an extra sign ambiguity.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
