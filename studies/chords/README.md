# Finite energy channels and sharp surface stability for coherent flavor probabilities on chords

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/chords.pdf) · [Review](review.md) · [Lean](../../formal/Chords.lean)

In an ideal coherent model, electron-neutrino survival alone determines any bounded radial matter profile from one surface detector, all arrival angles and enough separate energy bands. Jumps are allowed. For profiles of bounded variation, the worst possible density error falls only as the two-ninths power of the probability error in solid angle.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py chords` and `lean formal/Chords.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Exact layer propagation in floating point gives powers of 0.5000 for the field distance and 2.2499 for the solid-angle signal. A separate three-state computation checks 96 phase insertions on nonsymmetric paths.

This is a deterministic information bound under known mixing, asymmetric extreme electron fractions and, for finite channels, nonzero third central moment. It requires coherent pure-flavor preparation, ideal angular coverage and no angular blur. The number of channels and error constants may be impractical.

Eight lemmas check frequency separation and coefficient algebra, the integer gap, two-state skewness, the endpoint factor, two-channel cancellation and localization.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
