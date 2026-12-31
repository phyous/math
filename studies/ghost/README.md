# False peaks and faint-source recovery in one-bit quadratic-residue aperture imaging

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ghost.pdf) · [Review](review.md) · [Lean](../../formal/Ghost.lean)

In our simulated camera, averaging 256 frames brought the biggest false peak down from 7.1% to 1.3% of a real peak. Even with all counting noise averaged away, about 1.1% remained. We found a formula for that effect.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ghost` and `lean formal/Ghost.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with numpy==2.3.5 python check.py
```

We checked 1,743 empty positions two ways and simulated 1,024 exposures at each of three frame counts. A target in the hardest spot moved from below to above the strongest false signal on the predicted sides of the threshold.

A one-dimensional cyclic mask, independent photon counts and direct linear decoding of one-bit readings. These are model calculations. Estimating the underlying light intensity first can remove this effect in the infinite-exposure limit.

Checks finite product decomposition, the sign average, bracket algebra, all six collision witnesses, example constants and the recovery margin. The monodromy, probability limits and conditional transfer are written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
