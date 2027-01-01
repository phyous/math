# A magnetic stability transition and simultaneous blowup from returning Navier–Stokes profiles

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/induction.pdf) · [Review](review.md) · [Lean](../../formal/Induction.lean)

Given a repeating fluid collapse of the specified kind, a range of magnetic diffusivities permits both the speed and the magnetic field to diverge together. The field can start arbitrarily weak and grow nearly as fast as the flow even while its share of the peak amplitude falls.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py induction` and `lean formal/Induction.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact Fourier sums check 729 output modes and opposite energy transfers. Rational arithmetic checks 202 matrix inequalities and encloses the decay coefficient between 0.00073197938593 and 0.00073197938594.

This is a transfer theorem. Producing actual examples requires a nonzero returning fluid profile. The recently announced constructions were not verified here. The crossing diffusivity is not computed for any individual profile.

Nine lemmas check a Fourier identity, the trace bound, the energy optimization, an eigenvalue identity and cone inequalities.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
