# The optimal shrinking crescent for photon-limited spherical mapping

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/crescent.pdf) · [Review](review.md) · [Lean](../../formal/Crescent.lean)

In an ideal experiment we find exactly how fast the best crescent should narrow as the target detail gets finer. For degree 32, it gives about 26 times as much information per exposure as a half-lit view.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py crescent` and `lean formal/Crescent.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We checked the optimum with rational arithmetic, then integrated finite examples another way. For patterns of degree 32, a crescent about 9.5 degrees wide gave 25.7 times the information of the half-lit view in the model.

A static diffusely reflecting sphere, a point source, known geometry and freely chosen orientations. The sharp law is asymptotic. A real orbit may miss the best views.

Checks the peak bracket’s two truncated series signs, a series coefficient identity, the alternating tail ratio and the far-tail algebra.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
