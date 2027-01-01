# Sharp strain costs for simultaneous Jeffery orientation control under small closed fluid excursions

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/fibers.pdf) · [Review](review.md) · [Lean](../../formal/Fibers.lean)

In an ideal flow, yes. Any finite list of distinct elongated shapes can have independently prescribed orientation maps. With no fluid spin, two special shapes can be harder to separate in a plane than in three dimensions.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py fibers` and `lean formal/Fibers.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Exact identities on 383 shapes, comparison of 54 motion segments against direct integration, and a separate 55-digit calculation of the separation of two initially vertical axes.

The model ignores noise, inertia, wall effects and feedback. The constructions can require very high strain. Only the separate realization with arbitrarily small exterior force depends on an unverified December preprint.

Eight proofs check the expansion coefficients, shape separation, the example pair and a derivative test for nearby shapes.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
