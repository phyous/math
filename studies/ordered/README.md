# Polynomial removal of two-row disagreement patterns and a negative answer to cubic removal

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ordered.pdf) · [Review](review.md) · [Lean](../../formal/Ordered.lean)

The proposed cubic bound for the ordered two-by-two identity fails. Its removal exponent lies between four and six. Every two-row pattern whose columns have unequal bits admits polynomial removal.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ordered` and `lean formal/Ordered.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 pivots.py && python3 span.py && python3 challenge.py
```

The replay includes exact repair distances on all 65,536 four-by-four hosts, 4,316,352 projection tests, repeated-pattern constructions, marked samples and fractional span checks.

The exact identity exponent is open. Other patterns can require a column containing two equal bits, so this does not settle the smallest non-polynomial pattern.

Lean proves the greedy alternating count and the effect of inserting a stationary comparison. It checks the repeated-run threshold but leaves the global constructions and edit bounds to the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
