# Optimal circular support layouts with force caps, failed contacts and placement errors

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/supports.pdf) · [Review](review.md) · [Lean](../../formal/Supports.lean)

Eight evenly spaced supports can hold a load 35.35% of the way from center to rim even if any two fail. That’s optimal if each can carry half the load. With five degrees of placement error, the guarantee drops to about 28%.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py supports` and `lean formal/Supports.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

A separate calculation builds the possible force combinations for each failure set. It checks exact distances on a hexagon, two different limiting directions for sixteen supports and an error test on 128 uneven layouts.

A rigid circular platform with independently adjustable vertical forces in static balance. The general formula for other force limits requires a density condition.

Checks projection bounds for any rational list with reciprocal integer force caps and an algebraic identity for the eight-contact example. The placement theorems use written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
