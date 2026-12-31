# Critical relaxation and a density crossover for anticipatory traffic

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/traffic.pdf) · [Review](review.md) · [Lean](../../formal/Traffic.lean)

In a model where pairs of cars can move together, simulations in 2004 suggested a pattern at the first slowdown. We proved it. Late in the run, halving the gap to steady traffic flow takes about four times as many updates.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py traffic` and `lean formal/Traffic.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

We compared two descriptions of a traffic update on 16,369 short circular roads. We also simulated 20 roads of 32,768 sites each. At update 512 they gave a scaled gap of 0.268, close to the 0.259 estimated from the random walk.

A deterministic road model with random initial positions. We use the published steady flow result for the exact transition density. The decay law in terms of group statistics is derived here. Real driving behavior is outside the model.

Checks how adjacent zero gaps travel, when a group can appear or vanish, the queue identities and a polynomial factorization. The probability limit has a written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
