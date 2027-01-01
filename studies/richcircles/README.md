# A saving of 10⁻³⁰ in the planar unit-distance exponent and an unbalanced incidence estimate

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/richcircles.pdf) · [Review](review.md) · [Lean](../../formal/Richcircles.lean)

Among n points the count of pairs exactly one unit apart grows at most as a constant times n raised to the power 4/3 minus 10⁻³⁰. The saving in the exponent is a million times the one claimed in a December 30 manuscript, though it remains tiny.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py richcircles` and `lean formal/Richcircles.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact arithmetic verifies all six spherical polynomials, 334 periodic breakpoints, 63 gap inequalities and the parameter budgets. Auxiliary tests include 90 graph risks, 15,354 clipping examples and two exact 36-row changes of basis.

These are asymptotic exponent gains. The threshold for the rich-circle estimate is enormous. The method remains far from the earlier manuscript’s target of 5/4.

Twelve declarations verify scalar filter, clipping, ordered-sample, paired-cut, adjacent-power and interval-selection lemmas over integers or after clearing denominators. The main theorem is not formalized.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
