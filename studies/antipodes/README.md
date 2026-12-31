# The batch threshold for antipodal separation and the noise scale for improvement with the fewest signs

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/antipodes.pdf) · [Review](review.md) · [Lean](../../formal/Antipodes.lean)

Ten measurements can improve on guessing zero for a ball of 1,023 dimensions if each responds to earlier answers. Two batches of five reach only 35 dimensions. Taking all ten at once reaches ten.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py antipodes` and `lean formal/Antipodes.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 leaves.py && python3 challenge.py
```

Tests 4,574 pairs of opposite inputs and 40,393 sign histories for 3,276 further inputs, including tied scores, zero and deliberately unbalanced projections. A reverse calculation checks how little noise would let the adversary reach each of 1,097,331 unhelpful outputs.

The goal is any strict improvement on the worst error of guessing zero. It can be very small. The noise bounds assume one sign per reading and a limit on how fast its value can change.

Checks the recursion for each batch, selection and noise inequalities, and the arithmetic of the geometric obstruction. The covering and topological theorems are used on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
