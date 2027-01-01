# An essential-spectrum theorem and analytic dispersion branches for gapped spin chains

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/dispersion.pdf) · [Review](review.md) · [Lean](../../formal/Dispersion.lean)

Consider a translation-invariant finite-range spin chain with a unique ground state and a uniform gap on every large ring. In a continuous choice of momentum fibers, at every momentum the essential excitation energies of the infinite chain are exactly sums of two positive excitation energies with that total momentum. Elsewhere the spectrum locally follows finitely many analytic curves.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py dispersion` and `lean formal/Dispersion.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

The pair example passes 1,275 exact moment comparisons. A finite-pattern challenge checks 75,660 cuts after changing coordinates by an alternating circuit.

The hypothesis concerns all sufficiently large periodic rings. The theorem determines spectral sets. It allows flat bands and extra levels inside continua and gives no scattering completeness result.

StudyDispersion.disagreement, near and both_sides verify the cut counts, boundary loss and separation in (11)–(12). Construction of the analytic representation, support and essential-spectrum identities remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
