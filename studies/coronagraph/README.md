# A sharp small-star leakage limit with unknown brightness and planet position angle

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/coronagraph.pdf) · [Review](review.md) · [Lean](../../formal/Coronagraph.lean)

For a very small star with unknown bright patches, the new filter cuts worst-case glare by a factor of 2.23 compared with a design for a uniform star. The factor is 34.26 against a filter that blocks ten simple light patterns exactly.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py coronagraph` and `lean formal/Coronagraph.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 flat.py && uv run --python 3.12 finite.py
```

A rational calculation checks the uniform-disk design. An independent calculation encloses the optima for four nonzero stellar radii, checking every point on each disk and including bounds for omitted modes.

One wavelength, a clear circular aperture, perfect alignment and ideal mixing of light. The factors compare the small-star limit. No improvement in detection rate has been established.

Checks the dual square identity, the residuals for quadratic projections and the quartic expansion. The optical reduction and numerical enclosure are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
