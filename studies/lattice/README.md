# One cyclic Lennard–Jones statistic for finite-index averaging on planar lattices

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/lattice.pdf) · [Review](review.md) · [Lean](../../formal/Lattice.lean)

We found a test that can tell a crystal grid from its mirror image. Combining its averages over many cell sizes with a constant lets us approximate any shape statistic of finite variance in mean square.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py lattice` and `lean formal/Lattice.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

We compared direct sums over grid points with a separate Fourier calculation and checked how the value changes under reflection and a change of grid basis.

Ideal two-dimensional lattices of fixed area with reflections kept distinct. The approximation uses a growing collection of cell sizes. We give no guarantee of quick or stable recovery from noisy data.

Checks a local generating function, the oriented derivative identity and the finite-cell subtraction. The spectral spanning theorem uses written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
