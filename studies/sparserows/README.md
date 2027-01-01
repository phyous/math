# A geometric estimate for shared rows and a deterministic integer all-pairs shortest paths exponent of 2.8508883801

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/sparserows.pdf) · [Review](review.md) · [Lean](../../formal/Sparserows.lean)

For directed graphs on n vertices, the worst-case exponent for finding all shortest distances falls from just above 2.85320838 to 2.8508883801. The algorithm handles negative integer weights when no cycle has negative total weight.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py sparserows` and `lean formal/Sparserows.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Rational arithmetic checks every one of 16,384 binary basis coefficients, all seven price bounds, the moment estimates and the 28 charges. Three perturbed certificates are rejected.

The result is asymptotic on a signed word RAM with polynomially bounded integer weights. A practical crossover size is unknown. No claim is made for arbitrary real weights.

The standalone proof checks seven integer certificates and the rate change. A separate build checked the full signed word RAM statement using the shared-row machine construction.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
