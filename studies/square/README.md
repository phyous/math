# The order of the square-instance gap for dense open shop scheduling

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/square.pdf) · [Review](review.md) · [Lean](../../formal/Square.lean)

With as many jobs as machines, the worst completion-time ratio improves over the unrestricted guarantee by an amount proportional to the inverse square of the machine count.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py square` and `lean formal/Square.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 5,752 schedules and 17,250 cuts, including 900 cuts with a positive excess in the second moment estimate. All calculations use exact rational arithmetic.

An operation must run uninterrupted, all work is available at the outset and no order is prescribed. Whether 1/160 can always be replaced by 1 remains open.

Seven algebraic lemmas check the prefix and two-strip estimates, late idleness, the common-machine count, the reciprocal-square tangent and two job balance steps.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
