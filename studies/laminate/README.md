# A shortest symmetric four-angle laminate with cubic depth tolerance

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/laminate.pdf) · [Review](review.md) · [Lean](../../formal/Laminate.lean)

We found a 128-ply design that keeps this balance under a family of stiffness changes through the panel. Our exhaustive search found no shorter design in the class. Without those changes, 48 plies suffice.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py laminate` and `lean formal/Laminate.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 crosscheck.py
```

The search found 29,505 partitions at 128 layers. Only one can achieve eight right-angle transitions. A direct integration over 97 directions confirmed equal response for the new stack and exposed a difference in the 48-layer comparison.

Equal-thickness mirrored layers with four specified directions, a generic anisotropic ply and a shared stiffness drift through cubic order. The design is a calculation. Its strength and manufacturability remain untested.

Checks all moments needed for the witness, the eight right angles, the two-ply run bound, and failure at the next even moment. The minimum comes from C++ enumeration. Replay requires a C++17 compiler.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
