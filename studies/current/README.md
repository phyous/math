# Unbounded current fluctuations at fixed affinity and mean in a seven-site repulsive lattice gas

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/current.pdf) · [Review](review.md) · [Lean](../../formal/Current.lean)

Particles that cannot pass and only repel one another can produce arbitrarily large current noise, even as both the drive and a positive mean current stay fixed.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py current` and `lean formal/Current.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run check.py && uv run --python 3.12 challenge.py
```

A full interval solve at affinity 2 and energy scale 20 gives a noise ratio between 75,113 and 75,114 times the conjectured ceiling. With affinity 0.001 and scale 24 the ratio is already above two.

The construction uses a pronounced shoulder in a decreasing pair potential. It leaves the specific ballistic, ordinary exclusion and charged-channel calculations intact.

Lean checks all 128 configurations, the low-energy graph, the four adjacent escape configurations at height one and bounded descent paths for every excited state.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
