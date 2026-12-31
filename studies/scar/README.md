# Uniform diffusive convergence near a periodic quantum scar in a projected spin chain

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/scar.pdf) · [Review](review.md) · [Lean](../../formal/Scar.lean)

In a ring of quantum spins, the hardest small error for a search to fix is a twist spread around the ring. The search smooths it like heat spreading out. Doubling a long ring takes about four times as many steps to halve the error.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py scar` and `lean formal/Scar.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

For a six-site chain we applied the full 729-dimensional evolution. The hardest infinitesimal error fell by half after 8,874 iterations at step size 1/80. The leading formula predicted 8,872.28.

Local convergence in an idealized product-state version of ScarFinder on one spin-one model. The timing law describes infinitesimal errors. It gives no guarantee for random starts or approximate tensor calculations.

Checks bond and amplitude identities, rational leakage inequalities, finite summation by parts and a scalar contraction identity. The uniform operator estimates are proved in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
