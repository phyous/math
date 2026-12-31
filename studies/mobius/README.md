# A reflected transfer formula for Möbius percolation and a conditional winding law

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/mobius.pdf) · [Review](review.md) · [Lean](../../formal/Mobius.lean)

Join the ends of a square mesh after randomly cutting half the wires on average. If a standard but unproved rule about reflections holds, a loop gets around a half-twisted band 33.7% of the time on a fine mesh, compared with 36.4% for a plain cylinder.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py mobius` and `lean formal/Mobius.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py --sample
```

All 54,792 small configurations agree with direct path counts. A separate 400,000 simulations across four aspect ratios and two resolutions test the limiting predictions. On strips up to eleven rows wide, the lowest levels also carry the signs that the reflection rule predicts.

The finite formula is exact for this model. The percentages are large-mesh predictions that depend on the reflection rule. Simulations and a check of the lowest levels support that rule but do not prove it.

Proves the reflecting recurrence transform at arbitrary width. The geometry of the loops and the scaling hypothesis are outside the formal proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
