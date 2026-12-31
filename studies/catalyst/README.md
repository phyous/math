# Imperfect catalyst return and best efficiency in two-stroke heat engines with any finite levels

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/catalyst.pdf) · [Review](review.md) · [Lean](../../formal/Catalyst.lean)

A tiny engine can borrow a small helper. We found exactly how much extra work it can seem to give if the helper comes back slightly changed. We also extend Ruge Lin’s best efficiency for each helper size from two-level bodies to bodies with any finite number of levels.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py catalyst` and `lean formal/Catalyst.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We tried all 40,320 ways to permute eight joint states at each of three temperature settings. We also checked an example with three-level bodies and one where the helper comes back changed. In the example shown, the best efficiency with nineteen helper states allows less than one hundredth of the work that the engine gives without a helper.

Two finite quantum systems start in thermal equilibrium with separate baths. The law for a changed helper covers one stroke, is exact for small changes and does not count the cost of repairing the helper. We maximize efficiency. The work at the best efficiency can be close to zero.

Checks rational inequalities for closed and open transfer paths and exact integer bounds for all four efficiency plateaus. The quantum model and graph decomposition are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
