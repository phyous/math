# A shortest symmetric four-angle laminate with cubic depth tolerance

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/laminate.pdf) · [Review](review.md) · [Lean](../../formal/Laminate.lean)

A mirrored panel needs 128 layers for exact balance under every cubic change of stiffness with depth in this model. If the outer edge is 10% stiffer following a quadratic curve, a carefully chosen 48-layer stack already comes within 0.2% of balance.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py laminate` and `lean formal/Laminate.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 crosscheck.py && python3 laminate_tolerance.py
```

Two enumerations find 29,505 ways to group the layers at the exact minimum. A separate search minimizes the spread for thinner stacks, then checks the stiffness integrals with exact fractions.

Equal-thickness mirrored layers with four specified directions, a generic anisotropic ply and a shared stiffness drift through cubic order. The design is a calculation. Its strength and manufacturability remain untested.

Checks all moments needed for the witness, the eight right angles, the two-ply run bound, and failure at the next even moment. The minimum comes from C++ enumeration. Replay requires a C++17 compiler.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
