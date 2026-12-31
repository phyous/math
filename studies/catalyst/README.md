# Exact efficiency of a two-stroke quantum heat engine at fixed catalyst dimension

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/catalyst.pdf) · [Review](review.md) · [Lean](../../formal/Catalyst.lean)

We found the best possible efficiency for a helper with any given number of states. In one example, three states raise efficiency from half to two thirds. Even the best ten-state helper can’t improve on that. The next gain takes eleven.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py catalyst` and `lean formal/Catalyst.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We tried all 40,320 ways to permute eight joint states at each of three temperature settings. At one boundary the tempting extra gain moves no heat at all. The largest possible efficiency changes only after the temperature passes that boundary.

Two finite quantum systems start in thermal equilibrium with separate baths. The helper must return to its original state. We maximize efficiency, with no guarantee of useful power or an easy physical implementation.

Checks rational inequalities for closed and open transfer paths and exact integer bounds for all four efficiency plateaus. The quantum model and graph decomposition are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
