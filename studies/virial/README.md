# Unbounded kinetic energy and eventual convergence in the polynomial eigenstate bootstrap

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/virial.pdf) · [Review](review.md) · [Lean](../../formal/Virial.lean)

Yes. For one three-dimensional trap, a test with 28 energy equations and 210 stationarity equations accepts every real energy. At total energy zero it permits every kinetic energy above 0.75, although the true total energy must be positive.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py virial` and `lean formal/Virial.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact arithmetic checks the projected positive matrices, the low moments within one millionth of the kinetic endpoint, all rows in operator order and the full moment matrices in a second example.

The counterexamples use the specified degree cutoffs. Extra equations can change the outcome. The convergence result gives no practical estimate of the number of levels needed and excludes traps whose leading form vanishes in some direction.

Verifies modular matrix inverses for cubic interpolation and derivative independence, the sextic identity, the lower endpoint calculation and the trace algebra.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
