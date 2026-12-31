# Almost quadratic distances with three sliding tokens

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/slide.pdf) · [Review](review.md) · [Lean](../../formal/Slide.lean)

Two tokens can always reach a reachable goal within four moves per space. We built boards where three tokens need nearly the square of the number of spaces. One board with 9,210 spaces forces exactly 72,695 moves.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py slide` and `lean formal/Slide.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The replay checks every legal triple and every move on boards up to 21,306 spaces. Dropping one digit of the labeling creates 432 positions where only 288 were intended, including branches in the path.

A move slides one token along an edge and no two tokens may occupy adjacent spaces. We use general graphs. The upper bound applies when no four tokens can coexist.

Proves that the encoded sums identify the intended unit grid edges in any dimension. The graph construction and asymptotic distance bounds use written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
