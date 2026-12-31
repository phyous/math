# A four-hop reliability certificate and diameter transitions for PolarFly

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/polarfly.pdf) · [Review](review.md) · [Lean](../../formal/Polarfly.lean)

If each cable fails independently with 55% probability, the chance every pair in a 993-router PolarFly network still connects within four steps is at least 97.30%. Simulations put it near 98.5%.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py polarfly` and `lean formal/Polarfly.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 polar_quota.py && python3 polar_paths.py
```

Checks 344,904 small cases and 1,950 exact comparisons for the fixed number of surviving cables. Two simulations with 20,000 trials each illustrate how conservative the bounds are.

The calculation covers the unexpanded 993-router PolarFly graph and independent link failures. Shared outages can destroy the guarantee. The result concerns path length, with no claim about throughput or congestion.

Verifies the pair-count total and the finite sum giving less than 6.7% failure probability by integer arithmetic. The graph proof, probability inequalities and large-system limit are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
