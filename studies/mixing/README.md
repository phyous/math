# Sharp heat and geodesic mixing windows from thin points of finite-volume hyperbolic manifolds

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/mixing.pdf) · [Review](review.md) · [Lean](../../formal/Mixing.lean)

A particle starting high inside a narrowing cusp can take arbitrarily long to mix, even when the surface stays fixed. How long depends on the volume near the start and how heavily the test counts rare events.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py mixing` and `lean formal/Mixing.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Compares 60 power norms, 12 total variation values and 12 information measurements with a solvable reflected model. A separate integration checks 42 height and time pairs before exit.

Uniform estimates across manifolds require a precise spectral bound. The result for a fixed cusp needs no such bound. Applying the uniform estimates to all congruence surfaces depends on a recent claim we have not verified.

Eight proofs check the radial comparison algebra, two resolvent steps, Gaussian exponents and weights in the transition to higher powers.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
