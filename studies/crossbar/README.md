# A linear bound for points blocked by triangle-free crossing segments

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/crossbar.pdf) · [Review](review.md) · [Lean](../../formal/Crossbar.lean)

If no three chosen segments may cross one another pairwise, a greedy rule that accepts every legal matching opportunity pairs at least half the arriving points.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py crossbar` and `lean formal/Crossbar.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact rational geometry checked 1,032 oriented wall sides in 60 arrangements. A five-segment example needed the extra count. In a control allowing crossing triples, 12 segments blocked 37 points.

Points are in general position in the plane. At least two points must arrive. The conjectured two-thirds guarantee for this greedy rule remains open. A separate two-layer algorithm already guarantees four fifths.

Checks the finite injection count, summing local bounds, integrality and the half-matching guarantee. The geometric proof of each charge remains on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
