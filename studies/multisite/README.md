# Simultaneous tracking of returning Navier–Stokes profiles at the first singular time

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/multisite.pdf) · [Review](review.md) · [Lean](../../formal/Multisite.lean)

Suppose the proposed stable flow patterns exist with the stated properties. To track them at a common first singularity time, the initial flow must meet one independent condition for each extra site. The patterns can run on different clocks.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py multisite` and `lean formal/Multisite.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Compares two exact solutions of 45 finite transfer problems and checks 240 changes of variables. A further 216 heat-flow probes test a possible flaw in the continuity argument.

Conditional on the individual profiles and spectral hypotheses. We do not establish singularities for Navier–Stokes. The count is for exponential tracking in a global rescaled norm. It does not classify all singular flows.

Nine statements check projection and perturbation estimates, elimination of the setting variables and the count with any number of fixed coordinates. The infinite-dimensional analysis is in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
