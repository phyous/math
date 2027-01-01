# Sharp observation bounds for threshold attribution and a 17-run reconstruction of the FaIR climate experiment

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/thermostat.pdf) · [Review](review.md) · [Lean](../../formal/Thermostat.lean)

In a 14-factor climate experiment, 17 annual temperature histories recover every factor’s share of warming above a threshold. Across three scenarios we checked all 49,152 combinations directly. The largest temperature difference was below five quadrillionths of a degree.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py thermostat` and `lean formal/Thermostat.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Three scenarios, four thresholds and 49,152 control trajectories. A separate calculation uses rounded temperatures and exact rational attribution weights. The offline replay uses the saved outputs.

The proof uses prescribed concentrations, fixed dynamics and specified gas overlaps. The lower bound applies to a class of unknown temperature responses. Full knowledge of the underlying equations can change the query count.

Checks the row elimination argument for the pair interactions, slope identities, the hidden scalar response and a reconstruction identity over the rationals. The physical assumptions and numerical simulations are outside Lean.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
