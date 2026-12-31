# The optimal shrinking crescent for photon-limited spherical mapping

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/crescent.pdf) · [Review](review.md) · [Lean](../../formal/Crescent.lean)

In theory a thin crescent shows the finest detail, as Cowan and colleagues noted in 2009. We find its best width when only photon noise matters. At degree 32 it gives about 26 times the information of a half-lit view. A 1% background cuts that to about 6.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py crescent` and `lean formal/Crescent.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We checked the optimum with rational arithmetic, then integrated finite examples another way. For patterns of degree 32, with features roughly six degrees across, and no background light, a crescent about 9.5 degrees wide gave 25.7 times the information of the half-lit view. With background at 1% of the half-lit signal it gave 3.4 times. A wider crescent of about 23 degrees gave 5.8.

A static diffusely reflecting sphere, a point source, known geometry and freely chosen orientations. The sharp law assumes no background light and is asymptotic. Any fixed background removes the gain in scaling. A real orbit may miss the best views.

Checks the peak bracket’s two truncated series signs, a series coefficient identity, the alternating tail ratio and the far-tail algebra.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
