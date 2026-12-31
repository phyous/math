# A channel-count threshold and a sharp one-mode uncertainty bound for heat emission

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/heatmodes.pdf) · [Review](review.md) · [Lean](../../formal/Heatmodes.lean)

A single electronic channel puts a stricter limit on how quietly heat can flow. When reverse transmission must be at least half the forward value at the measured lead, the uncertainty ratio cannot drop below 0.73794. Two channels and five reservoirs can reach about 0.72606.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py heatmodes` and `lean formal/Heatmodes.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Exact rational bounds certify both global limits at a return fraction of one half and the five-reservoir example. Direct calculations test 480 random unitary scattering matrices.

The bound concerns stationary, elastic and noninteracting electrons. The reported limits allow narrow filters and heat currents tending to zero. They do not guarantee a prescribed cooling rate.

Checks the endpoint comparison, the shot and thermal noise identity, the shifted matrix spectrum and algebra behind two scalar bounds.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
