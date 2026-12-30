# Sharp crossing-depth bounds from neutrino fluxes and pressure tensors

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/neutrinos.pdf) · [Review](review.md) · [Lean](../../formal/Neutrinos.lean)

In our example, neutrinos and antineutrinos have the same total count and average direction. Keeping just a few more numbers about their angular spread proves that over 87% of each distribution cannot be matched to the other.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py neutrinos` and `lean formal/Neutrinos.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The formula and a separate disk-intersection method agree on 420 flux pairs. The higher-moment example allows at most 12.237973% common mass. An explicit arrangement of beams reaches the bound.

A mathematical bound on an angular diagnostic. The examples are synthetic. A pressure estimate generated from an approximate model cannot certify the true radiation field without error bounds.

Checks the equality-circle identity, an excess over the signed-moment bound and the rational pressure bracket. The geometric optimization and angular dynamics are outside Lean.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
