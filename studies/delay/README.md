# Sharp time-delay uncertainty from isotropic stellar profiles on resolved image patches

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/delay.pdf) · [Review](review.md) · [Lean](../../formal/Delay.lean)

For a lens with five images, one unknown parameter in the distribution of stellar energies can hide a continuous range of Hubble constants. Every measured velocity profile, image map and delay on the five patches stays the same. With that distribution calibrated and stars populated to escape, ideal spectra at eight sky locations suffice.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py delay` and `lean formal/Delay.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py && uv run --python 3.12 hidden.py
```

High-precision line integrals recover the Hubble ratio from a five-image model with a deliberately distorted reference. Exact rational arithmetic also checks a hidden profile exchange at 101 energies.

The theorem uses an isolated thin lens, exact image correspondences, one variable knot and ideal intrinsic spectra. It imposes no equilibrium law on the remaining mass. The exact stellar ambiguity applies to the monitored apertures, and its size in real galaxies is unknown.

Checks the image symmetry argument, arrival-time transformation, four-reading correction, luminosity cancellation and signed depth and projection identities.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
