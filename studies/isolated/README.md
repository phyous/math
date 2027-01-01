# Exponential accuracy and exact multiplicity of isolated spin-chain levels on periodic rings

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/isolated.pdf) · [Review](review.md) · [Lean](../../formal/Isolated.lean)

In a finite-range translation-invariant spin chain with a unique ground state and a uniform gap on all large rings, a cluster isolated from two-excitation sums has the same number of levels on every sufficiently large ring at nearby allowed momenta. At each such momentum its energies and combined local spectral weights converge exponentially.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py isolated` and `lean formal/Isolated.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

The replay checks 21,777 cut cases and 1,025 momenta in a two-band example. A separate rational calculation encloses the bound-pair energy and weight on 27 odd rings.

This applies near an isolated positive level outside the two-excitation sums. It gives no numerical starting length and no separate intensities for individual crossing branches.

StudyIsolated.quotient checks the Rayleigh quotient comparison. Three identities check the boundary equations and energy difference for the interacting example. The spectral and locality arguments are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
