# Critical windows and the largest empty disk in a map of first-gap Hall labels

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/hall.pdf) · [Review](review.md) · [Lean](../../formal/Hall.lean)

We found the size of the largest blank spot on a map of magnetic fields and quantum Hall labels. Doubling the precision requires roughly four times the maximum cell size. Even a thin diagonal of points changes the answer.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py hall` and `lean formal/Hall.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

We calculated 40 Hall labels directly from the quantum states and certified six bounds by covering the whole map in small squares. With cell sizes through 1,024 the scaled radius lies between 0.778921 and 0.780782. Its limit is about 0.774962.

The map uses rational flux, the rectangular nearest-neighbor model and the first Hall gap label divided by cell size modulo one. The result measures label coverage. It does not predict the energy width or detectability of a gap.

Checks the integer coordinate identity and polynomial certificates behind the two covering constants. The uniform counting estimate, geometry and Mellin argument are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
