# Finite time budgets at a visible vacuum singularity and a maximal extension with infinite distance but no Malament–Hogarth events

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/horizon.pdf) · [Review](review.md) · [Lean](../../formal/Horizon.lean)

In the proposed collapse, a falling observer can receive signals from infinitely many stages before crossing the horizon. Every computer starting at a fixed event has a common upper bound on the time it can spend while still able to report to that crossing.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py horizon` and `lean formal/Horizon.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact tests compare angular costs on 1,320 spherical and 2,320 anisotropic paths. They include null motion and different ways of allocating the same travel budget.

The application assumes OpenAI’s proposed vacuum geometry. The bound at a crossing holds in vacuum. Our maximal example changes the metric beyond the horizon and imposes no field equation there. We do not rule out an accelerating machine or demonstrate a halting oracle.

Six proofs check the rational partition identity, optimal timing and a family of arbitrarily long trips in the added region. The spacetime arguments remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
