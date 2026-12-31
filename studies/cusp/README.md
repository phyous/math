# Scattering and nonlinear sign selection at the edge of the modular spectrum

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/cusp.pdf) · [Review](review.md) · [Lean](../../formal/Cusp.lean)

On some curved surfaces with long, narrowing ends, a new pattern first becomes strong near the tips. We found how much energy it saves and which tips take opposite signs. We prove this for eight surfaces. Two unproved claims would extend it to a whole family.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py cusp` and `lean formal/Cusp.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with mpmath==1.3.0 check.py
```

We checked the reflected waves by two methods at five levels and six numerical runs of the transition profile. For the simplest surface, the predicted energy gain divided by its exponential scale approaches 0.131921. The calculation checks the ingredients of this limit. At level 6, which has four ends, two sign patterns compete. In direct numerical solutions the predicted pattern gained 6.703 times as much energy as its rival. The predicted limit is 6.705.

This is a mathematical model of a scalar field with a prescribed symmetry. The result is unconditional at levels 2, 3, 5, 6, 7, 11, 14 and 15. The prediction at every squarefree level needs a strict spectral bound. The limit is taken at fixed level.

Checks the rational tail estimate, amplitude optimization identity, fourth-power cancellation and sign swap. The spectral estimates, compactness and front selection are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
