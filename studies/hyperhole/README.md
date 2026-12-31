# Two scalar instability thresholds for hyperbolic black holes and an equivalence with Selberg’s bound

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/hyperhole.pdf) · [Review](review.md) · [Lean](../../formal/Hyperhole.lean)

For a black hole with a negatively curved horizon in a model universe, changing how the field reflects at the edge of space shifts the critical temperature by a factor of 49.3.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py hyperhole` and `lean formal/Hyperhole.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Exact integer interval arithmetic checks both sides of each transition and two further pairs for wrapped horizons. The two plane thresholds are about 0.381206 and 0.007733 times the temperature at zero mass parameter.

Linear conformal scalar in four-dimensional anti-de Sitter space. The factor applies to the hyperbolic plane. On finite-area quotients we exclude disturbances constant across the horizon.

Verifies four algebraic identities for the radial energy and two rational controls. Python certifies the transition brackets.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
