# Feedback advantage and an Airy law for arrays of two-state classical clocks

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/switchclock.pdf) · [Review](review.md) · [Lean](../../formal/Switchclock.lean)

Yes. Counting every flip equally, two clocks reach a precision rate of 2.507 by adjusting their return speed after each jump. Even the best fixed settings and fixed counting weights reach only 2.414.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py switchclock` and `lean formal/Switchclock.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

A four-state generator check uses exact fractions. A separate dynamic program and stationary calculation test arrays with up to 32,768 bits.

The controller sees every flip and switches instantly without an energy charge. The scaling result assumes a growing range of allowed rates and concerns the shortfall. The fractional gain in precision tends to zero.

Verifies the two-clock arithmetic, a bound for one clock, the energy identity and the polynomial comparison of unequal fixed rates.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
