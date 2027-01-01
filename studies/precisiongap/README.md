# Unbounded separation of single-copy estimation from the Nagaoka–Hayashi relaxation

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/precisiongap.pdf) · [Review](review.md) · [Lean](../../formal/Precisiongap.lean)

The best single-copy measurement can cost arbitrarily more variance than a widely studied matrix bound predicts. In one family the discrepancy grows as the square root of the system dimension.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py precisiongap` and `lean formal/Precisiongap.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && python3 challenge.py && uv run --python 3.12 stress.py
```

Constructs Pauli operators and primal and dual matrices, checks graph powers through 125 parameters, tests conditional Gaussian covariances directly and verifies 140 nonuniform-state contractions.

The random construction proves existence. The exact examples use many qubits. These are local asymptotic costs and the largest possible discrepancy as a function of dimension is still unknown.

Proves the weighted contraction with its special diagonal term, a five-cycle edge inequality and polynomial identities for the pentagon certificates. The operator arguments are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
