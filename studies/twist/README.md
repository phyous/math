# A three-quarter-time advance in winding loss after reconnecting an oscillator ring

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/twist.pdf) · [Review](review.md) · [Lean](../../formal/Twist.lean)

A wave of timing differences runs once around a ring of coupled clocks. Break a link and the wave starts to unwind. For large rings we proved that the last chance to restore it comes about three quarters of a coupling time before the ends are half a turn apart.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py twist` and `lean formal/Twist.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

We restored the connection in the original clock equations for four transitions on rings of 64 to 512 clocks. On a 512-clock ring with one turn, the advance was 0.7499877 coupling times. The answer changes on either side of that threshold.

The proof concerns sufficiently large rings of identical oscillators with nearest-neighbor sine coupling and a fixed initial winding. It does not give a grid safety limit.

Checks the local mode equation, weighted sums, advance coefficient and cone arithmetic. The nonlinear dynamics and limit arguments use written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
