# One-level volume pinching for screened Green functions under a Ricci lower bound

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/green.pdf) · [Review](review.md) · [Lean](../../formal/Green.lean)

One tail probability for a diffusing particle stopped at a random time bounds how much volume can be missing from every smaller ball around its starting point. Equality at one level fixes the geometry of the whole space.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py green` and `lean formal/Green.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 warped.py && uv run --python 3.12 challenge.py && uv run --python 3.12 cylinder.py
```

Checks 140 radius and curvature choices, surface perturbations and the sharp integral estimate. A nonradial example tests the differential identity at 36 points and the volume comparison at 24 scales and periods.

The estimates assume a complete smooth space with a known lower curvature bound, an ideal point source and a known stopping rate. The probability is a population quantity. One particle alone cannot estimate it.

Seven proofs check algebra and inequalities in the gradient estimate, the two comparisons, the volume bound and the treatment of the source singularity.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
