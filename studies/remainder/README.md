# A four-frequency obstruction to complete monotonicity of normalized polygamma remainders

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/remainder.pdf) · [Review](review.md) · [Lean](../../formal/Remainder.lean)

A conjecture predicts alternating signs for derivatives of a function that measures an approximation error. At argument 100, for the order-100 polygamma function, the signs hold through derivative 32 and wrong at derivatives 33 and 34.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py remainder` and `lean formal/Remainder.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Integer bounds at two precisions enclose the derivatives. A separate rational certificate proves failure for all polygamma orders of at least 32 when no Bernoulli terms are kept.

The original paper’s proved inequalities for the low derivatives still hold. The new result refutes a proposed extension. The smallest failing order is unknown.

Checks the four-frequency polynomial on each atom and on finite sums, the contradictory moment bounds, and a scalar error estimate. Analytic continuation and coefficient enclosures are separate arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
