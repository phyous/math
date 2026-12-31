# The gravity fields invisible on Kepler arcs and how spin removes the finite-band ambiguity

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/flyby.pdf) · [Review](review.md) · [Lean](../../formal/Flyby.lean)

On one noncircular flyby past a stationary body, 27 of 121 independent combinations in a degree-ten gravity model can be completely invisible. Any known uniform spin removes this exact ambiguity in ideal continuous data.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py flyby` and `lean formal/Flyby.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

At degree ten one flight path detects 94 of 121 combinations. A second coplanar arc raises the number to 118. A known nonzero spin raises it to 121 for one arc. Exact arithmetic verifies these counts, and a slow-spin case shows how small the remaining signal can be.

Full acceleration or derivative tensors on prescribed Kepler arcs and a finite multipole model. A spacecraft’s tracking data may contain much less information.

Checks the orbit polynomial, a harmonic degree-five witness, the rotating residual and slow-spin suppression arithmetic.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
