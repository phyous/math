# Scattering and nonlinear sign selection at the edge of the modular spectrum

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/cusp.pdf) · [Review](review.md) · [Lean](../../formal/Cusp.lean)

On a curved surface with two long, narrowing ends, a new pattern first becomes strong near the tips. We found how far out to look and how much energy it saves. Two number theory claims would extend the result to a whole family.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py cusp` and `lean formal/Cusp.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with mpmath==1.3.0 check.py
```

We checked the reflected waves by two methods at five levels and six numerical runs of the transition profile. For the simplest surface, the predicted energy gain divided by its exponential scale approaches 0.131921. The calculation checks the ingredients of this limit.

This is a mathematical model of a scalar field with a prescribed symmetry. The two-ended level-two example is unconditional. The prediction at every squarefree level needs a strict spectral bound. The limit is taken at fixed level.

Checks the rational tail estimate, amplitude optimization identity, fourth-power cancellation and sign swap. The spectral estimates, compactness and front selection are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
