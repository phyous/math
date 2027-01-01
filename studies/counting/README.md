# Bulk and boundary statistics for overlapping measurements in gapped quantum spin chains

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/counting.pdf) · [Review](review.md) · [Lean](../../formal/Counting.lean)

With a unique, uniformly gapped ground state on large rings, the logarithm of the moment generating function splits into a term proportional to length and a boundary correction, with exponentially small error near zero. The variance per site vanishes exactly when the ground state is stationary under the measured interaction.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py counting` and `lean formal/Counting.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py && python3 wrapping.py
```

Exact calculations compare 204 cumulants, 168 edge moments and 75 pairs of line and ring measurements. Further tests change the signs, coefficients and boundaries.

The uniform analytic statement holds near zero. It requires a fixed local measurement and a uniform gap on sufficiently large periodic chains. It gives no general control of large tilts.

StudyCounting.unique_start proves uniqueness of the starting point of a short interval on a ring. Bulk and surface reconstruction are checked for integer sequences. The analytic bounds and quantum operator identities use the written argument.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
