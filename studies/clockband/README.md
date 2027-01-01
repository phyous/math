# Trajectory-conditioned spectral limits and sharp energy concentration for Newtonian explosions

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/clockband.pdf) · [Review](review.md) · [Lean](../../formal/Clockband.lean)

Two ensembles can have identical explosion times, classical energy and pair separations yet completely different energy resolution. One can keep a spectral peak on the scale of Planck’s constant. The other loses all probability from every window of that width.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py clockband` and `lean formal/Clockband.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Rational calculations enclose five optimal probabilities. Independent quadrature and 35 two-orbit tests check the spectral bounds and sharp variance formula.

The analysis assumes finite-time escape without collision at a common classical energy. It supplies no error guarantee at fixed Planck constant. The needed escape estimate follows from an adaptation of a December 2026 virial argument.

Checks the discrete time-window sum including its boundary correction, a finite rational form of the norm contraction and the scalar spectral enclosure.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
