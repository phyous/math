# Minimum destructive supports for Borda and Copeland tournaments in quadratic time

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/verdict.pdf) · [Review](review.md) · [Lean](../../formal/Verdict.lean)

In a five-team league, proving that one particular rival finished ahead can require 401 results. A group of three can prove the loss with 301, and we can tell when that is the shortest possible proof.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py verdict` and `lean formal/Verdict.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

An exhaustive check examined 1,424,798 partial tables across 1,336 losses, including secondary disclosure costs. Larger samples compared the formula with a search over all rival groups.

Each pair plays the same number of games, with one winner per game. Unreported results are free to vary independently. Revealing complete ranked ballots is a different problem.

Checks how overlapping results enter the count, the replacement of a coalition by one rival, the formula when one rival is excluded and a restriction on omitted defeats. The matching argument and algorithm remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
