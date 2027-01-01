# A periodic curl-defect threshold and universal bounded preparation by positive-spin packets

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/defect.pdf) · [Review](review.md) · [Lean](../../formal/Defect.lean)

A large periodic velocity stays smooth if its curl error in the specified norm is small enough compared with the inverse frequency. Allow any asymptotically larger error and a fixed ball of initial data can reproduce any smooth mean-zero incompressible velocity to arbitrary accuracy.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py defect` and `lean formal/Defect.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && python3 challenge.py
```

Rational arithmetic reconstructs 729 stresses exactly. A separate horizontal-vorticity calculation tests eight carrier frequencies and two resolutions. The surviving unit shear reaches 0.999696 at frequency 1,280.

The global examples and the failed estimate require no singularity hypothesis. Actual blowup at the larger allowance is conditional on a returning profile and torus estimates that were not verified here. The journal version of the tested preprint was not checked.

Six algebraic lemmas check the eigenvalue difference, projected pair, positive stress decomposition and cost recurrence.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
