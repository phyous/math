# Exact group-delay cancellation and spectral curvature at a plasma fold

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/radiopair.pdf) · [Review](review.md) · [Lean](../../formal/Radiopair.lean)

We found a model cloud of charged gas that splits one radio wave into two bright paths with exactly equal arrival times at one frequency. The paths still interfere, leaving a curved pattern across nearby frequencies.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py radiopair` and `lean formal/Radiopair.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

At a central frequency of 1 GHz the predicted changes for one full cycle are 2.235 MHz down and 2.247 MHz up. Direct wave integration and the two-ray approximation agree to within 0.000019 in normalized field.

A specially shaped cold plasma screen in one dimension. The timing equality is for the ray model at one channel. The direct wave check isolates one pair, and no astronomical detection is claimed.

Checks the exact equal-delay and unequal-phase identities, the frequency-offset split and the change under a shape perturbation. The limiting argument and numerical wave propagation are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
