# A uniform precision limit for distinguishing reflected lattices by averages over sublattices

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/lattice.pdf) · [Review](review.md) · [Lean](../../formal/Lattice.lean)

Two crystal grids can differ in shape by about 0.025 in the natural distance, yet a test designed to detect reflections differs by less than four parts in ten to the twenty-second at every cell size.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py lattice` and `lean formal/Lattice.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 lattice_noise.py
```

We compared direct sums over grid points with a separate Fourier calculation and checked how the value changes under reflection and a change of grid basis.

Two-dimensional unit-area lattices with reflections kept distinct and a specific statistic. The error bound is worst case. Independent noise that averages away would give a different problem.

Checks a local generating function, the oriented derivative identity and the finite-cell subtraction. The spectral spanning theorem uses written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
