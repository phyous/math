# Symplectic width of rapid Newtonian escape and the obstruction to open basins after binary continuation

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/widths.pdf) · [Review](review.md) · [Lean](../../formal/Widths.lean)

No open range of initial conditions guarantees finite-time escape under Newtonian gravity. This holds for any number of positive masses, even if motion continues through isolated two-body collisions.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py widths` and `lean formal/Widths.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Checks 260 exact weighted metrics, 72 close-cluster gradients, 192 root-coordinate identities and 24 section Jacobians, including a crossing exactly at the eleventh binary impact.

An open set combining escapes and multiple collisions remains possible under this argument. The width bound concerns a form of phase-space size different from probability. The proof does not rely on or verify the recent positive-volume claim.

Checks the arbitrary-length weighted cycle contradiction, section inequalities, regularized virial identity and root metric formulas.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
