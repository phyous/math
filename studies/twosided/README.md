# Inverse fees, payment propagation and a deterministic integer 3SUM exponent of 1.81453865

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/twosided.pdf) · [Review](review.md) · [Lean](../../formal/Twosided.lean)

In a model for pricing tensor computations, a sufficiently small initial payment change bounds the effect of a larger fee increase with a factor linear in the ratio of the steps. Applied to a recent integer 3SUM analysis, the result lowers the claimed time exponent from 1.81453948 to 1.81453865.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py twosided` and `lean formal/Twosided.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Rational arithmetic bounds all 46 cases. A separate calculation checks the 736 corners of these cases and 37,162 small groups used in the cancellation rule.

The linear bound assumes a two-point curvature inequality and a small initial response. The 3SUM application uses the written proofs of a recent preprint for polynomially bounded integers, including signed counts at every target. The gain is asymptotic.

The site proof checks the two algebraic case bounds. A Lean supplement checks scalar convexity, quadratic minimization and transfer under stated hypotheses. The multivariate analysis, tensor reduction and word-RAM algorithm rely on written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
