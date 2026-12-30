# A sharp small-star leakage limit with unknown brightness and planet position angle

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/coronagraph.pdf) · [Review](review.md) · [Lean](../../formal/Coronagraph.lean)

An ideal planet finder that mixes light waves before blocking them could pass about 1/34 as much worst-case starlight as the best filter that fully blocks the ten simplest patterns. Both keep half the planet light in the small-star limit.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py coronagraph` and `lean formal/Coronagraph.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Rational bounds put the limiting ratio between 34.26 and 34.27. In a small finite example, if the actual radius was 20% larger than assumed, the comparison filter passed 4.57 times as much light at that same outer edge.

A circular aperture, one wavelength, a planet two diffraction units from the star and ideal coherent mode mixing. The ratio compares limiting geometric leakage coefficients. It is not a measured gain on a telescope.

Checks the dual square identity, the residuals for quadratic projections and the quartic expansion. The optical reduction and numerical enclosure are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
