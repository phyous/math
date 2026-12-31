# Critical relaxation and a density crossover for anticipatory traffic

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/traffic.pdf) · [Review](review.md) · [Lean](../../formal/Traffic.lean)

In a traffic model where pairs of cars can move together, simulations by Fukś in 2004 suggested how fast the flow settles at the first slowdown. We prove that rate and find the exact size of the gap. Late in a run, halving it takes about four times the updates.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py traffic` and `lean formal/Traffic.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

We compared two descriptions of a traffic update on 16,369 short circular roads. We also simulated 20 roads of 32,768 sites each. At update 512 they gave a scaled gap of 0.268 with a sampling error of 0.013. The exact limit is 0.256.

A deterministic road model with random initial positions. We use published results of Kujala and Lukka for the exact transition density and for counting the final groups of cars. The decay law itself is derived here. Real driving behavior is outside the model.

Checks how adjacent zero gaps travel, when a group can appear or vanish, the queue identities and a polynomial factorization. The probability limit has a written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
