# Certified minimum relaxation counts for changing seismic loss in positive Zener models

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/rockloss.pdf) · [Review](review.md) · [Lean](../../formal/Rockloss.lean)

On a benchmark for how rock absorbs waves from 0.15 to 15 Hz, five relaxation mechanisms miss a chosen 0.1% error target. Six suffice. The paper gives the settings and three more accuracy thresholds.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py rockloss` and `lean formal/Rockloss.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Exact fractions enclose all the peaks for three through eight variables. A separate calculation plugs the mechanical parameters back into the model at 2,001 frequencies for three loss strengths.

A positive relaxation model over 0.15 to 15 Hz. The guarantee covers relative error in inverse quality factor, with no extra constraint on time steps, rates or wave speed.

Checks a key pole-monotonicity identity, a three-point interpolation obstruction and the six-variable threshold comparison. Python certifies the full frequency intervals with exact rational arithmetic.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
