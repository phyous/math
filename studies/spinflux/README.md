# From two thermal purities to four equal blocks in the Haldane entanglement spectrum

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/spinflux.pdf) · [Review](review.md) · [Lean](../../formal/Spinflux.lean)

For a spin-one Heisenberg antiferromagnet cut into two arcs of at least 66 sites each, the entire ground-state entanglement spectrum lies within 0.003785 in total variation of a common list with four identical blocks. The bound decays exponentially with the shorter length.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py spinflux` and `lean formal/Spinflux.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Exact arithmetic checks both input rows, three anisotropy ranges, the whole-spectrum error and the 35-bond estimate. A four-site model compares thermal derivatives against direct spin matrices.

The error is absolute and concerns squared Schmidt coefficients. Relative accuracy on small entries does not follow. The independent finite criterion needs numerical inputs for the application to this Hamiltonian.

StudySpinflux.chargeMoment formalizes the scalar sign transfer and quartet proves the telescoping budget. The transfer representation, reflected integral, spectral comparison and limit are written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
