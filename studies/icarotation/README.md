# Sharp sample complexity of rotation estimation in equally spaced overcomplete independent component analysis

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/icarotation.pdf) · [Review](review.md) · [Lean](../../formal/Icarotation.lean)

With two sensors and equally spaced mixing lines, adding one independent source eventually multiplies the observations needed to recover their common rotation by about 10.69 in the benchmark case with excess kurtosis four.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py icarotation` and `lean formal/Icarotation.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Compares 308 complex products, 54 Hessian entries and 31 leading Hermite coefficients. Sixteen radial integrations reproduce two published benchmarks and test six additional cases. Twenty small perturbations test using an estimated kurtosis.

The source family, source count, common column norm and exact spacing are known. The explicit exponential formula takes fixed positive kurtosis. The estimator also works with unknown kurtosis but does not prescribe when to stop sampling.

Checks the rotation subtraction, radial polynomial recurrence, a derivative sign identity and rational inequalities giving strict curvature.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
