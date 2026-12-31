# A growing mode in the cyclic voltage equations for a guitar pickup

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/pickup.pdf) · [Review](review.md) · [Lean](../../formal/Pickup.lean)

The printed equations in a 2015 preprint predict a growing signal even with no external source. We found the problem in the way currents are added and checked a repair that respects energy balance. We did not compare the journal version.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py pickup` and `lean formal/Pickup.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We tested 1,540 weighted networks and three sizes of close-packed coil. Reversing just one sign still failed on the seven-turn example, regardless of winding order. In the energy-consistent alternative, positive resistance makes every nonconstant mode decay.

This is a mathematical check of the cited preprint. We did not compare the journal equations or measure a physical pickup.

We check the counting identity, the trace estimate from leaf counts, the growth test and the winding-gap inequality.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
