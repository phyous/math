# The exact number of cuts for two-valued EFX division on a line and a circle

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/faircuts.pdf) · [Review](review.md) · [Lean](../../formal/Faircuts.lean)

If one person treats each job as either one or three units of work, we proved that three handovers always suffice on a line and four on a loop. Sometimes every one is necessary. The other person can have different preferences.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py faircuts` and `lean formal/Faircuts.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 faircuts_extension.py
```

We tested 18,414 ordered cases and separately minimized the cut count over all divisions in 7,154 cases. Both tests include ratios between whole numbers. The paper also covers division of goods with the corresponding fairness condition.

Two people, strictly positive additive values for the divider and any monotone chooser. With more than two values we give a bound which can exceed the two-value optimum.

Checks the rounding, parity and boundary inequalities and the utility comparisons. The circular scan and cut-count argument are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
