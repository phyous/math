# An explicit disorder tolerance for the spin-one Heisenberg gap

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/disorder.pdf) · [Review](review.md) · [Lean](../../formal/Disorder.lean)

At unit exchange, arbitrary Hermitian errors of norm at most 0.00001 on every bond leave the spin-one Heisenberg ring gap above 0.10. The result holds from 132 sites even with arbitrary spin rotations on the bonds. On the infinite line the ground state stays unique with gap at least 0.10.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py disorder` and `lean formal/Disorder.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact calculations check both tolerances and the bounds at every scale. A second calculation uses 544 complex products to check the handling of phases.

These are sufficient radii in operator norm. They do not locate a disorder-driven phase transition or bound the gap of an open chain. The application uses the companion thermal inequalities.

StudyDisorder.cycle and squareStep certify the scalar temperature step. Sparse-probe and two-arc costs are checked in sparse and repairs. The operator estimates, channel construction and infinite-chain limit remain written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
