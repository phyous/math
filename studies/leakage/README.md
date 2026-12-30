# The exact cost of limited forecasts for two stores with unequal standing losses

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/leakage.pdf) · [Review](review.md) · [Lean](../../formal/Leakage.lean)

For two energy stores that leak at different rates, one reserve target is enough to handle every demand a perfect forecast could cover. With only 16 possible messages, the sharp worst-case buffer is 6.25% of the faster-leaking store’s energy.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py leakage` and `lean formal/Leakage.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The replay compares the rule with 16,502 checks of the corners of feasible regions and tests 726 decisions against deliberately conflicting futures. A four-bit forecast always suffices with the stated 6.25% reserve.

This guarantee covers every feasible sequence over arbitrarily long finite periods. It assumes known loss rates, discharge only and correct forecast categories. A particular site can need less.

Proves the weighted dispatch comparison for lists of any length and the inequality separating two demand profiles. The physical reduction and long-horizon argument are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
