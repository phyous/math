# Shortest moving-probe tours for quantum walks with adversarially missed measurements

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/watch.pdf) · [Review](review.md) · [Lean](../../formal/Watch.lean)

On a 99-by-99 wraparound grid a ten-step loop is enough to detect every starting state eventually, even if one check is skipped on each pass. On a 100-by-100 grid the shortest reliable loop takes 200 steps. Interference creates invisible diagonals on even grids.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py watch` and `lean formal/Watch.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The code checked 10,328 restrictions on the possible waves. A timing control breaks the guarantee by making different waves look identical. The proof gives eventual detection and leaves open how quickly it happens on a large grid.

This is a coherent hopping model with precise, nonresonant timing. Ten steps describe one repeating loop. Many loops may be needed before detection.

Checks the odd-spectrum identity, recurrence and counting arguments. The changing-loss proof and rank certificates are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
