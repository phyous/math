# Sharp cost of a single threshold for two-center clustering under powered losses

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/stump.pdf) · [Review](review.md) · [Lean](../../formal/Stump.lean)

The best one-question split of a data set costs at most three times the best two-group fit under squared error, as Esfandiari and colleagues proved in 2021. With fourth powers we find a worst factor of about 13.48. Cost sums coordinate powers, with no outer root.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py stump` and `lean formal/Stump.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Exact polynomial bounds on 1,053 intervals place the fourth-power factor between 13.4802 and 13.4803. A separate five-feature example exceeds 13.47999 after allowing the centers to move.

The ratios describe worst-case sums of powered coordinate errors across weighted data sets. They are not forecasts for a particular data set or for larger decision trees.

Checks the polynomial certificate behind the fourth-power upper bound over rational inputs. The sharp general reduction and growth law use written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
