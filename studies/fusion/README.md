# Subspace fusion from high-dimensional entangled pairs with the minimum number of ancillary photons

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/fusion.pdf) · [Review](review.md) · [Lean](../../formal/Fusion.lean)

For a three-level output, success can approach one half but can never exceed it. If the surviving photons cannot be filtered, the optimal probability falls in proportion to the inverse of the number of input modes.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py fusion` and `lean formal/Fusion.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 --with numpy==2.6.0 python check.py --numeric && uv run --python 3.12 challenge.py
```

Checks 62,720 optical records exactly, plus 64 four-port choices and 3,267 Fourier port assignments. An optional test checks 6,602 more records and 5,440 random-matrix label tuples.

The circuit uses one fixed passive interferometer, exactly d−2 auxiliary photons and ideal counting. The input pairs are maximally entangled. More photons, adaptive optical measurements and approximate outputs are outside the bounds.

Checks the three-mode alternating matrix identities, the scalar eigenvalue argument, the finite trace inequality and a product-vector error inequality on rational data.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
