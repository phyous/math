# A certified exclusion of fourth-order isotropy on cubic shells by parity propagation

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/shells.pdf) · [Review](review.md) · [Lean](../../formal/Shells.lean)

Give each grid point on a sphere equal weight. The resulting directions miss an exact angular average for 506,597 starting radii and every whole-number enlargement of them. A parity rule lets one finite test cover infinitely many spheres.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py shells` and `lean formal/Shells.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 products.py
```

Two coefficient calculations agreed at a million starting indices and 78,497 odd primes. We also checked 1,992 instances by directly counting grid points.

Applies to equal-weight directions on integer spheres whose squared radius has squarefree part at most one million. The error may be tiny. Some larger starting cases remain open.

Proves the doubling identities and both nonvanishing cases for the recurrence at all exponents. Counting the rotated grids and checking the coefficient table are separate steps.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
