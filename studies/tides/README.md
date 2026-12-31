# The exact quadrupolar tide boundary above the critical planetary moment of inertia

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/tides.pdf) · [Review](review.md) · [Lean](../../formal/Tides.lean)

We determine the missing part of a tidal limit for planets whose mass is spread relatively far from the center. The weakest possible response is approached by a dense interior surrounded by a uniform outer layer.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py tides` and `lean formal/Tides.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We checked the boundary by integrating a separate equation on 12 model interiors and testing 295 randomly layered planets in the relevant range. We also checked the two key polynomial signs with a second method.

Static Newtonian fluid with density decreasing or constant outward. We solve the branch above 35/39 of the uniform sphere’s moment. The limiting center is singular.

Checks the moment derivative, shell Jacobian, two uniform-layer flow identities, a comparison identity and matched core arithmetic. Python certifies the global polynomial signs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
