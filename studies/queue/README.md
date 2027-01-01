# The exact cost of perfect forecast consistency in a preemptive FIFO queue

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/queue.pdf) · [Review](review.md) · [Lean](../../formal/Queue.lean)

An eight-place switch that must be perfect on a correct forecast can lose nearly seven eighths of the value when the forecast fails. Even a tiny relative error can cost nearly seven fifteenths if packets can move to different slots. Our policy meets both limits when the queue can clear.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py queue` and `lean formal/Queue.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

An independent optimizer checked 1,048,576 predicted and actual pairs. Separate searches tested 22,540 decisions about possible future arrivals, 2,500 pairs with movable packet identities and two probes that force a loss even at vanishing relative prediction error.

The switch may discard packets before service and must keep the others in order. The sharp relative-error result lets packets change arrival times. We have a separate lower bound when times must match.

Twelve lemmas check capacity counts, the comparison of marginal values, the additive allowance, a randomized transfer and the losses from a shifted batch and two fixed-position probes. The online strategy and construction of a witnessing future are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. The 31 December revision included review by Claude.
