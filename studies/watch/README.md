# Shortest moving-probe tours for quantum walks with adversarially missed measurements

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/watch.pdf) · [Review](review.md) · [Lean](../../formal/Watch.lean)

On a 99-by-99 wraparound grid, repeating one ten-step loop detects a quantum particle in the end from every starting state, even if one check is skipped on each pass. The wait can be very long. From a random site it averages more than 30 million steps.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py watch` and `lean formal/Watch.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The code checked 10,328 restrictions on the possible waves. A timing control breaks the guarantee by making different waves look identical. For the waiting time we wrote down a wave that the ten-step loop almost never sees and bounded how fast repeated checks can catch it.

This is a coherent hopping model with precise, nonresonant timing. Ten steps describe one pass of a repeating loop, and detection is only eventual. Any loop of a fixed length has an average wait that grows at least like the eighth power of the side of the grid.

Checks the odd-spectrum identity, recurrence and counting arguments. The changing-loss proof and rank certificates are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
