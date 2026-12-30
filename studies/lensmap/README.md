# Local mass changes invisible to wave optics on finitely many source tracks

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/lensmap.pdf) · [Review](review.md) · [Lean](../../formal/Lensmap.lean)

We constructed two different mass maps that bend waves exactly alike at every frequency, even for sources moving along several chosen paths. Moving a source off those paths can reveal the difference.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py lensmap` and `lean formal/Lensmap.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Twelve travel-time histograms match exactly. Changing one sign spoils all twelve. Off the selected tracks two numerical grids give a nonzero integral of about 0.00012683.

Exact scalar thin-lens result. The multiple-path examples are specially constructed for parallel tracks at one source distance. The result gives no estimate of their prevalence in actual galaxies.

Verifies the cancellation formula for any number of binary choices, the effect of a unit phase factor and numerical bounds for the physical example. The analytic lens construction is separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
