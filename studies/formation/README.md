# The minimum number of robot programs for a prescribed planar pattern

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/formation.pdf) · [Review](review.md) · [Lean](../../formal/Formation.lean)

We give an exact test for any target with at least two sites. For 16 robots, putting 12 in the middle and two at each end takes eight programs. Move one end farther away and it takes nine.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py formation` and `lean formal/Formation.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 stress.py
```

We checked 125,409 pairs of partitions through 16 robots, 7,160 symmetric allocations, 2,526 partial reference patterns and 256 ways of moving a group on a line.

The programs must all be used, in any proportions. The model assumes exact positions, shared handedness and robots that complete moves between observations. The full construction is a long written proof, and computer checks cover only parts of it.

We verify the allocation arithmetic, progress after a partial move, the symmetry argument for two directions and the integer example.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. The 31 December revision included review by Claude.
