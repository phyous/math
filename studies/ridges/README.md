# A larger quadratic lower bound for modes of equal-weight planar Gaussian mixtures

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ridges.pdf) · [Review](review.md) · [Lean](../../formal/Ridges.lean)

A mixture of k planar Gaussian densities with equal weights can have at least (2/3 + 1/10368)k² peaks up to a linear error. This exceeds the leading coefficient of two thirds in a recent open question.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ridges` and `lean formal/Ridges.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py && python3 assembly.py
```

Rational exponential bounds, direct integer enumeration of the matches, and a numerical search of the full secondary patterns with 38, 152 and 608 distinct stationary peaks.

The leading improvement is small. The proof allows extreme variances, large separations and peaks carrying little probability. It establishes an existence bound, with no claim that a finite sample can resolve those peaks.

Checks the integer counts for the matched triples and the exact rational comparisons used in several local derivative signs. The analytic limits are written out.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
