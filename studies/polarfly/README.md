# A four-hop reliability certificate and diameter transitions for PolarFly

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/polarfly.pdf) · [Review](review.md) · [Lean](../../formal/Polarfly.lean)

If every cable independently has a 55% chance of failing, we proved a better than 93.3% chance that every pair of routers in this network can still communicate in four steps or fewer. At 52% failure, the guarantee rises above 99.5%.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py polarfly` and `lean formal/Polarfly.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The pair census covers 492,528 pairs. We checked every one of 512 link patterns on the smallest graph and compared the exact rational calculation with the integer certificate in Lean.

The calculation covers the unexpanded 993-router PolarFly graph and independent link failures. Shared outages can destroy the guarantee. The result concerns path length, with no claim about throughput or congestion.

Verifies the pair-count total and the finite sum giving less than 6.7% failure probability by integer arithmetic. The graph proof, probability inequalities and large-system limit are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
