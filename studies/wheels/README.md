# The exact matrix dimension for the 35-vertex Sidorenko moment formula

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/wheels.pdf) · [Review](review.md) · [Lean](../../formal/Wheels.lean)

Twelve is the smallest even matrix size for which the full set of moment formulas in OpenAI’s 35-vertex Sidorenko construction holds. At size ten a single event contributes 2,048 times the predicted limit as the field grows.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py wheels` and `lean formal/Wheels.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py && python3 traces.py && uv run --python 3.12 incidences.py
```

Two verifiers check the complete certificate. Further comparisons cover 6,962 short cycles by enumeration and 8,000 six-step walks by exact spectral calculations.

The 35-vertex counterexample is due to OpenAI. Our result concerns its full family of moments as the field grows. It gives no explicit field size, smallest graph or improvement to the separate residual score.

Seven results include a positive matrix comparison, a bound splitting one exponent over six faces and extraction of a strict saving. The geometry, spectra and exhaustive integer calculation remain separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
