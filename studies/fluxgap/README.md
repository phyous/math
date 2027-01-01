# Sharp sensitivity of excitation gaps and low-energy sums to a boundary twist

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/fluxgap.pdf) · [Review](review.md) · [Lean](../../formal/Fluxgap.lean)

In a finite-range, translation-invariant spin chain with integer charge symmetry and a unique uniformly gapped ground state on all long rings, a boundary twist can shift the first excitation in the ground state’s charge sector by order L⁻². This is the sharp general rate, even when a local probe can detect the excitation.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py fluxgap` and `lean formal/Fluxgap.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Complete charge blocks on three- through five-site rings check the first energies, local overlap and ordered shifts. Transfer matrices and independent seam diagonalization test the crossover for a localized particle.

The example rules out the exponential rate in §VI.B of arXiv:1803.06558v3 under its same-sector and overlap conditions. It has lower charged states. The ground-state results and a positive limiting gap are compatible with this example.

StudyFluxgap.periodicLipschitz and minimumLipschitz prove the scalar periodic slope estimate from quadratic upper supports. Further declarations check the contour ratio, linear-term bound and scalar charge cost. The operator, analytic and asymptotic claims remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
