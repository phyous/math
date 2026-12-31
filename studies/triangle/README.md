# Which telescope triangles determine a compact sky image from intensity correlations?

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/triangle.pdf) · [Review](review.md) · [Lean](../../formal/Triangle.lean)

Two patterns of eight bright spots look the same to every equilateral telescope triangle. Any other shape, used over a range of sizes and angles, can ideally tell compact images apart up to a shift or a half-turn. For most shapes that follows from known expansions.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py triangle` and `lean formal/Triangle.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We compared every pair and triple of points in the two images, including 512 ordered triples per image. With one unequal triangle the real parts of the signals differ by exactly 5/162.

Requires exact pair and triple intensity correlations, a fixed compact image and continuous scale and angle coverage. No finite observing run is guaranteed to recover an image.

Proves the bounded rotation sequence obstruction, the equilateral product identity and exact separation of the example on an unequal triangle. The complex analysis of image recovery is on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
