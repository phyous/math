# A squared-coefficient criterion and uniform control across viscosities for localized Arnold–Beltrami–Childress waves

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/abcflow.pdf) · [Review](review.md) · [Lean](../../formal/Abcflow.lean)

If the three wave strengths have equal magnitudes, spreading any fixed smooth envelope far enough gives a globally regular flow. With unequal strengths, one positive envelope can instead prepare an arbitrary continuous family of velocities across a viscosity interval.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py abcflow` and `lean formal/Abcflow.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact Fourier sums check the limiting sign and magnitude for two periodic examples. Other checks cover 64 extreme tensors, 153 polarization calculations and 2,560 schedules of powers.

The scale is identified up to constants. Required envelopes may have many oscillations and very large extent. Inferring singular launches requires an open set of singular solutions, an external hypothesis not verified here.

Eight component lemmas verify the polarization gain, tensor reconstruction, signed powers and scalar cost estimates.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
