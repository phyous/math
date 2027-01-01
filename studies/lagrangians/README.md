# A sharp residual bound and the leading dependencies of Lagrangian intersections

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/lagrangians.pdf) · [Review](review.md) · [Lean](../../formal/Lagrangians.lean)

Four six-edge stars set the sharp exponent 5 − D in a count used in the Sidorenko counterexample. A general rule predicts the leading probability for other graphs, including two exceptions at the dimension threshold.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py lagrangians` and `lean formal/Lagrangians.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py && python3 stress.py && python3 mixedcensus.py
```

The checks compare 4,485,600 incidence values, exact star probabilities, 107,727 one-relation cases and finite quotient spaces. An independent census checks 7,282 nonedge prescriptions on twelve examples.

The graph and dimensions stay fixed as the field grows. This estimate alone does not settle the dimension needed for the entire construction.

Local Lean checks the host data, exceptional paths, exponent bounds, conditional recursions and selected support implications. A companion Lean proof gives the restricted upper bound at 5. Optimality, all 33 pairs and the leading terms require the written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
