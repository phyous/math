# A sharp endpoint bound for three early-universe length scales and its failure under recombination feedback

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/horizons.pdf) · [Review](review.md) · [Lean](../../formal/Horizons.lean)

Pedrotti argued in 2026 that shrinking three early-universe lengths by 7% takes expansion about 15% faster when the universe became transparent. When we let the gas react, an example needs only 8.05% there. Its extra expansion peaks earlier, at 24%.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py horizons` and `lean formal/Horizons.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

CAMB calculations at three table resolutions match all three target reductions to within one part in a million. In that example the predicted angle of the sound pattern is 6.95% too small compared with the reference. The example fails that extra test.

The sharp 22.3% bound is conditional on frozen ionization and a conserved component with bounded pressure. The lower-share example uses CAMB background calculations, and we prove no minimum for it. Neither value is a measurement or a fit to the sky.

Proves the weighted single-crossing comparison for finite rational sums and checks the squared-length identity. The continuum proof and CAMB calculations are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
