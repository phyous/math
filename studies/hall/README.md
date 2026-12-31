# Critical windows and the largest empty disk in a map of first-gap Hall labels

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/hall.pdf) · [Review](review.md) · [Lean](../../formal/Hall.lean)

Plotting magnetic fields against Hall labels leaves blank spots. Blomer, Risager and Shparlinski found how they scale. We find the constant. For large cell sizes up to Q the biggest blank disk has radius about 0.775/√Q, or 0.877/√Q with only sizes from Q/2 to Q.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py hall` and `lean formal/Hall.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

We calculated 40 Hall labels directly from the quantum states and certified six bounds by covering the whole map in small squares. With cell sizes through 1,024 the scaled radius lies between 0.778921 and 0.780782. Its limit is about 0.774962. With only sizes from 512 to 1,024 it is still about 1.7 percent below its limit. The computation is a consistency check. The constants come from the proof.

The map uses rational flux, the rectangular nearest-neighbor model and the first Hall gap label divided by cell size modulo one. The result measures label coverage. It does not predict the energy width or detectability of a gap.

Checks the integer coordinate identity and polynomial certificates behind the two covering constants. The uniform counting estimate, geometry and Mellin argument are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
