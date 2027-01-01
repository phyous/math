# Signed flags and private output labels for deterministic integer APSP

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/flagrows.pdf) · [Review](review.md) · [Lean](../../formal/Flagrows.lean)

For directed graphs with polynomially bounded integer weights and no negative cycle, the claimed deterministic time exponent for computing all shortest distances falls from 2.8508883801 to 2.8490655.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py flagrows` and `lean formal/Flagrows.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 example.py && python3 challenge.py paper.md
```

Rational bounds cover all 39 correction endpoints and tails. Direct counts agreed at 4,608 test points. An independent check recovered 18,679 records across all 720 permutations of six bits.

The gain is asymptotic. The full result depends on the cited tensor bounds and child algorithms. It has no full Lean verification or demonstrated practical speedup.

StudyFlagrows.codedRows, exhausted and survivor check the row count, cancellation and a displacement bound. The probabilistic estimates, geometry and algorithm rely on the written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
