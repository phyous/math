# The exact cost of perfect forecast consistency in a preemptive FIFO queue

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/queue.pdf) · [Review](review.md) · [Lean](../../formal/Queue.lean)

We prove that with room for eight packets, any rule that is perfect whenever its forecast is right can lose nearly seven eighths of the value when it is wrong. We give such a rule that always keeps at least one eighth. The formula works for every queue size.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py queue` and `lean formal/Queue.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We compared 1,048,576 pairs of actual and predicted streams with a separate optimizer. We included ties, surprises within a batch, two capacities and two ways of ending service.

The switch can discard waiting packets before service but cannot reorder them. The long-stream lower bound at the full queue-size factor requires unbounded values.

We check the charging bounds for both endings, the tradeoff with an additive allowance and the loss forced by the first decision.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
