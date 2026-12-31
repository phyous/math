# Dimension limits and a Riemann criterion for the periodic Lorentz gas

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/corridors.pdf) · [Review](review.md) · [Lean](../../formal/Corridors.lean)

We found a sharp split in a proposed prediction. On a four-dimensional grid the proposed accuracy is equivalent to the Riemann hypothesis. In seven or more dimensions it is impossible. In eight dimensions a small spread of obstacle sizes restores the link.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py corridors` and `lean formal/Corridors.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Exact counts of lattice points through squared length 4,096 check the four- and eight-dimensional identities. Direct enumeration checks small cases and a separate calculation tests the effect of averaging over obstacle sizes.

We analyze the long-flight probability in an ideal periodic model, first taking the long-time limit. We leave the unaveraged five- and six-dimensional cases open.

Checks the exact third-difference cancellation for any list of open paths and the seven- and eight-dimensional leading-power identities. The Mellin arguments are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
