# Dimension limits and a Riemann criterion for the periodic Lorentz gas

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/corridors.pdf) · [Review](review.md) · [Lean](../../formal/Corridors.lean)

Dettmann suggested in 2011 that the accuracy of a long-flight formula is tied to the Riemann hypothesis. On a four-dimensional grid they are equivalent. From dimension seven up that accuracy is impossible. In eight, averaging over obstacle sizes restores the link.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py corridors` and `lean formal/Corridors.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Exact counts of lattice points through squared length 4,096 check the four- and eight-dimensional identities. Direct enumeration checks small cases and a separate calculation tests the effect of averaging over obstacle sizes.

We analyze the long-flight probability in an ideal periodic model. The order of limits matters. Time goes to infinity at each fixed obstacle size and the size shrinks only afterwards. We leave the unaveraged five- and six-dimensional cases open, and we do not decide the square or cubic cell in two and three dimensions.

Checks the exact third-difference cancellation for any list of open paths and the seven- and eight-dimensional leading-power identities. The Mellin arguments are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
