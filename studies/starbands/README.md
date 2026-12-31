# Exact stellar light-curve null spaces under differential rotation and the effect of fractional limb darkening

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/starbands.pdf) · [Review](review.md) · [Lean](../../formal/Starbands.lean)

A star’s equator can spin faster than its poles. For the linear law of dimming at a star’s edge, we count the spot patterns that stay hidden in one color even as the surface shifts. In theory, two suitable filters reveal every pattern that varies with longitude.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py starbands` and `lean formal/Starbands.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We counted the missing patterns exactly for maps through degree 22. At 36 sampled latitudes, a hidden pattern gave a signal smaller than 0.000000000000003 in model units. In the second filter it reached 0.032.

A spherical star with a finite map carried by steady differential rotation. The count belongs to the linear law. With a standard quadratic law nothing is hidden through degree 8 and the first hidden pair is at degree 9. The filters must share a calibrated map. Latitude-only patterns stay constant in time. No inference about the resolution of real observations.

Checks the two-filter separation, a hidden degree-six pattern, the real mode count and the inclination identity. The integral and singularity proofs are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
