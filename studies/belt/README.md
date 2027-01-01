# A continuous radial mass bound from Gaia DR4 asteroid transits

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/belt.pdf) · [Review](review.md) · [Lean](../../formal/Belt.lean)

A new analysis of 183,497 Gaia transits gives a nominal 95% limit of about 2.97 × 10²¹ kg of extra spherical mass between 1.5 and 3.5 astronomical units. It allows any radial distribution, even a single shell at either edge. Broader calibration and gravity fits raise the limit to 5.24 × 10²¹ kg.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py belt` and `lean formal/Belt.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Reconstructs the scores in five models and checks all 6,998 intervals per model using the supplied tables. The optional full run starts from the archived transits, refits 3,437 orbits and repeats the analysis with half-size integration steps.

These conditional limits assume a spherical field, simple exterior densities, a fixed orbit approximation and a specified noise model. Unknown calibration effects can shift the answer. There is no detection or identification of dark matter.

Proves finite inequalities for cubic interpolation, arbitrary partial crossings of a radial interval, the upper-limit reduction for finite mass mixtures and a ceiling on linear sensitivity.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
