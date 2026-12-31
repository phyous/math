# False peaks and faint-source recovery in one-bit quadratic-residue aperture imaging

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ghost.pdf) · [Review](review.md) · [Lean](../../formal/Ghost.lean)

With a simple linear decoder, our simulated camera kept a false peak at about 1.1% of a real one even after all counting noise was averaged away. We found a formula for that effect. It belongs to the decoder. A better decoder on the same frames mostly removes it.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ghost` and `lean formal/Ghost.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with numpy==2.3.5 python check.py
```

We checked 1,743 empty positions two ways and simulated 1,024 exposures at each of three frame counts. A target in the hardest spot moved from below to above the strongest false signal on the predicted sides of the threshold. In a separate test the simple decoder missed a faint source in all 500 trials. A decoder that corrects for the known shadows found it in 499.

A one-dimensional cyclic mask, independent photon counts and direct linear decoding of one-bit readings. These are model calculations. The formulas are limits for very long masks. With three or more sources the one that includes counting noise often fails at realistic sizes.

Checks finite product decomposition, the sign average, bracket algebra, all six collision witnesses, example constants and the recovery margin. The monodromy, probability limits and conditional transfer are written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
