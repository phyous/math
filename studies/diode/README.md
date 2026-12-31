# How the number of conductivity laws limits rectification in a layered rod

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/diode.pdf) · [Review](review.md) · [Lean](../../formal/Diode.lean)

For materials with U-shaped conductivity curves the best ratio of heat flow in opposite directions grows like the square of the number of materials, if their conductivity contrast can keep growing. Earlier bounds cap the ratio at three for straight-line curves.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py diode` and `lean formal/Diode.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The four-layer ratio lies between 21.402 and 21.403. All 23 different orders of the same layers give less than 8.339 in the designated direction. The paper supplies bounds for other numbers of materials.

One-dimensional steady heat flow with ideal contacts. The construction needs ever more extreme materials. A fixed upper and lower conductivity would cap the gain regardless of the number of layers.

Checks the forward integral bound for arbitrary ordered rational partitions in the quadratic design, its reverse formula and a cubic inequality. The general degree theorem is on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
