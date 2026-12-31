# A reflected transfer formula for Möbius percolation and a conditional winding law

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/mobius.pdf) · [Review](review.md) · [Lean](../../formal/Mobius.lean)

We found an exact way to count how often paths wind around a random wire mesh joined with a half twist. On a three-by-three grid the possible counts rule out a simple model of independent coin flips. For the proposed limit on a fine mesh, we prove that such a model works.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py mobius` and `lean formal/Mobius.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py --sample && uv run --python 3.12 law.py && uv run --python 3.12 zeros.py && uv run --python 3.12 reflection.py && uv run --python 3.12 sturm.py
```

Direct counts checked all 54,792 small configurations. Exact calculations on 36 rectangles tracked the zeros. In the tested squares of side three to eight the complex pair moved from 108 to over five million units from zero. We also checked 400,000 simulations and low-lying reflection signs through eleven rows.

On a square mesh the predicted chance of at least one winding approaches 33.7%, compared with 36.4% for a cylinder. Identifying the limit on the twisted band still needs an unproved formula for the limiting spectrum and reflection signs.

Proves the reflecting recurrence transform at arbitrary width. The geometry of the loops and the scaling hypothesis are outside the formal proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. The 31 December revision included review by Claude.
