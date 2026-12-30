# Which sky moments can a finite pulsar timing array recover exactly?

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/pulsars.pdf) · [Review](review.md) · [Lean](../../formal/Pulsars.lean)

In a common timing model, three pairs of pulsars pointing in exactly opposite directions along three perpendicular axes can measure the total power from any sky. Without opposite pairs, even perfect measurements can miss some power.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py pulsars` and `lean formal/Pulsars.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

For three pulsars, two positive model skies give exactly the same pair signals yet differ in total power by a factor of 8/7. Direct polarization calculations at 8,192 directions check the response formula.

Expected cross correlations in the unpolarized Earth-term approximation. The bound applies to a specific balanced six-pulsar geometry. Noise, coherent pulsar terms and real survey performance are outside it.

Checks polynomial intersection and timing-response identities, including the displaced-pair formulas and the arithmetic for two skies with equal signals. The classification proof is in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
